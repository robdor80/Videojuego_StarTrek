"""Capture one wardrobe item on configurable body profiles in Unreal Editor."""
import json
import os
from pathlib import Path
import re
import time
import traceback
import unreal as u

WORK = Path(os.environ['NPC02_CAPTURE_DIR']).resolve()
BASE = os.environ.get('NPC02_CAPTURE_ROOT', '/Game/NPC02_Uniforme_V03').rstrip('/')
LABEL = BASE.rsplit('/',1)[-1]
PROFILES = [
    ('01_estandar', {}),
    ('02_delgado', {'Height': 170, 'Chest': 82, 'Waist': 57, 'Hip': 90, 'Fat': -2.0}),
    ('03_atletico', {'Height': 180, 'Chest': 94, 'Waist': 67, 'Hip': 100, 'Muscularity': 1.65, 'Bicep': 29}),
    ('04_mas_pecho_cadera', {'Height': 175, 'Chest': 103, 'Waist': 69, 'Hip': 109, 'Bust Span': 19, 'Fat': -0.5}),
    ('05_robusto', {'Height': 177, 'Chest': 110, 'Waist': 93, 'Hip': 116, 'Fat': 1.5, 'High Hip': 98, 'Thigh': 65}),
]
if "NPC02_CAPTURE_PROFILES" in os.environ:
    PROFILES = list(json.loads(Path(os.environ["NPC02_CAPTURE_PROFILES"]).read_text(
        encoding="utf-8-sig"
    )).items())
ANGLES = {'frente': u.Vector(0, 340, 119), 'tres_cuartos': u.Vector(-244, 244, 123)}
REPORT = {'profiles': {}}

def flush():
    (WORK/'visual_final.json').write_text(json.dumps(REPORT,indent=2,default=str),encoding='utf-8')

def must(value,msg):
    if not value:
        raise RuntimeError(msg)
    return value

def place(cls, point, rotation=u.Rotator()):
    return must(actors.spawn_actor_from_class(cls,point,rotation),f'Spawn {cls}')

def vector(value):
    return [round(value.x,4),round(value.y,4),round(value.z,4)]

def asset_bounds(asset, label):
    path = WORK / (label + '_asset.t3d')
    task=u.AssetExportTask()
    task.object=asset
    task.filename=str(path)
    task.exporter=u.ObjectExporterT3D()
    task.prompt=False
    task.automated=True
    if u.Exporter.run_asset_export_task(task):
        result=re.search(r'^\s*Bounds=(.+)$',path.read_text(encoding='utf-8-sig',errors='replace'),re.MULTILINE)
        return result.group(1).strip() if result else None
    return None

def render(name, position):
    camera.set_actor_location(position,False,True)
    camera.set_actor_rotation(u.MathLibrary.find_look_at_rotation(position,u.Vector(0,0,113)),True)
    capture.capture_scene()
    u.RenderingLibrary.export_render_target(world, target, str(WORK), name+'.png')

def apply_profile(requested, reset=False):
    constraints = list(sub.get_body_constraints(mh))
    for c in constraints:
        label = str(c.name)
        value, active = baseline[label]
        c.target_measurement = requested.get(label,value)
        c.is_active = active or label in requested
    if requested or reset:
        sub.set_body_constraints(mh, constraints)
        sub.commit_body_state(mh)
    sub.assemble_for_preview(character=mh)
    returned = sub.get_body_constraints(mh)
    return {'targets':{str(c.name):c.target_measurement for c in returned if c.is_active}}

