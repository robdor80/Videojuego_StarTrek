"""Exercise the candidate authorization and its boundaries with explicit failure reasons."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import history_compatibility as compatibility
import history_reference as reference
import run_history_compatibility as runner

CROSS_AUTHORIZATIONS = (
    'HOST-COMPAT-UD-03.02-I2-001',
    'HOST-COMPAT-UD-03.02-I3-001',
    'HOST-COMPAT-UD-03.02-I3-002',
    'HOST-COMPAT-UD-03.03-I4-001',
    'HOST-COMPAT-UD-03.03-I4-002',
)
ROOT = reference.REPO
ARGS = None


class CompatibilityTests(unittest.TestCase):
    def setUp(self):
        scratch = ARGS.scratch
        scratch.mkdir(parents=True, exist_ok=True)
        directory = tempfile.TemporaryDirectory(dir=scratch)
        self.addCleanup(directory.cleanup)
        self.directory = Path(directory.name)
        self.registry = (ROOT / compatibility.REGISTRY).read_bytes()
        self.manifest = (ROOT / reference.MANIFEST).read_bytes()
        self.original = ROOT / json.loads(self.manifest)['campaigns']['5-730']['oracle']

    def authorize(self, *, identifier=None, candidate=None, data=None, case='5-730'):
        return compatibility.authorize(
            ROOT, ARGS.compatibility_authorization if identifier is None else identifier,
            ARGS.candidate if candidate is None else candidate,
            self.manifest if data is None else data, case)

    def verify(self, path):
        return reference.verify(path, 5, 730, ARGS.candidate, authorization_id=ARGS.compatibility_authorization)

    def authorize_with_record_change(self, reason, change):
        registry = json.loads(self.registry)
        row = next(row for row in registry['authorizations'] if row['id'] == ARGS.compatibility_authorization)
        change(row)
        changed = json.dumps(registry).encode()
        read_file = compatibility.read_file
        git = compatibility.git

        def fixture_read(path):
            return changed if path == ROOT / compatibility.REGISTRY else read_file(path)

        def fixture_git(repo, *args):
            if args[0] == 'show' and args[1].endswith(':' + compatibility.REGISTRY):
                return changed
            return git(repo, *args)

        with patch.object(compatibility, 'read_file', side_effect=fixture_read), \
                patch.object(compatibility, 'git', side_effect=fixture_git):
            with self.assertRaisesRegex(reference.ReferenceError, reason):
                self.authorize()

    def test_positive_three_distinct_identities(self):
        metadata = self.verify(self.original)[1]
        self.assertEqual(metadata['executed_core_revision'], ARGS.candidate)
        self.assertEqual(metadata['historically_authorized_core_revision'],
                         '89a0e4fe4c10fb86a03086f09f034fdd0b3d3d98')
        self.assertEqual(metadata['reference_core_revision'], '63d2401edaf85960b4baaf6b537ae571ba52a439')
        self.assertEqual(metadata['compatibility_authorization'], ARGS.compatibility_authorization)

    def test_unknown_candidate(self):
        with self.assertRaisesRegex(reference.ReferenceError, 'candidate is not authorized'):
            self.authorize(candidate='a' * 40)

    def test_cross_authorization_rejects_other_registered_candidate(self):
        candidates = {identifier: compatibility.authorization_row(self.registry, identifier)['candidate_core_revision']
                      for identifier in CROSS_AUTHORIZATIONS}
        self.assertEqual(len(set(candidates.values())), len(CROSS_AUTHORIZATIONS))
        for identifier in CROSS_AUTHORIZATIONS:
            for other in CROSS_AUTHORIZATIONS:
                if identifier == other:
                    continue
                with self.subTest(authorization=identifier, candidate=candidates[other]):
                    with self.assertRaisesRegex(reference.ReferenceError, 'candidate is not authorized'):
                        self.authorize(identifier=identifier, candidate=candidates[other])

    def test_abbreviated_or_invalid_candidate(self):
        for candidate in (ARGS.candidate[:12], ARGS.candidate.upper(), 'x' * 40):
            with self.subTest(candidate=candidate), self.assertRaisesRegex(reference.ReferenceError, 'full lowercase SHA'):
                self.authorize(candidate=candidate)

    def test_manifest_modified_or_wrong_digest(self):
        with self.assertRaisesRegex(reference.ReferenceError, 'manifest SHA-256 mismatch'):
            self.authorize(data=self.manifest + b'\n')
        self.authorize_with_record_change('manifest SHA-256 mismatch',
                                          lambda row: row.update(manifest_sha256='a' * 64))

    def test_unknown_authorization(self):
        with self.assertRaisesRegex(reference.ReferenceError, 'Unknown compatibility authorization'):
            self.authorize(identifier='absent')

    def test_invalid_registry_and_duplicate_authorization(self):
        base = json.loads(self.registry)
        for registry, reason in (
                (b'{bad', 'Invalid compatibility registry JSON'),
                (b'{"schema":1,"schema":2}', 'Duplicate field'),
                (json.dumps({**base, 'authorizations': base['authorizations'] * 2}).encode(), 'Duplicate .* ID')):
            with self.subTest(reason=reason), self.assertRaisesRegex(reference.ReferenceError, reason):
                compatibility.authorization_row(registry, ARGS.compatibility_authorization)

    def test_out_of_scope(self):
        for update in ({'scope': 'production'}, {'production_integration_authorized': True}):
            with self.subTest(update=update):
                self.authorize_with_record_change('outside historical validation scope',
                                                  lambda row: row.update(update))

    def test_uncommitted_registry_is_rejected(self):
        real = compatibility.read_file
        with patch.object(compatibility, 'read_file', side_effect=lambda path:
                          self.registry + b'\n' if path == ROOT / compatibility.REGISTRY else real(path)):
            with self.assertRaisesRegex(reference.ReferenceError, 'registry differs from the HOST commit'):
                self.authorize()

    def test_wrong_historical_and_producer_revisions(self):
        self.authorize_with_record_change('Wrong historically authorized Core revision',
                                          lambda row: row.update(historically_authorized_core_revision='a' * 40))
        self.authorize_with_record_change('Wrong oracle producer Core revision',
                                          lambda row: row.update(reference_core_revision='a' * 40))

    def test_outside_registered_profile_or_duration(self):
        for case in ('0-365', '5-729', '4-730'):
            with self.subTest(case=case), self.assertRaisesRegex(reference.ReferenceError, 'not authorized for compatibility'):
                self.authorize(case=case)

    def test_compatibility_rejects_v1(self):
        with self.assertRaisesRegex(reference.ReferenceError, 'requires historical manifest v2'):
            reference.verify(self.original, 5, 730, ARGS.candidate, manifest_name=reference.PREVIOUS_MANIFEST,
                             authorization_id=ARGS.compatibility_authorization)

    def test_oracle_absent_truncated_or_altered(self):
        copy = self.directory / self.original.name
        with self.assertRaisesRegex(reference.ReferenceError, 'Missing/unreadable reference input'):
            self.verify(copy)
        original = self.original.read_bytes()
        for data in (original[:-20], b'0' + original[1:]):
            copy.write_bytes(data)
            with self.assertRaisesRegex(reference.ReferenceError, 'Oracle SHA-256 mismatch'):
                self.verify(copy)

    def test_modified_core_checkout(self):
        core = self.directory / 'core'
        subprocess.run(['git', 'clone', '--quiet', '--shared', '--no-checkout', str(ARGS.core_source), str(core)],
                       check=True, env=compatibility.git_env())
        subprocess.run(['git', '-C', str(core), 'checkout', '--quiet', '--detach', ARGS.candidate],
                       check=True, env=compatibility.git_env())
        subprocess.run(['git', '-C', str(core), 'remote', 'set-url', 'origin', compatibility.CORE_ORIGIN],
                       check=True, env=compatibility.git_env())
        self.assertEqual(compatibility.core_checkout(core), ARGS.candidate)
        source = core / 'CMakeLists.txt'
        with source.open('ab') as stream:
            stream.write(b'\n# source mutation\n')
        with self.assertRaisesRegex(reference.ReferenceError, 'sources are dirty'):
            compatibility.core_checkout(core, ARGS.candidate)

    def test_modified_host_source_and_production_pin(self):
        real = reference.read_file
        bridge = ROOT / compatibility.F04 / 'src/f04_bridge.cpp'
        with patch.object(reference, 'read_file', side_effect=lambda path:
                          real(path) + b'\n// mutation' if path == bridge else real(path)):
            with self.assertRaisesRegex(reference.ReferenceError, 'Incompatible source/contract'):
                self.verify(self.original)

        pin = ROOT / compatibility.F04 / 'core-history-revision.txt'
        with patch.object(compatibility, 'read_file', side_effect=lambda path:
                          ARGS.candidate.encode() if path == pin else real(path)):
            with self.assertRaisesRegex(reference.ReferenceError, 'Production pin or guard changed'):
                self.authorize()

    def test_native_identity_mismatch(self):
        with patch.object(runner.subprocess, 'check_output', return_value='a' * 40 + '\n'):
            with self.assertRaisesRegex(reference.ReferenceError, 'binary reports a different Core revision'):
                runner.check_binary_identity(self.directory, ARGS.candidate, os.environ)
        self.assertEqual(runner.check_binary_identity(ARGS.bin, ARGS.candidate, os.environ), ARGS.candidate)

    def test_replaced_artifact_fails_post_check(self):
        for name in runner.ARTIFACT_NAMES:
            (self.directory / name).write_bytes(name.encode('ascii'))
        fingerprints = runner.artifact_fingerprints(self.directory)
        runner.check_artifacts(self.directory, fingerprints)
        (self.directory / 'TrekF04HistoricalCompatibility.dll').write_bytes(b'substitution')
        with self.assertRaisesRegex(reference.ReferenceError, 'Native artifact SHA-256 changed'):
            runner.check_artifacts(self.directory, fingerprints)

    def test_running_consumer_locks_authorization_manifest_oracle_and_binary(self):
        paths = [self.directory / name for name in ('authorizations.json', 'manifest.json',
                                                    self.original.name, 'bridge.dll')]
        for path in paths:
            path.write_bytes(b'original')
        with runner.locked_files(paths):
            for path in paths:
                with self.subTest(path=path.name):
                    child = subprocess.run([sys.executable, '-B', '-c',
                                            'import pathlib, sys; pathlib.Path(sys.argv[1]).write_bytes(b"swap")',
                                            str(path)], text=True, capture_output=True)
                    self.assertNotEqual(child.returncode, 0)
                    self.assertIn('PermissionError', child.stderr)
                    self.assertEqual(path.read_bytes(), b'original')
                    replacement = self.directory / 'replacement'
                    replacement.write_bytes(b'swap')
                    with self.assertRaises(PermissionError) as failure:
                        replacement.replace(path)
                    self.assertIn(failure.exception.winerror, (5, 32))

    def test_default_runner_rejects_candidate(self):
        run = subprocess.run([sys.executable, '-B', str(ROOT / compatibility.F04 / 'tests/run_history_campaign.py'),
                              '--bin', str(ARGS.bin), '--root', str(self.directory), '--profile', '5',
                              '--days', '730'], capture_output=True, text=True, timeout=30)
        self.assertNotEqual(run.returncode, 0)
        self.assertIn('Executed Core does not match proposed pin', run.stderr)
        self.assertFalse(list(self.directory.rglob('acceptance.json')))

    def test_runner_rejects_injected_artifacts_or_fixtures(self):
        script = ROOT / compatibility.F04 / 'tests/run_history_campaign.py'
        for option in ('--bin', '--reference-fixtures', '--oracle-timeout'):
            with self.subTest(option=option):
                run = subprocess.run([sys.executable, '-B', str(script), '--compatibility-authorization', ARGS.compatibility_authorization,
                                      '--core-source', str(ARGS.core_source), '--root', str(self.directory), '--all',
                                      option, '1'], capture_output=True, text=True, timeout=30)
                self.assertEqual(run.returncode, 2)
                self.assertIn('isolated build with the original historical oracles', run.stderr)
                self.assertFalse(list(self.directory.iterdir()))

    def test_candidate_cannot_configure_product_integrations(self):
        sources = ROOT / 'desarrollo/integration'
        for phase, options in (('f04', ()), ('f04-history', ('-DF04_ENABLE_HISTORY=ON',)),
                               ('f05', ()), ('f11', ()), ('host', ())):
            with self.subTest(phase=phase):
                run = subprocess.run(['cmake', '-S', str(sources / phase.split('-')[0]),
                                      '-B', str(self.directory / phase), '-A', 'x64',
                                      f'-DCORERPG_SOURCE_DIR={ARGS.core_source}', *options],
                                     capture_output=True, text=True, timeout=120)
                self.assertNotEqual(run.returncode, 0)
                reason = 'H02 requires a clean Core checkout at' if phase == 'host' else 'Core revision mismatch'
                self.assertIn(reason, run.stderr)
                self.assertIn(ARGS.candidate, run.stderr)

    def test_unchanged_native_comparator_rejects_divergence(self):
        save = self.directory / 'divergence'
        rows = self.original.read_text(encoding='ascii').splitlines()[:2]
        day, identity, _ = rows[0].split()
        Path(str(save) + '.oracle').write_text(f'{day} {identity} {"0" * 64}\n{rows[1]}\n', encoding='ascii')
        result = subprocess.run([str(ARGS.bin / 'f04_history_campaign.exe'), 'run', '5', '7', str(save)],
                                capture_output=True, text=True, timeout=120)
        self.assertEqual(result.returncode, 1)
        self.assertIn('future assignments, events, original facts, RNG and time equal complete-history oracle',
                      result.stderr)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--compatibility-authorization', required=True)
    parser.add_argument('--bin', type=Path, required=True)
    parser.add_argument('--core-source', type=Path, required=True)
    parser.add_argument('--scratch', type=Path, required=True)
    ARGS, remaining = parser.parse_known_args()
    ARGS.bin = ARGS.bin.resolve()
    ARGS.core_source = ARGS.core_source.resolve()
    try:
        registry = compatibility.read_file(ROOT / compatibility.REGISTRY)
        ARGS.candidate = compatibility.authorization_row(registry, ARGS.compatibility_authorization)[
            'candidate_core_revision']
    except reference.ReferenceError as exc:
        parser.error(str(exc))
    unittest.main(argv=[__file__, *remaining], verbosity=2)
