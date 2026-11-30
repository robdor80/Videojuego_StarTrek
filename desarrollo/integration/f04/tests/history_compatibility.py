"""HOST authorization and source provenance for isolated F04 certification."""
from dataclasses import dataclass
import hashlib
import io
import json
import os
from pathlib import Path
import re
import subprocess

from history_reference import MANIFEST, REPO, checked_input, read_file, require, sha256

F04 = 'desarrollo/integration/f04'
REGISTRY = f'{F04}/tests/compatibility/authorizations.json'
CORE_ORIGIN = 'https://github.com/robdor80/CoreRPG'
SCOPE = 'f04-historical-validation-only'
PIN_INPUTS = (
    'desarrollo/integration/f03/core-revision.txt',
    f'{F04}/core-history-revision.txt',
    f'{F04}/core-revision.txt',
    'desarrollo/integration/f05/core-revision.txt',
    'desarrollo/integration/f05/CMakeLists.txt',
    'desarrollo/integration/f11/CMakeLists.txt',
    'desarrollo/integration/host/CMakeLists.txt',
    'juego/UE5/StarTrekRPG/Build/Prepare-Host.ps1',
)
HOST_TOOLS = (
    REGISTRY, f'{F04}/tests/compatibility/CMakeLists.txt',
    *(f'{F04}/tests/{name}.py' for name in (
        'history_reference', 'history_contract_transition', 'history_compatibility',
        'run_history_campaign', 'run_history_compatibility')),
)


def git_env():
    env = {key: value for key, value in os.environ.items() if not key.upper().startswith('GIT_')}
    env.update(GIT_OPTIONAL_LOCKS='0', GIT_NO_REPLACE_OBJECTS='1')
    return env


def git(repo, *args, input=None):
    return subprocess.check_output(['git', '-C', str(repo), *args], env=git_env(), input=input)


def revision(value):
    return isinstance(value, str) and re.fullmatch('[0-9a-f]{40}', value) is not None


def digest(value):
    return isinstance(value, str) and re.fullmatch('[0-9a-f]{64}', value) is not None


def unique_fields(pairs):
    data = dict(pairs)
    require(len(data) == len(pairs), 'Duplicate field in compatibility registry')
    return data


def authorization_row(registry_bytes, identifier):
    try:
        registry = json.loads(registry_bytes, object_pairs_hook=unique_fields)
    except (UnicodeError, json.JSONDecodeError):
        require(False, 'Invalid compatibility registry JSON')
    require(isinstance(registry, dict) and type(registry.get('schema')) is int
            and registry['schema'] == 1, 'Unsupported compatibility registry schema')
    rows = registry.get('authorizations')
    require(isinstance(rows, list) and all(isinstance(row, dict) and isinstance(row.get('id'), str)
                                           for row in rows), 'Invalid compatibility authorization records')
    by_id = {row['id']: row for row in rows}
    require(len(by_id) == len(rows), 'Duplicate compatibility authorization ID')
    require(isinstance(identifier, str) and identifier in by_id, 'Unknown compatibility authorization')
    row = by_id[identifier]
    require(row.get('scope') == SCOPE and row.get('production_integration_authorized') is False,
            'Compatibility authorization is outside historical validation scope')
    require(all(revision(row.get(key)) for key in (
        'candidate_core_revision', 'host_contract_baseline', 'historically_authorized_core_revision',
        'reference_core_revision')) and digest(row.get('manifest_sha256')),
        'Invalid compatibility authorization fingerprints')
    cases = row.get('campaigns')
    require(isinstance(cases, list) and cases and all(isinstance(key, str) for key in cases)
            and len(cases) == len(set(cases)), 'Invalid or duplicate compatibility campaigns')
    provenance = row.get('provenance')
    require(isinstance(provenance, dict)
            and isinstance(provenance.get('host_technical_authorization'), str)
            and bool(provenance['host_technical_authorization'].strip())
            and isinstance(provenance.get('core_candidate_pull_request'), str)
            and re.fullmatch(re.escape(CORE_ORIGIN) + r'/pull/[1-9][0-9]*',
                             provenance['core_candidate_pull_request']) is not None
            and revision(provenance.get('oracle_evidence_commit'))
            and digest(provenance.get('historical_transition_sha256')),
            'Invalid compatibility authorization provenance')
    return row


@dataclass(frozen=True)
class Authorization:
    row: dict
    registry_sha256: str
    host_head: str

    @property
    def historical_core(self):
        return self.row['historically_authorized_core_revision']

    def metadata(self):
        return {
            'compatibility_authorization': self.row['id'],
            'compatibility_registry_sha256': self.registry_sha256,
            'host_contract_baseline': self.row['host_contract_baseline'],
            'host_revision': self.host_head,
            'executed_core_revision': self.row['candidate_core_revision'],
            'historically_authorized_core_revision': self.historical_core,
            'reference_core_revision': self.row['reference_core_revision'],
        }


def pinned_host_files(repo, host_head, baseline):
    result = subprocess.run(['git', '-C', str(repo), 'merge-base', '--is-ancestor', baseline, host_head],
                            env=git_env(), capture_output=True)
    require(result.returncode == 0, 'HOST contract baseline is absent or is not an ancestor')
    for name in PIN_INPUTS:
        original = git(repo, 'show', f'{baseline}:{name}')
        require(git(repo, 'show', f'{host_head}:{name}') == original
                and read_file(repo / name).replace(b'\r\n', b'\n') == original.replace(b'\r\n', b'\n'),
                f'Production pin or guard changed: {name}')


