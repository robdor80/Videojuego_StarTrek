"""Build and run the frozen F04 campaigns for a HOST-authorized Core checkout."""
from concurrent.futures import ThreadPoolExecutor
from contextlib import ExitStack, contextmanager
import ctypes
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import platform
import re
import subprocess
import time

from history_compatibility import (
    F04, REGISTRY, authorize, check_snapshot, core_checkout, snapshot_core, snapshot_host,
)
from history_reference import MANIFEST, REPO, copy_verified, read_file, require, sha256, verify

ARTIFACT_NAMES = (
    'f04_history_campaign.exe', 'f04_history_audit.exe',
    'TrekF04HistoricalCompatibility.dll', 'TrekF04HistoricalCompatibility.lib', 'CoreRPG.lib',
)


def write_json(path, data):
    with path.open('x', encoding='utf-8', newline='\n') as output:
        json.dump(data, output, indent=2)
        output.write('\n')


def artifact_fingerprints(native):
    return {name: sha256(read_file(native / name)) for name in ARTIFACT_NAMES}


def check_artifacts(native, expected):
    require(artifact_fingerprints(native) == expected, 'Native artifact SHA-256 changed')
    loadable = {path.name for path in native.iterdir() if path.suffix.lower() in ('.exe', '.dll')}
    require(loadable == {name for name in expected if name.endswith(('.exe', '.dll'))},
            'Unexpected native executable or DLL in certification directory')


@contextmanager
def lock_file(path):
    """On the MSI deny writes and replacement while a native tool may consume the file."""
    from ctypes import wintypes

    kernel = ctypes.WinDLL('kernel32', use_last_error=True)
    open_file = kernel.CreateFileW
    open_file.argtypes = (wintypes.LPCWSTR, wintypes.DWORD, wintypes.DWORD, wintypes.LPVOID,
                          wintypes.DWORD, wintypes.DWORD, wintypes.HANDLE)
    open_file.restype = wintypes.HANDLE
    close_file = kernel.CloseHandle
    close_file.argtypes = (wintypes.HANDLE,)
    close_file.restype = wintypes.BOOL
    handle = open_file(str(path), 0x80000000, 1, None, 3, 0x80, None)
    require(handle != ctypes.c_void_p(-1).value,
            f'Cannot lock certification input: {path.name} (Windows {ctypes.get_last_error()})')
    try:
        yield
    finally:
        close_file(handle)


@contextmanager
def locked_files(paths):
    with ExitStack() as stack:
        for path in paths:
            stack.enter_context(lock_file(path))
        yield


def tool_environment(output):
    flags = {'CC', 'CXX', 'CXXFLAGS', 'CPPFLAGS', 'LDFLAGS', 'CL', '_CL_', 'LINK', '_LINK_',
             'INCLUDE', 'LIB', 'LIBPATH', 'VCTARGETSPATH', 'MSBUILDSDKSPATH', 'PYTHONPATH'}
    env = {key: val for key, val in os.environ.items()
           if key.upper() not in flags and not key.upper().startswith('CMAKE_')}
    scratch = output / 'tmp'
    scratch.mkdir()
    env.update(TEMP=str(scratch), TMP=str(scratch), TMPDIR=str(scratch), PYTHONDONTWRITEBYTECODE='1')
    return env


def run_logged(command, cwd, env, log, record, timeout):
    start = time.perf_counter()
    record['command'] = command
    with log.open('wb') as output, subprocess.Popen(
            command, cwd=cwd, env=env, stdout=output, stderr=subprocess.STDOUT) as process:
        record['pid'] = process.pid
        try:
            record['exit'] = process.wait(timeout=timeout)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait()
            record['timeout'] = timeout
            raise
    record['seconds'] = time.perf_counter() - start
    record['log_sha256'] = sha256(read_file(log))
    if record['exit'] != 0:
        lines = log.read_text(encoding='utf-8', errors='replace').splitlines()
        require(False, f'{log.stem} exited with {record["exit"]}: {lines[-1] if lines else "no output"}')


def check_binary_identity(native, candidate, env):
    actual = subprocess.check_output([str(native / 'f04_history_campaign.exe'), 'sha'],
                                     cwd=native, env=env, text=True, timeout=30).strip()
    require(actual == candidate, 'Native binary reports a different Core revision')
    return actual


def native_rows(path):
    return [json.loads(line) for line in path.read_text(encoding='utf-8').splitlines() if line.startswith('{')]


def phase_row(rows, kind):
    selected = [row for row in rows if row.get('kind') == kind]
    require(len(selected) == 1, f'Expected one native {kind} record')
    return selected[0]


