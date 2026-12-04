"""Capture skeletal clothing with the native MetaHuman Creator animation driver.

Run inside NPC_MetaHuman_LAB with a rigged test character and NPC02MeshProbe.
NPC02_CREATOR_JOB points to the JSON with character, output and wardrobe items.
"""
import json
import os
from pathlib import Path
import re
import time
import traceback

import unreal as u


CLIPS = {
    'marcha': 'UEFNAnimPreset/Locomotion/AS_MH_Neutral_Walk_Loop_F',
    'carrera': 'UEFNAnimPreset/Locomotion/AS_MH_Neutral_Run_Loop_F',
    'rom': 'TemplateAnimations/Technical_Loops/BodyROM/mhc_body_rom_body',
}
FRACTIONS = (.12, .25, .40, .55, .72, .85)
BONES = ('clavicle_r', 'upperarm_r', 'lowerarm_r', 'hand_r', 'thigh_l',
         'calf_l', 'foot_l', 'pelvis', 'spine_05', 'neck_01', 'clavicle_l')


def skeleton(actor):
    return actor.get_component_by_class(u.SkeletalMeshComponent)


def pose_at(animation, seconds):
    animation.set_editor_properties({
        'is_paused': True, 'is_scrubbing': True, 'current_play_time': seconds,
    })


def motion(job, output, report, save):
    editor = u.get_editor_subsystem(u.EditorAssetSubsystem)
    asset_editor = u.get_editor_subsystem(u.AssetEditorSubsystem)
    clips = {name: u.load_asset('/MetaHumanCharacter/Optional/Animation/' + path)
             for name, path in CLIPS.items()}
    for label, item_path in job['items'].items():
        row = report['items'][label] = {'clips': {}}
        folder = output / label
        folder.mkdir()
        destination = f'/Game/NPC02_Civil_Preview/MH_Civil_{label}'
        if editor.does_asset_exist(destination):
            raise FileExistsError(destination)
        copy = editor.duplicate_asset(job['character'], destination)
        item = u.load_asset(item_path)
        if not copy or not item:
            raise RuntimeError(f'No se pudo preparar la previsualización para {label}.')
        palette = copy.internal_collection
        keys = list(palette.get_item_keys_for_wardrobe_item(item))
        if not keys:
            palette.try_add_item_from_wardrobe_item('Outfits', item)
            keys = list(palette.get_item_keys_for_wardrobe_item(item))
        key, = keys
        palette.default_instance.set_single_slot_selection('Outfits', key)
        before = {actor.get_path_name() for actor in u.ObjectIterator(u.MetaHumanInvisibleDrivingActor)}
        asset_editor.open_editor_for_assets([copy])
        try:
            yield 8
            driver, = (actor for actor in u.ObjectIterator(u.MetaHumanInvisibleDrivingActor)
                       if actor.get_path_name() not in before and actor.get_world() and
                       skeleton(actor) and skeleton(actor).get_anim_instance())
            world = driver.get_world()
            cloth, = (component for component in u.ObjectIterator(u.ChaosClothComponent)
                      if component.get_owner() and component.get_owner().get_world() == world)
            body, = (component for component in cloth.get_owner().get_components_by_class(u.SkeletalMeshComponent)
                     if component.get_name() == 'Body')
            animation = skeleton(driver).get_anim_instance()
            row['animation_class'] = animation.get_class().get_name()
            row['material_slots'] = [cloth.get_material(i).get_path_name()
                                     for i in range(cloth.get_num_materials()) if cloth.get_material(i)]
            for name, clip in clips.items():
                frames = row['clips'][name] = []
                animation.set_editor_properties({
                    'primary_animation': clip, 'secondary_animation': clip, 'play_rate': 1.0,
                    'current_play_time': 0.0, 'is_scrubbing': False, 'is_paused': False,
                    'is_animation_playing': True,
                })
                yield .4
                for index, fraction in enumerate(FRACTIONS):
                    seconds = clip.get_play_length() * fraction
                    pose_at(animation, seconds)
                    yield .45
                    sample = {'seconds': animation.get_editor_property('current_play_time'),
                              'requested_seconds': seconds, 'joints_cm': {}}
                    for bone in BONES:
                        joint = body.get_socket_location(bone)
                        sample['joints_cm'][bone] = [joint.x, joint.y, joint.z]
                    for part, component in (('body', body), ('cloth', cloth)):
                        info = u.NPC02MeshProbeLibrary.export_matrix_skinning(
                            component, str(folder), f'{name}_{index}_{part}')
                        if info.startswith('error:'):
                            raise RuntimeError(f'{label}/{name}/{part}: {info}')
                        sample[part] = info
                    frames.append(sample)
                    save()
        finally:
            asset_editor.close_all_editors_for_asset(copy)
        yield 1


def start(job_file):
    project = Path(u.Paths.project_dir()).resolve()
    if not (project / 'NPC_MetaHuman_LAB.uproject').is_file():
        raise RuntimeError('Ejecutar exclusivamente en NPC_MetaHuman_LAB.')
    job = json.loads(job_file.read_text(encoding='utf-8-sig'))
    if not job['items'] or any(not re.fullmatch(r'[A-Za-z][A-Za-z0-9_]*', name) for name in job['items']):
        raise ValueError('Usa nombres de prenda formados por letras, números y guiones bajos.')
    output = (job_file.parent / job['output']).resolve()
    if not output.is_relative_to(project):
        raise ValueError('La salida debe estar dentro de NPC_MetaHuman_LAB.')
    output.mkdir()
    report = {'character': job['character'], 'items': {}}

    def save():
        (output / 'creator.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')

    work = motion(job, output, report, save)
    due = time.monotonic() + 1

    def tick(_delta):
        nonlocal due
        if time.monotonic() < due:
            return
        try:
            due = float('inf')
            delay = next(work)
            due = time.monotonic() + delay
            return
        except StopIteration:
            report['complete'] = True
        except Exception:
            report['error'] = traceback.format_exc()
            u.log_error(report['error'])
        save()
        u.unregister_slate_post_tick_callback(handle)
        u.EditorPythonScripting.set_keep_python_script_alive(False)
        u.SystemLibrary.quit_editor()

    u.EditorPythonScripting.set_keep_python_script_alive(True)
    handle = u.register_slate_post_tick_callback(tick)


if __name__ == '__main__':
    start(Path(os.environ['NPC02_CREATOR_JOB']).resolve())
