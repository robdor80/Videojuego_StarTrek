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
extra_angles = {
    'lateral': u.Vector(340, 0, 119),
    'posterior': u.Vector(0, -340, 119),
}
if os.environ.get('NPC02_CAPTURE_ALL_ANGLES') == '1':
    ANGLES.update(extra_angles)
if os.environ.get('NPC02_CAPTURE_SWEEP') == '1':
    ANGLES = {'frente': ANGLES['frente']}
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
    must(not gaps, "La malla de diagnÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â³stico contiene ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â­ndices de vÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â©rtice vacÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â­os")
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


def sample_skinning(actor, name):
    probe = u.NPC02MeshProbeLibrary
    result = {}
    for component in actor.get_components_by_class(u.SkinnedMeshComponent):
        label = component.get_name()
        if label not in ('Body', 'Face') and not isinstance(component, u.ChaosClothComponent):
            continue
        tag = f'{name}_{label}'
        if os.environ.get('NPC02_CAPTURE_MATRIX') == '1':
            result[label] = {'matrix': probe.export_matrix_skinning(component, str(WORK), tag)}
            continue
        result[label] = {'cpu': probe.export_skinning(component, str(WORK), tag)}
        output = WORK / (tag + '_gpu.obj')
        result[label]['gpu_requested'] = probe.queue_gpu_capture(component, str(output))
    return result


def sample_depth(actor, name):
    depth_target = must(u.RenderingLibrary.create_render_target2d(
        world, 750, 850, u.TextureRenderTargetFormat.RTF_RGBA32F
    ), "Create depth target")
    options = ('texture_target', 'capture_source', 'primitive_render_mode')
    original = {key: capture.get_editor_property(key) for key in options}
    position = ANGLES['frente']
    camera.set_actor_location(position, False, True)
    camera.set_actor_rotation(u.MathLibrary.find_look_at_rotation(position, u.Vector(0, 0, 113)), True)
    capture.set_editor_properties({
        'texture_target': depth_target,
        'capture_source': u.SceneCaptureSource.SCS_SCENE_DEPTH,
        'primitive_render_mode': u.SceneCapturePrimitiveRenderMode.PRM_USE_SHOW_ONLY_LIST,
    })
    files = {}
    try:
        for component in actor.get_components_by_class(u.SkinnedMeshComponent):
            label = component.get_name()
            if label not in ('Body', 'Face') and not isinstance(component, u.ChaosClothComponent):
                continue
            capture.clear_show_only_components()
            capture.show_only_component(component)
            capture.capture_scene()
            path = WORK / f"{name}_{label}_depth.f32"
            must(u.NPC02MeshProbeLibrary.save_depth(depth_target, str(path)), f"depth of {label}")
            files[label] = path.name
    finally:
        capture.clear_show_only_components()
        capture.set_editor_properties(original)
        u.RenderingLibrary.release_render_target2d(depth_target)
    return files