def validate_results(output, save, profile, days, original, historical):
    expected = [line.split() for line in original.decode('ascii').splitlines()]
    campaign = native_rows(output / 'campaign.log')
    blocks = [row for row in campaign if row.get('kind') == 'block']
    require(len(blocks) == len(expected) - 1, 'Native campaign has incomplete block coverage')
    for block, (day, issued, _) in zip(blocks, expected[:-1]):
        require(block['profile'] == profile and block['completed'] == int(day)
                and block['issued'] == int(issued) and block['oracle_equal'] is True
                and block['resident'] < 65536 and block['issued'] == block['resident'] + block['archived'],
                'Native block diverges from historical oracle, residence limit or identity accounting')
    acceptance = phase_row(campaign, 'acceptance')
    require([acceptance['profile'], acceptance['days'], acceptance['completed']] == [profile, days, days]
            and acceptance['real_watches'] is True and acceptance['all_blocks_equal_complete_history'] is True
            and acceptance['maximum_resident'] < 65536, 'Native campaign acceptance conditions failed')
    replay = phase_row(native_rows(output / 'resume.log'), 'fresh_process')
    require(replay == {'kind': 'fresh_process', 'profile': profile, 'completed': days, 'future_equal': True},
            'Independent process did not reproduce the deterministic future')
    audit = phase_row(native_rows(output / 'audit.log'), 'persisted_payload_audit')
    require(audit == historical['persisted_payload_audit'] and audit['blocks'] == len(blocks)
            and audit['all_original_block_hashes_equal'] is True,
            'Independent payload audit diverges from historical evidence')
    future = [str(profile), str(days), str(len(blocks)), expected[-2][1], expected[-1][2]]
    require(Path(str(save) + '.resume').read_text(encoding='ascii').split() == future,
            'Persisted continuation diverges from frozen future')
    return {
        'campaign': acceptance, 'resume': replay, 'audit': audit, 'blocks': len(blocks),
        'last_published_identity': int(expected[-2][1]), 'future_day': int(expected[-1][0]),
        'future_last_identity': int(expected[-1][1]), 'future_sha256': expected[-1][2],
    }


def run_campaign(output, entry, historical, native, env, check_inputs, check_native, authorization):
    profile, days = entry['profile'], entry['days']
    candidate = authorization.row['candidate_core_revision']
    identifier = authorization.row['id']
    save = output / f'campaign-{profile}-{days}'
    original = REPO / entry['oracle']
    consumed = Path(str(save) + '.oracle')
    output.mkdir()
    record = {'status': 'FAIL', 'profile': profile, 'days': days, 'phases': {}, **authorization.metadata()}

    def verified_oracle(path):
        data, metadata = verify(path, profile, days, candidate, authorization_id=identifier)
        require(metadata['compatibility_registry_sha256'] == authorization.registry_sha256
                and metadata['host_revision'] == authorization.host_head,
                'HOST authorization or commit changed during campaign')
        return data

    def run_phase(name, command):
        check_inputs()
        check_native()
        verified_oracle(original)
        verified_oracle(consumed)
        observed = record['phases'][name] = {'executed_core_revision': candidate}
        try:
            run_logged(command, native, env, output / f'{name}.log', observed, 3300)
        finally:
            check_native()
            check_inputs()
            verified_oracle(original)
            verified_oracle(consumed)

    try:
        with locked_files([original]):
            record.update(copy_verified(original, consumed, profile, days, candidate,
                                        authorization_id=identifier))
            with locked_files([consumed]):
                print(f'F04 compatibility {profile}-{days}: campaign, resume, audit', flush=True)
                campaign = str(native / 'f04_history_campaign.exe')
                run_phase('campaign', [campaign, 'run', str(profile), str(days), str(save)])
                with locked_files([Path(str(save) + '.resume')]):
                    run_phase('resume', [campaign, 'resume', str(save)])
                    run_phase('audit', [str(native / 'f04_history_audit.exe'), str(save)])
                    record.update(validate_results(output, save, profile, days,
                                                   verified_oracle(original), historical))
        record['status'] = 'PASS'
    except Exception as error:
        record['failure'] = str(error)
    finally:
        write_json(output / 'result.json', record)
    print(f'F04 compatibility {profile}-{days}: {record["status"]} {record.get("failure", "")}', flush=True)
    return record