def dump_component_mesh(component, name):
    mesh = u.new_object(u.DynamicMesh)
    opts = u.GeometryScriptCopyMeshFromComponentOptions(want_normals=False, want_tangents=False)
    _, _, outcome = u.GeometryScript_SceneUtils.copy_mesh_from_component(component, mesh, opts, True)
    must(outcome == u.GeometryScriptOutcomePins.SUCCESS, component.get_name())
    _, positions, gaps = u.GeometryScript_MeshQueries.get_all_vertex_positions(mesh, False)
    _, triangles, _ = u.GeometryScript_MeshQueries.get_all_triangle_indices(mesh, True)
    must(not gaps, "La malla de diagnóstico contiene índices de vértice vacíos")
    verts = u.GeometryScript_List.convert_vector_list_to_array(positions)
    faces = u.GeometryScript_List.convert_triangle_list_to_array(triangles)
    path = WORK / f"{name}_{component.get_name()}.obj"
    with path.open("w", encoding="utf-8") as file:
        for point in verts:
            file.write(f"v {point.x / 100} {-point.y / 100} {point.z / 100}\n")
        for tri in faces:
            file.write(f"f {tri.x + 1} {tri.z + 1} {tri.y + 1}\n")
    return {"file": path.name, "vertices": len(verts), "triangles": len(faces)}


def isolate_components(actor, name):
    targets = list(actor.get_components_by_class(u.SkeletalMeshComponent))
    targets.extend(actor.get_components_by_class(u.ChaosClothComponent))
    result = []
    geometry = {}
    for component in targets:
        label = component.get_name()
        visible = component.is_visible()
        if not visible:
            continue
        try:
            geometry[label] = dump_component_mesh(component, name)
        except Exception as exc:
            geometry[label] = repr(exc)
        component.set_visibility(False, False)
        try:
            yield .3
            capture_name = f"diagnostico_{name}_sin_{label}"
            render(capture_name, ANGLES['frente'])
            yield .4
            result.append(capture_name + ".png")
        finally:
            component.set_visibility(visible, False)
    return {'captures': result, 'geometry': geometry}


def run():
    actor = must(sub.spawn_meta_human_actor(mh,True),'Spawn MetaHuman preview')
    try:
        for index,(name, requested) in enumerate(PROFILES):
            row=apply_profile(requested, reset=index > 0)
            REPORT['profiles'][name]=row
            flush()
            yield 6 if index == 0 else 3
            outfitted=[]
            for component in actor.get_components_by_class(u.ChaosClothComponent):
                asset=component.get_asset()
                if not asset:
                    continue
                origin, extent, radius = u.SystemLibrary.get_component_bounds(component)
                outfitted.append({
                    'component':component.get_name(), 'asset':asset.get_name(),
                    'bounds_origin_cm':vector(origin), 'bounds_extent_cm':vector(extent),
                    'render_asset_bounds':asset_bounds(asset,name),
                    'materials':[component.get_material(i).get_name() if component.get_material(i) else None
                                 for i in range(component.get_num_materials())],
                })
            body_component = next(c for c in actor.get_components_by_class(u.SkeletalMeshComponent) if c.get_name() == 'Body')
            row['head_bone_cm'] = vector(body_component.get_socket_location('head'))
            row['outfits']=outfitted
            row['components']=[c.get_class().get_name() for c in actor.get_components_by_class(u.MeshComponent)]
            flush()
            for angle, position in ANGLES.items():
                render('final_'+name+'_'+angle, position)
                yield 0.4
            row['captures']=['final_'+name+'_'+angle+'.png' for angle in ANGLES]
            if name == os.environ.get('NPC02_CAPTURE_DIAGNOSTIC'):
                row['diagnostic'] = yield from isolate_components(actor, name)
            flush()
        if os.environ.get('NPC02_CAPTURE_MOTION') != '1':
            return
        try:
            apply_profile({}, reset=True)
            yield 3
            body_component = next(c for c in actor.get_components_by_class(u.SkeletalMeshComponent) if c.get_name() == 'Body')
            clip = must(u.load_asset('/MetaHumanCharacter/Optional/Animation/TemplateAnimations/Technical_Loops/BodyROM/mhc_body_rom_body'),'Load BodyROM')
            body_component.set_update_animation_in_editor(True)
            body_component.play_animation(clip,False)
            body_component.set_play_rate(0.0)
            changes=[]
            for frame, offset in enumerate((0.2,0.35,0.5)):
                body_component.set_position(offset * clip.get_play_length(),False)
                yield 0.6
                hand=vector(body_component.get_socket_location('hand_r'))
                changes.append(hand)
                render(f'anim_rom_{frame}',ANGLES['tres_cuartos'])
                yield 0.4
            REPORT['animation']={'clip':clip.get_path_name(),'right_hand_cm':changes,'motion_observed':len({tuple(p) for p in changes})>1}
        except Exception:
            REPORT['animation']={'error':traceback.format_exc()}
        flush()
    finally:
        actors.destroy_actor(actor)

