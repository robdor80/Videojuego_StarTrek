"""Convert multiple NPC02 jobs and persist an optional wardrobe validation character.

Run from NPC_MetaHuman_LAB with NPC02_BATCH pointing to a JSON file.
Relative FBX and fit-report paths are relative to the batch file.
"""
import json
import os
from pathlib import Path
import sys
import time
import traceback

import unreal as u

sys.path.insert(0, str(Path(__file__).parent))
from convertir_vestuario import convert


def equip(editor, template, destination, wardrobe):
    character = editor.duplicate_asset(template, destination + '/MH_NPC02_Validacion')
    if not character:
        raise RuntimeError(f'No se pudo duplicar {template}.')
    collection = character.internal_collection
    collection.try_add_item_from_wardrobe_item('Outfits', wardrobe)
    keys = list(collection.get_item_keys_for_wardrobe_item(wardrobe))
    if len(keys) != 1:
        raise RuntimeError(f'Registro de vestuario ambiguo: {wardrobe.get_path_name()}')
    collection.default_instance.set_single_slot_selection('Outfits', keys[0])
    if not editor.save_loaded_asset(character, False):
        raise RuntimeError(f'No se pudo guardar {character.get_path_name()}.')
    return character.get_path_name()


def main(path):
    if not (Path(u.Paths.project_dir()).resolve() / 'NPC_MetaHuman_LAB.uproject').is_file():
        raise RuntimeError('Ejecutar exclusivamente en NPC_MetaHuman_LAB.')
    config = json.loads(path.read_text(encoding='utf-8-sig'))
    jobs = config['jobs']
    directories = [job['destination'].casefold() for job in jobs]
    if not jobs or len(set(directories)) != len(jobs):
        raise ValueError('El lote necesita destinos únicos.')
    report = path.parent / config['report']
    if report.exists():
        raise FileExistsError(report)
    editor = u.get_editor_subsystem(u.EditorAssetSubsystem)
    result = {}
    for job in jobs:
        destination = job['destination']
        start = time.perf_counter()
        row = result[destination] = {}
        if 'body_hidden_face_map' in job:
            job['body_hidden_face_map'] = str(path.parent / job['body_hidden_face_map'])
        for entry in job.get('sizes', ()):
            for key in ('fbx', 'fit_report'):
                if key in entry:
                    entry[key] = str(path.parent / entry[key])
        try:
            wardrobe = convert(job)
            row['conversion_seconds'] = round(time.perf_counter() - start, 3)
            row['wardrobe'] = wardrobe.get_path_name()
            if 'character_template' in job:
                row['character'] = equip(editor, job['character_template'], destination, wardrobe)
            row['status'] = 'PASS'
        except Exception:
            row.update(status='FAIL', error=traceback.format_exc())
            u.log_warning(row['error'])
        row['total_seconds'] = round(time.perf_counter() - start, 3)
        report.write_text(json.dumps(result, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    return result


if __name__ == '__main__':
    result = main(Path(os.environ['NPC02_BATCH']).resolve())
    if any(row['status'] != 'PASS' for row in result.values()):
        raise RuntimeError('El lote contiene trabajos fallidos. Consulta el informe.')