def run_compatibility(args):
    require(os.name == 'nt', 'Official historical compatibility requires native Windows')
    require(1 <= args.jobs <= 3, 'Use one to three concurrent historical campaigns')
    require(args.all != (args.profile is not None and args.days is not None),
            'Select --all or supply both --profile and --days')
    require(not args.all or (args.profile is None and args.days is None),
            '--all cannot be combined with a profile or duration')
    original_core = args.core_source.resolve()
    candidate = core_checkout(original_core)
    key = None if args.all else f'{args.profile}-{args.days}'
    manifest_bytes = read_file(REPO / MANIFEST)
    authorization, manifest = authorize(REPO, args.compatibility_authorization, candidate, manifest_bytes, key)
    entries = manifest['campaigns']
    all_keys = authorization.row['campaigns']
    keys = sorted(all_keys if args.all else [key], key=lambda case: (-entries[case]['days'], -entries[case]['profile']))
    output = Path(args.root).resolve() / ('compatibility-' + datetime.now(timezone.utc).strftime('%Y%m%d-%H%M%S-%f'))
    require(not output.is_relative_to(original_core) and
            (not output.is_relative_to(REPO) or output.is_relative_to(REPO / 'laboratorios')),
            'Certification output must remain outside source trees or in the HOST laboratory')
    output.mkdir(parents=True, exist_ok=False)
    print(f'Compatibility evidence directory: {output}', flush=True)
    env = tool_environment(output)
    report = {
        'schema': 1, 'status': 'FAIL', **authorization.metadata(), 'authorization': authorization.row,
        'platform': platform.platform(), 'machine': platform.machine(), 'python': platform.python_version(),
        'utc': datetime.now(timezone.utc).isoformat(), 'build': {}, 'campaigns': {},
    }

    def check_inputs():
        core_checkout(original_core, candidate)
        require(read_file(REPO / REGISTRY) == registry_bytes, 'Compatibility authorization changed during execution')
        require(read_file(REPO / MANIFEST) == manifest_bytes, 'Historical manifest changed during execution')

    try:
        registry_bytes = read_file(REPO / REGISTRY)
        require(sha256(registry_bytes) == authorization.registry_sha256, 'Compatibility registry changed')
        manifest_transition = manifest['source_contract_update_f11_a02_01']['evidence']
        for case in all_keys:
            entry = entries[case]
            verify(REPO / entry['oracle'], entry['profile'], entry['days'], candidate,
                   authorization_id=args.compatibility_authorization)
        transition_bytes = read_file(REPO / manifest_transition)
        require(sha256(transition_bytes) ==
                authorization.row['provenance']['historical_transition_sha256'], 'Historical transition changed')
        transition = json.loads(transition_bytes)
        historical = {f"{row['profile']}-{row['days']}": row for row in transition['campaigns']}
        host = output / 'host-source'
        core = output / 'core-source'
        host_files = snapshot_host(REPO, authorization, manifest, host)
        core_files = snapshot_core(original_core, candidate, core)
        write_json(output / 'source-sha256.json', {'HOST': host_files, 'CoreRPG': core_files})
        report['source_inventory_sha256'] = sha256(read_file(output / 'source-sha256.json'))
        build = output / 'build'
        configure = ['cmake', '-S', str(host / F04 / 'tests/compatibility'), '-B', str(build), '-A', 'x64',
                     f'-DCANDIDATE_CORE_SOURCE={core}', f'-DHISTORICAL_F04_SOURCE={host / F04}',
                     f'-DCANDIDATE_CORE_SHA={candidate}']
        compile_command = ['cmake', '--build', str(build), '--config', 'Release', '--parallel', '6',
                           '--target', 'f04_history_campaign', 'f04_history_audit']
        report['cmake_version'] = subprocess.check_output(['cmake', '--version'], env=env, text=True).splitlines()[0]
        with locked_files([*(host / name for name in host_files), *(core / name for name in core_files)]):
            check_snapshot(host, host_files)
            check_snapshot(core, core_files)
            for name, command in (('configure', configure), ('build', compile_command)):
                run_logged(command, output, env, output / f'{name}.log', report['build'].setdefault(name, {}), 1800)
        compiler, = (build / 'CMakeFiles').glob('*/CMakeCXXCompiler.cmake')
        report['compiler'] = dict(re.findall(r'set\(CMAKE_CXX_(COMPILER(?:_ID|_VERSION)?) "([^"]+)"\)',
                                            compiler.read_text(encoding='utf-8')))
        native = build / 'native' / 'Release'
        fingerprints = artifact_fingerprints(native)
        report['native_artifacts_sha256'] = fingerprints

        def check_native():
            check_artifacts(native, fingerprints)
            check_binary_identity(native, candidate, env)

        with locked_files([*(native / name for name in fingerprints), REPO / REGISTRY, REPO / MANIFEST]):
            check_native()
            with ThreadPoolExecutor(max_workers=args.jobs) as pool:
                futures = {case: pool.submit(run_campaign, output / case, entries[case], historical[case],
                                             native, env, check_inputs, check_native, authorization)
                           for case in keys}
                report['campaigns'] = {case: future.result() for case, future in futures.items()}
            check_inputs()
            check_native()
            check_snapshot(host, host_files)
            check_snapshot(core, core_files)
            for case in all_keys:
                entry = entries[case]
                _, proof = verify(REPO / entry['oracle'], entry['profile'], entry['days'], candidate,
                                  authorization_id=args.compatibility_authorization)
                require(proof['compatibility_registry_sha256'] == authorization.registry_sha256
                        and proof['host_revision'] == authorization.host_head,
                        'HOST authorization or commit changed during campaign')
        require(all(run['status'] == 'PASS' for run in report['campaigns'].values()),
                'One or more official compatibility campaigns failed')
        report['status'] = 'PASS'
    except Exception as error:
        report['failure'] = str(error)
        raise
    finally:
        write_json(output / 'suite.json', report)
