"""Capture skeletal clothing with the native MetaHuman Creator animation driver.

Run inside NPC_MetaHuman_LAB with a rigged test character and NPC02MeshProbe.
NPC02_CREATOR_JOB points to the JSON with character, output and wardrobe items.
Items can map to a path or to a record with an item path, optional character
override, and an optional body profile. Additional clips, per-clip sample times
(normalized fractions) and LODs are optional. export_basis exports the garment
bind positions and the corresponding deformation basis for each clip sample.
export_weights records effective cloth weights for every sample and body weights
once per item.
"""
import hashlib
import json
import math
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
         'calf_l', 'foot_l', 'pelvis', 'spine_05', 'neck_01', 'clavicle_l',
         'upperarm_l', 'lowerarm_l', 'hand_l', 'thigh_r')


def skeleton(actor):
    return actor.get_component_by_class(u.SkeletalMeshComponent)


def play_clip(animation, clip):
    animation.set_editor_properties({
        'primary_animation': clip, 'secondary_animation': clip, 'play_rate': 1.0,
        'current_play_time': 0.0, 'is_scrubbing': False, 'is_paused': False,
        'is_animation_playing': True,
    })


def pose_at(animation, seconds):
    animation.set_editor_properties({
        'is_paused': True, 'is_scrubbing': True, 'current_play_time': seconds,
    })


def apply_profile(character, requested):
    subsystem = u.get_editor_subsystem(u.MetaHumanCharacterEditorSubsystem)
    constraints = list(subsystem.get_body_constraints(character))
    unknown = set(requested) - {str(constraint.name) for constraint in constraints}
    if unknown:
        raise ValueError(f'Medidas corporales desconocidas: {sorted(unknown)}')
    for constraint in constraints:
        label = str(constraint.name)
        if label in requested:
            constraint.target_measurement = requested[label]
            constraint.is_active = True
    subsystem.set_body_constraints(character, constraints)
    subsystem.commit_body_state(character)
    subsystem.assemble_for_preview(character=character)
    return {str(c.name): c.target_measurement for c in subsystem.get_body_constraints(character)
            if str(c.name) in requested}


def sample_pose(body, cloth, animation, folder, tag, seconds, export_basis=False, export_body_uv=False):
    sample = {'seconds': animation.get_editor_property('current_play_time'),
              'requested_seconds': seconds, 'joints_cm': {}}
    if abs(sample['seconds'] - seconds) > .001:
        raise RuntimeError(f'{folder.name}/{tag}: Creator cambió el tiempo solicitado.')
    for bone in BONES:
        joint = body.get_socket_location(bone)
        sample['joints_cm'][bone] = [joint.x, joint.y, joint.z]
    for part, component in (('body', body), ('cloth', cloth)):
        args = (component, str(folder), f'{tag}_{part}')
        if export_basis and part == 'cloth':
            info = u.NPC02MeshProbeLibrary.export_matrix_skinning(*args, True)
        else:
            info = u.NPC02MeshProbeLibrary.export_matrix_skinning(*args)
        if not info.startswith('lod='):
            raise RuntimeError(f'{folder.name}/{tag}/{part}: {info}')
        sample[part] = info
    if export_body_uv:
        uv = folder / f'{tag}_body_uv0.txt'
        if not u.NPC02MeshProbeLibrary.export_render_uv0(body, str(uv)):
            raise RuntimeError(f'{folder.name}/{tag}: no se pudo exportar UV0 corporal.')
        sample['body_uv'] = uv.name
        files = [uv, *(folder / f'{tag}_{part}_matrix.obj' for part in ('body', 'cloth'))]
        if export_basis:
            files.append(folder / f'{tag}_cloth_bind.obj')
        sample['sha256'] = {file.name: hashlib.sha256(file.read_bytes()).hexdigest() for file in files}
    return sample