def run():
    respawn = os.environ.get('NPC02_CAPTURE_RESPAWN', '1') == '1'
    REPORT['actor_per_anatomy'] = respawn
    actor = None if respawn else must(sub.spawn_meta_human_actor(mh, True), 'Spawn MetaHuman preview')
    try:
        for index,(name, requested) in enumerate(PROFILES):
            if respawn and actor is not None:
                actors.destroy_actor(actor)
                actor = None
            row=apply_profile(requested, reset=index > 0)
            if respawn:
                actor = must(sub.spawn_meta_human_actor(mh, True), 'Spawn evaluated MetaHuman preview')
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
            case_angles = {'frente': ANGLES['frente']} if name.startswith('barrido_') else ANGLES
            for angle, position in case_angles.items():
                render('final_'+name+'_'+angle, position)
                yield 0.4
            row['captures']=['final_'+name+'_'+angle+'.png' for angle in case_angles]
            if index > 0 and os.environ.get('NPC02_CAPTURE_REFRESH') in ('1', 'native'):
                face = next(c for c in actor.get_components_by_class(u.SkeletalMeshComponent)
                            if c.get_name() == 'Face')
                if os.environ.get('NPC02_CAPTURE_REFRESH') == 'native':
                    u.NPC02MeshProbeLibrary.reregister_preview_component(face)
                else:
                    face.set_visibility(False, False)
                    yield 0.3
                    face.set_visibility(True, False)
                yield 0.5
                filename = f'refresh_{name}_frente'
                render(filename, ANGLES['frente'])
                row['face_refresh_capture'] = filename + '.png'
            if os.environ.get('NPC02_CAPTURE_DEPTH') == '1':
                row['render_depth'] = sample_depth(actor, name)
            if os.environ.get('NPC02_CAPTURE_SKINNING') == '1':
                row['anatomical_joints_cm'] = {bone: vector(body_component.get_socket_location(bone))
                                                for bone in ('pelvis', 'spine_05', 'neck_01')}
                row['skinning'] = sample_skinning(actor, name)
                flush()
                yield 0.6
                for label in row['skinning']:
                    row['skinning'][label]['gpu_written'] = (WORK / f'{name}_{label}_gpu.obj').is_file()
            if name == os.environ.get('NPC02_CAPTURE_DIAGNOSTIC'):
                row['diagnostic'] = yield from isolate_components(actor, name)
            flush()
        if os.environ.get('NPC02_CAPTURE_MOTION') != '1':
            return
        if actor is not None:
            actors.destroy_actor(actor)
        apply_profile({}, reset=True)
        actor = must(sub.spawn_meta_human_actor(mh, True), 'Spawn motion preview')
        yield 3
        body_component = next(c for c in actor.get_components_by_class(u.SkeletalMeshComponent)
                              if c.get_name() == 'Body')
        body_component.set_update_animation_in_editor(True)
        body_component.visibility_based_anim_tick_option = u.VisibilityBasedAnimTickOption.ALWAYS_TICK_POSE_AND_REFRESH_BONES
        components = [c for c in actor.get_components_by_class(u.SkinnedMeshComponent)
                      if c.get_name() in ('Body', 'Face') or isinstance(c, u.ChaosClothComponent)]
        bind_leader = os.environ.get('NPC02_CAPTURE_MOTION_BIND_LEADER') == '1'
        REPORT['motion_cloth_leader_override'] = bind_leader
        skin_only = os.environ.get('NPC02_CAPTURE_MOTION_SKIN_ONLY') == '1'
        REPORT['motion_cloth_skin_only'] = skin_only
        if skin_only:
            for component in components:
                if isinstance(component, u.ChaosClothComponent):
                    component.set_enable_simulation(False)
        if bind_leader:
            for component in components:
                if isinstance(component, u.ChaosClothComponent):
                    component.set_leader_pose_component(body_component, True, False)
        bones = ('hand_r', 'foot_l', 'foot_r', 'calf_l', 'spine_05', 'pelvis')
        REPORT['motion_components'] = {}
        for component in components:
            data = REPORT['motion_components'][component.get_name()] = {}
            methods = {'parent':('get_attach_parent',()),'bone_count':('get_num_bones',()),
                       'pelvis_index':('get_bone_index',('pelvis',)), 'thigh_index':('get_bone_index',('thigh_l',))}
            for key, (method, args) in methods.items():
                if hasattr(component, method):
                    value = getattr(component, method)(*args)
                    data[key] = value.get_name() if isinstance(value, u.Object) else value
            try:
                leader = component.get_editor_property('leader_pose_component')
                data['leader'] = leader.get_name() if leader else None
            except Exception:
                pass
        clips = {
            'marcha': 'UEFNAnimPreset/Locomotion/AS_MH_Neutral_Walk_Loop_F',
            'carrera': 'UEFNAnimPreset/Locomotion/AS_MH_Neutral_Run_Loop_F',
            'rom': 'TemplateAnimations/Technical_Loops/BodyROM/mhc_body_rom_body',
        }
        REPORT['animation'] = {}
        for label, path in clips.items():
            entry = REPORT['animation'][label] = {}
            try:
                clip = must(u.load_asset('/MetaHumanCharacter/Optional/Animation/' + path), 'Load ' + path)
                entry['clip'] = clip.get_path_name()
                entry['frames'] = {}
                body_component.play_animation(clip, False)
                body_component.set_play_rate(0.0)
                yield .6
                for frame, fraction in enumerate((.05, .25, .45, .65, .85)):
                    seconds = fraction * clip.get_play_length()
                    if os.environ.get('NPC02_CAPTURE_EVALUATE_ANIMATION') == '1':
                        must(u.NPC02MeshProbeLibrary.evaluate_preview_animation(body_component, seconds),
                             'Evaluate preview animation')
                    else:
                        body_component.set_position(seconds, False)
                    yield .55
                    tag = f'anim_{label}_{frame}'
                    render(tag, ANGLES['tres_cuartos'])
                    if os.environ.get('NPC02_CAPTURE_MOTION_DEPTH') == '1':
                        depth = sample_depth(actor, tag)
                    else:
                        depth = {}
                    entry['frames'][tag] = {
                        'time_seconds': fraction * clip.get_play_length(),
                        'render_depth': depth,
                        'joints_cm': {bone: vector(body_component.get_socket_location(bone)) for bone in bones},
                        'skinning': sample_skinning(actor, tag),
                        'component_sockets_cm': {
                            comp.get_name(): {bone: vector(comp.get_socket_location(bone))
                                              for bone in ('pelvis','thigh_l','calf_l','hand_r')}
                            for comp in components
                        },
                    }
                    yield .3
                poses = [row['joints_cm'] for row in entry['frames'].values()]
                entry['max_joint_change_cm'] = round(max(
                    (sum((a - b) ** 2 for a, b in zip(pose[bone], poses[0][bone])) ** .5)
                    for pose in poses for bone in bones), 4)
                entry['motion_observed'] = entry['max_joint_change_cm'] > .1
            except Exception:
                entry['error'] = traceback.format_exc()
            flush()
        REPORT['lod'] = {}
        if hasattr(u, 'LODSyncComponent'):
            sync = actor.get_component_by_class(u.LODSyncComponent)
            if sync:
                for lod in (0, 1, 2, 3, 0):
                    label = f'lod_{lod}_step_{len(REPORT["lod"])}'
                    try:
                        sync.set_editor_property('forced_lod', lod)
                        if bind_leader:
                            for component in components:
                                component.set_forced_lod(lod + 1)
                        yield .8
                        REPORT['lod'][label] = sample_skinning(actor, label)
                        render(label, ANGLES['tres_cuartos'])
                        yield .3
                    except Exception:
                        REPORT['lod'][label] = {'error': traceback.format_exc()}
                    flush()
        flush()
    finally:
        if actor is not None:
            actors.destroy_actor(actor)

