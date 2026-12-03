"""Run I3-002 historical recertification on native Windows in an isolated HOST worktree."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
from datetime import datetime, timezone

AUTH = "HOST-COMPAT-UD-03.02-I3-002"
CORE = "83bbecce496bbdd664caf4ce6871ed951229218f"
BASE = "d49024854eb0eda5cbbe9c96432e1f995d5bbcca"
MANIFEST = "1d5a8faf6915c8e710de564818b713d654f30b0b1faecc1b6c3efd788ea5acb7"
EXPECTED = {"1-365": (53, 41123), "2-365": (53, 47500),
            "3-365": (53, 177697), "4-365": (53, 382087),
            "5-365": (53, 433616), "5-730": (105, 866849)}
REPO = Path(__file__).resolve().parents[5]
F04 = REPO / "desarrollo/integration/f04"
TESTS = F04 / "tests"


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def digest(path):
    result = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            result.update(chunk)
    return result.hexdigest()


def git(*args):
    return subprocess.check_output(["git", "-C", str(REPO), *args], text=True).strip()


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def main(*, authorization=AUTH, candidate=CORE, candidate_ref="refs/pull/35/head"):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host-sha", required=True, help="Reviewed exact HOST code commit")
    parser.add_argument("--jobs", type=int, choices=(1, 2, 3), default=3)
    args = parser.parse_args()
    require(os.name == "nt" and sys.version_info >= (3, 10), "Native Windows and Python 3.10+ required")
    require(git("rev-parse", "HEAD") == args.host_sha, "Unexpected HOST HEAD")
    require(not git("status", "--porcelain", "--untracked-files=no"), "HOST tracked sources dirty")
    require(subprocess.run(["git", "-C", str(REPO), "merge-base", "--is-ancestor", BASE, args.host_sha]).returncode == 0,
            "HOST baseline is not an ancestor")
    primary = Path(git("rev-parse", "--path-format=absolute", "--git-common-dir")).resolve().parent
    lab = REPO.parent.resolve()
    require(REPO.name == "h" and lab.is_relative_to(primary / "laboratorios/host")
            and REPO != primary, "Use a dedicated worktree h inside laboratorios/host")
    registry_path = TESTS / "compatibility/authorizations.json"
    registry = read_json(registry_path)
    rows = [r for r in registry["authorizations"] if r["id"] == authorization]
    require(len(rows) == 1 and rows[0]["candidate_core_revision"] == candidate
            and rows[0]["host_contract_baseline"] == BASE
            and rows[0]["scope"] == "f04-historical-validation-only"
            and rows[0]["production_integration_authorized"] is False
            and rows[0]["manifest_sha256"] == MANIFEST
            and set(rows[0]["campaigns"]) == set(EXPECTED), "Unexpected authorization")
    manifest = TESTS / "fixtures/history_reference_v2.json"
    require(digest(manifest) == MANIFEST, "Historical manifest digest mismatch")
    output = lab / "r"
    output.mkdir(exist_ok=False)
    logs = output / "logs"
    logs.mkdir()
    temp = output / "t"
    temp.mkdir()
    (output / "ref-temp").mkdir()
    env = os.environ.copy()
    env.update(TEMP=str(temp), TMP=str(temp), PYTHONDONTWRITEBYTECODE="1",
               F04_TEST_TEMP_ROOT=str(output / "ref-temp"))
    report = {"record": authorization, "status": "FAIL", "certification": "pending independent audit",
              "host_revision": args.host_sha, "candidate": candidate, "baseline": BASE,
              "manifest_sha256": MANIFEST, "authorization": rows[0],
              "authorization_sha256": digest(registry_path),
              "utc": datetime.now(timezone.utc).isoformat(),
              "environment": {"platform": platform.platform(), "machine": platform.machine(),
                              "python": sys.version}, "commands": {},
              "limitations": ["Unreal interactive and Android/ARM64 not covered",
                              "Other unchanged production regressions verified separately in PR CI"],
              "retention": "Keep task output for audit; no deletion by this script."}
    summary = output / "MSI-RESULTADO.json"

    def run(name, *command):
        command = [str(x) for x in command]
        path = logs / (name + ".log")
        print(f"START {name} -> {path}", flush=True)
        record = {"command": command}
        report["commands"][name] = record
        with path.open("wb") as stream:
            result = subprocess.run(command, cwd=REPO, env=env, stdout=stream, stderr=subprocess.STDOUT)
        record.update(exit=result.returncode, log_sha256=digest(path))
        print(f"END {name}: exit {result.returncode}", flush=True)
        require(result.returncode == 0, f"{name} failed; inspect {path}")
        return path

    try:
        core = output / "c"
        run("clone", "git", "-c", "core.longpaths=true", "-c", "core.autocrlf=false",
            "clone", "--no-checkout", "https://github.com/robdor80/CoreRPG", core)
        run("core-config-lf", "git", "-C", core, "config", "core.autocrlf", "false")
        run("core-config-longpaths", "git", "-C", core, "config", "core.longpaths", "true")
        run("fetch-candidate", "git", "-C", core, "fetch", "origin", candidate_ref)
        run("checkout-candidate", "git", "-C", core, "checkout", "--detach", candidate)
        py = [sys.executable, "-B"]
        official = output / "o"
        run("official", *py, TESTS / "run_history_campaign.py", "--compatibility-authorization", authorization,
            "--core-source", core, "--root", official, "--all", "--jobs", args.jobs)
        runs = list(official.glob("compatibility-*"))
        require(len(runs) == 1, "Expected exactly one official run")
        native = runs[0] / "build/native/Release"
        suite_path = runs[0] / "suite.json"
        suite = read_json(suite_path)
        require(suite["status"] == "PASS" and suite["executed_core_revision"] == candidate
                and suite["host_revision"] == args.host_sha
                and suite["compatibility_authorization"] == authorization, "Official suite identity mismatch")
        require(set(suite["campaigns"]) == set(EXPECTED), "Campaign set mismatch")
        for key, (blocks, facts) in EXPECTED.items():
            case = suite["campaigns"][key]
            require(case["status"] == "PASS" and case["audit"]["blocks"] == blocks
                    and case["audit"]["original_facts_verified"] == facts
                    and case["audit"]["all_original_block_hashes_equal"] is True
                    and case["resume"]["kind"] == "fresh_process"
                    and case["resume"]["future_equal"] is True
                    and case["future_day"] == case["days"] + 7, f"Campaign mismatch: {key}")
        report["official_suite"] = suite
        report["official_suite_sha256"] = digest(suite_path)
        report["totals"] = {"campaigns": 6, "blocks": sum(x[0] for x in EXPECTED.values()),
                            "facts": sum(x[1] for x in EXPECTED.values()), "fresh_processes": 6}
        run("reference", *py, TESTS / "history_reference_tests.py", "--bin", native)
        run("compatibility", *py, TESTS / "history_compatibility_tests.py",
            "--compatibility-authorization", authorization, "--bin", native, "--core-source", core,
            "--scratch", output / "neg")
        run("reference-cli", *py, TESTS / "history_reference.py", "--compatibility-authorization", authorization,
            "--core-source", core, "--profile", 5, "--days", 730, "--directory", output / "proof")
        run("reaudit-730", native / "f04_history_audit.exe", runs[0] / "5-730/campaign-5-730")
        # Repeat strict historical route with the original pin, never the candidate.
        pinned = (F04 / "core-history-revision.txt").read_text().strip()
        require(pinned == "89a0e4fe4c10fb86a03086f09f034fdd0b3d3d98", "Historical pin changed")
        historical = output / "p"
        run("fetch-historical", "git", "-C", core, "fetch", "origin", pinned)
        run("historical-worktree", "git", "-C", core, "worktree", "add", "--detach", historical, pinned)
        fixtures = output / "f"
        for key in EXPECTED:
            profile, days = key.split("-")
            run("strict-oracle-" + key, *py, TESTS / "history_reference.py",
                "--profile", profile, "--days", days, "--directory", fixtures)
        build = output / "b"
        run("strict-config", "cmake", "-S", F04, "-B", build, "-A", "x64",
            f"-DCORERPG_SOURCE_DIR={historical}", "-DF04_ENABLE_HISTORY=ON",
            f"-DF04_HISTORY_REFERENCE_FIXTURES={fixtures}")
        run("strict-build", "cmake", "--build", build, "--config", "Release", "--parallel", 5)
        run("strict-native", "ctest", "--test-dir", build, "-C", "Release", "-E",
            "history_campaign_", "--no-tests=error", "--output-on-failure", "-j", 3)
        bins = list(build.rglob("f04_history_campaign.exe"))
        require(len(bins) == 1, "Expected one strict native campaign binary")
        strict = output / "s"
        report["strict_campaigns"] = {}
        for key in EXPECTED:
            profile, days = key.split("-")
            target = strict / key
            run("strict-" + key, *py, TESTS / "run_history_campaign.py", "--bin", bins[0].parent,
                "--root", target, "--profile", profile, "--days", days, "--reference-fixtures", fixtures)
            accepted = list(target.glob("*/acceptance.json"))
            require(len(accepted) == 1, f"Missing strict acceptance {key}")
            acceptance = read_json(accepted[0])
            require(acceptance["core_revision"] == pinned
                    and acceptance["all_blocks_equal_complete_history"] is True,
                    f"Strict acceptance mismatch {key}")
            report["strict_campaigns"][key] = {
                "acceptance": acceptance,
                "proof_sha256": {name: digest(accepted[0].parent / name) for name in
                                 ("acceptance.json", "campaign.log", "resume.log", "audit.log")}
            }
        require(git("rev-parse", "HEAD") == args.host_sha
                and not git("status", "--porcelain", "--untracked-files=no")
                and digest(manifest) == MANIFEST, "HOST sources changed during run")
        report["status"] = "PASS_LOCAL_HISTORICAL_ONLY"
    except Exception as exc:
        report["failure"] = str(exc)
        raise
    finally:
        summary.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"MSI evidence: {summary}", flush=True)
        print(f"Status: {report['status']}", flush=True)


if __name__ == "__main__":
    main()
