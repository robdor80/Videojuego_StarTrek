"""Verify the frozen historical contract and A2 hand-off in the current tree."""
import hashlib
import subprocess
import json
from pathlib import Path

root = Path(__file__).resolve().parents[5]
fixture_dir = root / "desarrollo/integration/f04/tests/fixtures"
manifest = json.loads((fixture_dir / "history_reference_v2.json").read_bytes())
for name, digest in manifest["contract_files"].items():
    assert hashlib.sha256((root / name).read_bytes().replace(b"\r\n", b"\n")).hexdigest() == digest, name
for name, digest in manifest["provenance_files"].items():
    assert hashlib.sha256((root / name).read_bytes()).hexdigest() == digest, name
for campaign in manifest["campaigns"].values():
    for key, digest in (("oracle", "sha256"), ("acceptance", "acceptance_sha256")):
        name = campaign[key]
        assert hashlib.sha256((root / name).read_bytes()).hexdigest() == campaign[digest], name
handoff = (root / "proyecto/docs/roadmap/lore_05_f/MATRIZ_DE_HANDOFF_Y_DEUDAS.md").read_text(encoding="utf-8")
criteria = next(line for line in handoff.splitlines() if line.startswith("| HOF-02 |"))
for source in ("template 5", "1.800+400", "1.282", "20 profesionales civiles", "Guinan", "16 VAL-TEC", "Defiant", "pendientes"):
    assert source in criteria, source
profile = json.loads((root / "mundo/lore/starships/individual_ships/project_valhalla_enterprise_d_v0.1.json")
                     .read_bytes())
historical = profile["author_decision_2026_12_16_population"]
current = profile["current_a2_population_policy"]
assert historical["sole_authorized_civilian_resident"] == current["ten_forward_head"] == "Guinan"
assert (current["military_design_slots"], current["authorized_civilian_professionals"],
        current["nominal_individuals"]) == (1282, 20, 1302)
assert current["previous_campaigns_preserve_population_policy"]
assert current["physical_establishment_acceptance"] == "pending"
protected = ("desarrollo/integration/f04/tests/fixtures",
             "sistemas/catalogo_sistemas/S05_NPC_Tripulacion/exportaciones",
             "desarrollo/tools/generation/generate_starship_instance.py", ".github/workflows")
subprocess.run(("git", "diff", "--exit-code", "873adbc7adf1b08df197c0501238ec81accaed94", "--", *protected),
               cwd=root, check=True)
print("T15 PASS: frozen F04 contract, original campaign oracles and distinct HOF-02 checks")