def finish():
    if sub.is_object_added_for_editing(mh):
        sub.remove_object_to_edit(mh)
    u.unregister_slate_post_tick_callback(handle)
    u.EditorPythonScripting.set_keep_python_script_alive(False)
    u.SystemLibrary.quit_editor()

def tick(delta_time):
    global due
    if time.monotonic() < due:
        return
    try:
        due=float('inf')
        delay=next(work)
        due=time.monotonic()+delay
    except StopIteration:
        REPORT['complete']=True
        flush()
        finish()
    except Exception:
        REPORT['error']=traceback.format_exc()
        flush()
        u.log_error(REPORT['error'])
        finish()

try:
    if not (Path(u.Paths.project_dir()).resolve() / 'NPC_MetaHuman_LAB.uproject').is_file():
        raise RuntimeError('Ejecutar exclusivamente en NPC_MetaHuman_LAB.')
    WORK.mkdir(parents=True, exist_ok=True)
    actors=u.get_editor_subsystem(u.EditorActorSubsystem)
    sub=u.get_editor_subsystem(u.MetaHumanCharacterEditorSubsystem)
    world=must(u.EditorLoadingAndSavingUtils.new_blank_map(False),'Create unsaved capture map')
    mh=must(u.load_asset(BASE+'/MH_NPC02_Validacion'),'Load saved MetaHuman')
    wi=must(u.load_asset(BASE+'/WI_OA_'+LABEL),'Load saved wardrobe item')
    collection=mh.internal_collection
    REPORT['persisted_items']=[str(k) for k in collection.get_item_keys_for_wardrobe_item(wi)]
    REPORT['instance_api']=[k for k in dir(collection.default_instance) if any(s in k for s in ('slot','assembl','item'))]
    key=must(list(collection.get_item_keys_for_wardrobe_item(wi)), 'Persisted wardrobe registration')[0]
    REPORT['prior_selections']=[s.export_text() for s in collection.default_instance.get_slot_selection_data()]
    collection.default_instance.set_single_slot_selection('Outfits',key)
    REPORT['capture_selections']=[s.export_text() for s in collection.default_instance.get_slot_selection_data()]
    flush()
    must(sub.try_add_object_to_edit(mh),'Open character state')
    baseline={str(c.name):(c.target_measurement,c.is_active) for c in sub.get_body_constraints(mh)}
    for rotation,intensity in [(u.Rotator(pitch=-22,yaw=-97),6.0),(u.Rotator(pitch=-12,yaw=-44),3.0),(u.Rotator(pitch=-28,yaw=130),1.2)]:
        light=place(u.DirectionalLight,u.Vector(0,0,250),rotation)
        light.get_component_by_class(u.DirectionalLightComponent).set_intensity(intensity)
    camera=place(u.SceneCapture2D,ANGLES['frente'])
    capture=camera.get_component_by_class(u.SceneCaptureComponent2D)
    target=must(u.RenderingLibrary.create_render_target2d(world,750,850,u.TextureRenderTargetFormat.RTF_RGBA8),'Create capture target')
    capture.set_editor_properties({'texture_target':target,'capture_source':u.SceneCaptureSource.SCS_FINAL_COLOR_LDR,
                                   'capture_every_frame':False,'capture_on_movement':False,'fov_angle':29.0})
    work=run()
    due=time.monotonic()+2
    u.EditorPythonScripting.set_keep_python_script_alive(True)
    handle=u.register_slate_post_tick_callback(tick)
except Exception:
    REPORT['error']=traceback.format_exc()
    flush()
    raise