def motion(job, output, report, save, pose_hook=None):
    editor = u.get_editor_subsystem(u.EditorAssetSubsystem)
    asset_editor = u.get_editor_subsystem(u.AssetEditorSubsystem)
    clip_paths = {name: '/MetaHumanCharacter/Optional/Animation/' + path for name, path in CLIPS.items()}
    clip_paths.update(job.get('clips', {}))
    if 'clip_selection' in job:
        clip_paths = {name: clip_paths[name] for name in job['clip_selection']}
    fractions = job.get('fractions', {})
    if fractions.keys() - clip_paths.keys() or any(
        not values or any(not isinstance(value, (int, float)) or not math.isfinite(value)
                          or not 0 <= value < 1 for value in values)
        or values != sorted(set(values)) for values in fractions.values()
    ):
        raise ValueError('Cada clip requiere fracciones únicas y crecientes dentro de [0, 1).')
    clips = {name: u.load_asset(path) for name, path in clip_paths.items()}
    missing = [clip_paths[name] for name, clip in clips.items() if not isinstance(clip, u.AnimSequence)]
    if missing:
        raise ValueError(f'AnimSequence no disponible: {missing}')
    if any(not isinstance(lod, int) or lod < 1 for lod in job.get('lods', [])):
        raise ValueError('Los LOD adicionales deben ser enteros positivos.')
    if job.get('lods') and 'rom' not in clips:
        raise ValueError('La comparación de LOD requiere el clip rom.')
    for label, item in job['items'].items():
        case = {'item': item} if isinstance(item, str) else item
        item_path = case['item']
        row = report['items'][label] = {'clips': {}}
        folder = output / label
        folder.mkdir()
        destination = f'/Game/NPC02_Civil_Preview/MH_Civil_{label}'
        if editor.does_asset_exist(destination):
            raise FileExistsError(destination)
        copy = editor.duplicate_asset(case.get('character', job['character']), destination)
        item = u.load_asset(item_path)
        if not copy or not item:
            raise RuntimeError(f'No se pudo preparar la previsualización para {label}.')
        if job.get('export_body_uv'):
            row['character'] = u.load_asset(case.get('character', job['character'])).get_path_name()
            row['wardrobe_item'] = item.get_path_name()
            row['outfit'] = u.NPC02MeshProbeLibrary.get_wardrobe_outfit_path(item)
            if not row['outfit']:
                raise RuntimeError(f'{label}: el Wardrobe Item carece de un Outfit válido.')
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
            if case.get('profile'):
                row['profile'] = apply_profile(copy, case['profile'])
                yield 4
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
                play_clip(animation, clip)
                yield .4
                for index, fraction in enumerate(fractions.get(name, FRACTIONS)):
                    seconds = clip.get_play_length() * fraction
                    pose_at(animation, seconds)
                    yield .45
                    tag = f'{name}_{index}'
                    diagnostics = (yield from pose_hook(body, cloth, folder, tag)) if pose_hook else {}
                    sample = sample_pose(body, cloth, animation, folder, tag, seconds, job.get('export_basis', False), job.get('export_body_uv', False))
                    sample.update(diagnostics)
                    frames.append(sample)
                    if job.get('export_weights'):
                        parts = [('cloth', cloth, tag)]
                        if name == next(iter(clips)) and index == 0:
                            parts.append(('body', body, 'reference'))
                        for part, component, suffix in parts:
                            filename = folder / f'{suffix}_{part}_weights.json'
                            result = u.NPC02MeshProbeLibrary.export_weight_evidence(component, str(filename))
                            if not result.startswith('vertices='):
                                raise RuntimeError(f'{filename.name}: {result}')
                    save()
            if job.get('lods'):
                row['lods'] = {}
                sync = cloth.get_owner().get_component_by_class(u.LODSyncComponent)
                if sync is None:
                    row['lod_error'] = 'El actor de Creator carece de LODSyncComponent.'
                else:
                    for lod in job['lods']:
                        sync.set_editor_property('forced_lod', lod)
                        for part in (body, cloth):
                            part.set_forced_lod(lod + 1)
                        yield .8
                        animation = skeleton(driver).get_anim_instance()
                        play_clip(animation, clips['rom'])
                        yield .4
                        seconds = clips['rom'].get_play_length() * FRACTIONS[-1]
                        pose_at(animation, seconds)
                        yield .45
                        actual = animation.get_editor_property('current_play_time')
                        if abs(actual - seconds) > .001:
                            row['lods'][lod] = {'error': 'Creator no mantuvo el tiempo solicitado.',
                                                'seconds': actual, 'requested_seconds': seconds}
                            save()
                            continue
                        try:
                            row['lods'][lod] = sample_pose(
                                body, cloth, animation, folder, f'lod_{lod}', seconds,
                                export_body_uv=job.get('export_body_uv', False),
                            )
                        except RuntimeError as error:
                            row['lods'][lod] = {'error': str(error)}
                        save()
        finally:
            asset_editor.close_all_editors_for_asset(copy)
        yield 1


def start(job_file, pose_hook=None):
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

    work = motion(job, output, report, save, pose_hook)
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