def finish():
    if sub.is_object_added_for_editing(mh):
        sub.remove_object_to_edit(mh)
    u.unregister_slate_post_tick_callback(handle)
    u.EditorPythonScripting.set_keep_python_script_alive(False)
    callback = globals().get('next_capture_job', u.SystemLibrary.quit_editor)
    callback()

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
    custom_wardrobe = os.environ.get('NPC02_CAPTURE_WARDROBE')
    wi=must(u.load_asset(custom_wardrobe or BASE+'/WI_OA_'+LABEL),'Load saved wardrobe item')
    collection=mh.internal_collection
    if custom_wardrobe and not collection.get_item_keys_for_wardrobe_item(wi):
        collection.try_add_item_from_wardrobe_item('Outfits', wi)
    REPORT['persisted_items']=[str(k) for k in collection.get_item_keys_for_wardrobe_item(wi)]
    REPORT['instance_api']=[k for k in dir(collection.default_instance) if any(s in k for s in ('slot','assembl','item'))]
    key=must(list(collection.get_item_keys_for_wardrobe_item(wi)), 'Persisted wardrobe registration')[0]
    REPORT['prior_selections']=[s.export_text() for s in collection.default_instance.get_slot_selection_data()]
    collection.default_instance.set_single_slot_selection('Outfits',key)
    REPORT['capture_selections']=[s.export_text() for s in collection.default_instance.get_slot_selection_data()]
    flush()
    must(sub.try_add_object_to_edit(mh),'Open character state')
    baseline={str(c.name):(c.target_measurement,c.is_active) for c in sub.get_body_constraints(mh)}
    lights = [(u.Rotator(pitch=-22, yaw=-97), 6.0), (u.Rotator(pitch=-12, yaw=-44), 3.0),
              (u.Rotator(pitch=-28, yaw=130), 1.2)]
    if os.environ.get('NPC02_CAPTURE_STUDIO') == '1':
        lights.extend((u.Rotator(pitch=-18, yaw=yaw), intensity)
                      for yaw, intensity in ((90, 5.0), (0, 2.3), (180, 2.3)))
    for rotation, intensity in lights:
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