def authorize(repo, identifier, candidate, manifest_bytes, key):
    registry = read_file(repo / REGISTRY)
    host_head = git(repo, 'rev-parse', 'HEAD').decode().strip()
    try:
        committed = git(repo, 'show', f'{host_head}:{REGISTRY}')
    except subprocess.CalledProcessError:
        require(False, 'Compatibility registry is absent from the HOST commit')
    require(registry == committed, 'Compatibility registry differs from the HOST commit')
    row = authorization_row(registry, identifier)
    require(revision(candidate), 'Candidate Core requires a full lowercase SHA')
    require(candidate == row['candidate_core_revision'], 'Core candidate is not authorized')
    require(sha256(manifest_bytes) == row['manifest_sha256'], 'Authorized manifest SHA-256 mismatch')
    manifest = json.loads(manifest_bytes)
    require(manifest.get('manifest_version') == 2, 'Compatibility requires historical manifest v2')
    historical = row['historically_authorized_core_revision']
    producer = row['reference_core_revision']
    require(len({historical, producer, candidate}) == 3, 'Core provenance identities must be distinct')
    require(historical in manifest['compatible_core_revisions'], 'Wrong historically authorized Core revision')
    require(producer == manifest['reference_core_revision'], 'Wrong oracle producer Core revision')
    provenance = row['provenance']
    transition = manifest['source_contract_update_f11_a02_01']['evidence']
    require(provenance['oracle_evidence_commit'] == manifest['evidence_commit']
            and provenance['historical_transition_sha256'] == manifest['provenance_files'][transition],
            'Compatibility authorization provenance differs from historical manifest')
    require(set(row['campaigns']) <= manifest['campaigns'].keys()
            and (key is None or key in row['campaigns']),
            f'Profile/duration {key} is not authorized for compatibility')
    baseline = row['host_contract_baseline']
    pinned_host_files(repo, host_head, baseline)
    require(git(repo, 'show', f'{baseline}:{MANIFEST}') == manifest_bytes,
            'Authorized manifest differs from the HOST baseline')
    return Authorization(row, sha256(registry), host_head), manifest


def core_checkout(path, expected=None):
    require(revision(expected) or expected is None, 'Candidate Core requires a full lowercase SHA')
    require(path.is_dir(), 'Core checkout directory is missing')
    try:
        top = Path(os.fsdecode(git(path, 'rev-parse', '--show-toplevel').strip()))
        actual = git(path, 'rev-parse', '--verify', 'HEAD^{commit}').decode().strip()
        origin = git(path, 'remote', 'get-url', 'origin').decode().strip()
    except subprocess.CalledProcessError:
        require(False, 'Invalid Core git checkout or missing origin')
    require(top.resolve() == path.resolve(), 'Core source must be the root of its git checkout')
    require(origin in (CORE_ORIGIN, CORE_ORIGIN + '.git'), 'Core checkout has an unexpected origin')
    require(revision(actual), 'Invalid Core checkout commit')
    require(expected is None or actual == expected, 'Core checkout revision changed')
    require(not git(path, 'status', '--porcelain=v1', '--untracked-files=all')
            and all(line.startswith(b'H ') for line in git(path, 'ls-files', '-v', '-z').split(b'\0') if line),
            'Core checkout sources are dirty')
    return actual


def snapshot_core(repo, commit, output):
    # Ignored files in the source checkout are never passed to the compiler.
    blobs = {}
    for line in git(repo, 'ls-tree', '-rz', commit).split(b'\0'):
        if not line:
            continue
        meta, raw_name = line.split(b'\t', 1)
        mode, kind, oid = meta.split()
        require(kind == b'blob' and mode in (b'100644', b'100755'), 'Unsupported Core tree entry')
        blobs[raw_name.decode('utf-8')] = oid.decode('ascii')
    request = ''.join(oid + '\n' for oid in blobs.values()).encode('ascii')
    source = io.BytesIO(git(repo, 'cat-file', '--batch', input=request))
    files = {}
    for name, oid in blobs.items():
        destination = output / name
        require(destination.resolve().is_relative_to(output), 'Unexpected Core source path')
        header = source.readline().split()
        require(len(header) == 3 and header[:2] == [oid.encode('ascii'), b'blob'],
                f'Invalid Core Git blob header: {name}')
        data = source.read(int(header[2]))
        blob = hashlib.sha1(f'blob {len(data)}\0'.encode() + data).hexdigest()
        require(blob == oid and source.read(1) == b'\n', f'Damaged Core Git blob: {name}')
        destination.parent.mkdir(parents=True, exist_ok=True)
        with destination.open('xb') as file:
            file.write(data)
        files[name] = sha256(data)
    require(not source.read(1), 'Unexpected trailing bytes in Core source snapshot')
    return files


def snapshot_host(repo, authorization, manifest, output):
    files = {}
    for name, expected in manifest['contract_files'].items():
        data = git(repo, 'show', f"{authorization.row['host_contract_baseline']}:{name}")
        require(sha256(data.replace(b'\r\n', b'\n')) == expected, f'HOST baseline contract mismatch: {name}')
        files[name] = data
    for name in HOST_TOOLS:
        data = git(repo, 'show', f'{authorization.host_head}:{name}')
        require(read_file(repo / name).replace(b'\r\n', b'\n') == data.replace(b'\r\n', b'\n'),
                f'Compatibility tool differs from HOST commit: {name}')
        files[name] = data
    for name, data in files.items():
        path = output / name
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open('xb') as file:
            file.write(data)
    return {name: sha256(data) for name, data in files.items()}


def check_snapshot(root, files):
    actual = {path.relative_to(root).as_posix() for path in root.rglob('*') if path.is_file()}
    require(actual == files.keys(), f'Source snapshot inventory changed: {root.name}')
    for name, expected in files.items():
        checked_input(root, name, expected)
