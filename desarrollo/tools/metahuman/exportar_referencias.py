"""Export parametric MetaHuman Full Body references without editing the source.

Run in UnrealEditor.exe with rendering enabled. NPC02_REFERENCE_JOB points to a JSON
file containing character, standard_body, destination, output_dir and profiles.
"""
import json
import os
from pathlib import Path
import re

import unreal as u


def save_fbx(mesh, path):
    task = u.AssetExportTask()
    task.object = mesh
    task.filename = str(path)
    task.automated = True
    task.prompt = False
    task.exporter = u.SkeletalMeshExporterFBX()
    options = u.FbxExportOption()
    options.set_editor_property("level_of_detail", False)
    task.options = options
    if not u.Exporter.run_asset_export_task(task):
        raise RuntimeError(f"No se pudo exportar {path}.")


def apply_profile(subsystem, character, baseline, profile):
    invalid = profile.keys() - baseline.keys()
    if invalid:
        raise ValueError(f"Medidas desconocidas: {sorted(invalid)}")
    constraints = list(subsystem.get_body_constraints(character))
    for constraint in constraints:
        label = str(constraint.name)
        value, active = baseline[label]
        constraint.target_measurement = profile.get(label, value)
        constraint.is_active = active or label in profile
    subsystem.set_body_constraints(character, constraints)
    subsystem.commit_body_state(character)


def export_reference(editor, character, path):
    params = u.MetaHumanGeometryExportParams(
        project_path=path, head_skeletal_mesh=False, body_skeletal_mesh=False,
        full_body_skeletal_mesh=True, overwrite_existing_assets=False,
    )
    u.MetaHumanCharacterExportBlueprintLibrary.export_geometry(character, params)
    meshes = [mesh for ref in editor.list_assets(path, False, False)
              if isinstance(mesh := u.load_asset(ref), u.SkeletalMesh)]
    mesh, = meshes
    if not editor.save_loaded_asset(mesh, False):
        raise RuntimeError(f"No se pudo guardar {mesh.get_path_name()}.")
    return mesh


def main():
    if not (Path(u.Paths.project_dir()).resolve() / "NPC_MetaHuman_LAB.uproject").is_file():
        raise RuntimeError("Ejecutar exclusivamente en NPC_MetaHuman_LAB.")
    config = json.loads(Path(os.environ["NPC02_REFERENCE_JOB"]).read_text(encoding="utf-8-sig"))
    destination = config["destination"]
    profiles = config["profiles"]
    if not re.fullmatch(r"/Game/(?:[A-Za-z0-9_]+/)*NPC02_[A-Za-z0-9_]+", destination):
        raise ValueError("Usa una carpeta de salida NPC02_* bajo /Game.")
    if not profiles or any(not re.fullmatch(r"[A-Za-z][A-Za-z0-9_]*", name) for name in profiles):
        raise ValueError("Los nombres de talla deben ser identificadores alfanuméricos.")
    if "estandar" in {name.casefold() for name in profiles}:
        raise ValueError("Estandar está reservado para el cuerpo fuente.")
    editor = u.get_editor_subsystem(u.EditorAssetSubsystem)
    if editor.does_directory_exist(destination):
        raise FileExistsError(destination)
    output = Path(config["output_dir"]).resolve()
    for name in ("Estandar", *profiles):
        if (output / (name + ".fbx")).exists() or (output / (name + ".json")).exists():
            raise FileExistsError(output / name)
    standard = u.load_asset(config["standard_body"])
    if not isinstance(standard, u.SkeletalMesh):
        raise TypeError("El cuerpo estándar debe ser una SkeletalMesh Full Body.")
    character_path = destination + "/CopiaTemporal/MH_NPC02_Referencia"
    character = editor.duplicate_asset(config["character"], character_path)
    subsystem = u.get_editor_subsystem(u.MetaHumanCharacterEditorSubsystem)
    if not character or not subsystem.try_add_object_to_edit(character):
        raise RuntimeError("No se pudo abrir la copia del MetaHuman.")
    try:
        baseline = {str(c.name): (c.target_measurement, c.is_active)
                    for c in subsystem.get_body_constraints(character)}
        output.mkdir(parents=True, exist_ok=True)
        save_fbx(standard, output / "Estandar.fbx")
        for name, profile in profiles.items():
            apply_profile(subsystem, character, baseline, profile)
            mesh = export_reference(editor, character, destination + "/" + name)
            save_fbx(mesh, output / (name + ".fbx"))
            result = {"body": mesh.get_path_name(), "targets": profile}
            (output / (name + ".json")).write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    finally:
        subsystem.remove_object_to_edit(character)


if __name__ == "__main__":
    main()
