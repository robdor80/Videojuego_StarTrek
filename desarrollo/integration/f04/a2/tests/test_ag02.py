"""Check the frozen censo and the production generator's reproducible output."""
from collections import Counter
import importlib.util
from pathlib import Path
import subprocess
import sys
import tempfile

generator = Path(__file__).resolve().parents[1] / "generate_ag02.py"
spec = importlib.util.spec_from_file_location("generate_ag02", generator)
sys.dont_write_bytecode = True
ag02 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ag02)

before = ag02.CSV.read_bytes()
rows, _ = ag02.canonical_inputs()
assert len({r["plaza_id"] for r in rows}) == 1282
assert Counter(r["division"] for r in rows) == {
    "Operaciones": 1014, "Mando": 81, "Ciencias": 97, "Defiant": 48, "Infantería Estelar": 42,
}
assert sum(r["bloque_origen"] == "DEF-02" for r in rows) == 5
with tempfile.TemporaryDirectory(dir=sys.argv[1]) as output:
    first, second = (Path(output) / name for name in ("first.h", "second.h"))
    for destination in (first, second):
        subprocess.run([sys.executable, generator, "--out", destination], check=True)
    assert first.read_bytes() == second.read_bytes()
assert ag02.CSV.read_bytes() == before
print("T01 PASS: 1282 distinct positions, 1192 + 90, with 43 + 5 Defiant and 42 infantry")

reference = ag02.ROOT / "desarrollo/tools/generation/generate_starship_instance.py"
reference_spec = importlib.util.spec_from_file_location("generate_starship_instance", reference)
generic = importlib.util.module_from_spec(reference_spec)
reference_spec.loader.exec_module(generic)
ship = generic.generate(campaign_seed="ship_test_001", era_id="tng_ds9_voyager",
                        campaign_date="2372-01-01", operator="starfleet", role="science")
assert ship["ship"]["ship_id"].startswith("gen:starship:")
assert not ship["ship"]["canonical_identity_reserved"]
assert generic.validate(ship) == []
ship["ship"]["ship_id"] = "uss_enterprise_ncc_1701_d"
ship["ship"]["canonical_identity_reserved"] = True
assert "missing/invalid generated ship id" in generic.validate(ship)
assert "procedural fixture cannot claim canonical identity" in generic.validate(ship)
print("T02-GEN PASS: procedural producer and validation cannot claim commissioned A2")
