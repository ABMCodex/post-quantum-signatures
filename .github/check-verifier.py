"""Exercise the same pinned proof checker as a signed research contribution."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from urllib.request import urlopen

problem = Path(sys.argv[1]).resolve()
config = json.loads((problem / '.open-math/open.json').read_text())
policy = problem / config['policy']['path']
repo_head = subprocess.check_output(['git', '-C', problem, 'rev-parse', 'HEAD'], text=True).strip()
tools_head = subprocess.check_output(['git', 'rev-parse', 'HEAD'], text=True).strip()
assert tools_head == config['protocol']['commit']
assert hashlib.sha256(policy.read_bytes()).hexdigest() == config['policy']['sha256']

def verify(artifact, *options):
    result = subprocess.run([
        sys.executable, 'scripts/verify_open.py', str(artifact), '--policy', str(policy),
        '--policy-hash', config['policy']['sha256'], '--head', repo_head, '--base', repo_head,
        '--protocol-commit', tools_head, '--repository', config['repository'], *options,
    ], capture_output=True, text=True)
    return result.returncode, json.loads(result.stdout)


def check(directory, proof, valid):
    artifact = directory / 'chain-cost.json'
    artifact.write_text(json.dumps({
        'version': 2, 'imports': [], 'dependencies': [], 'theorem': 'PQC.chainCost',
        'source': 'namespace PQC\ntheorem chainCost (top pos : Nat) (h : pos ≤ top) : '
                  '(top - pos) + pos = top := ' + proof + '\nend PQC\n',
    }, indent=2, ensure_ascii=False) + '\n')
    status, report = verify(artifact)
    if valid:
        assert status == 0 and report['production_verified'] is True, report
        print('Verified chain-cost identity with', ', '.join(report['full_kernel']['checker_set']), flush=True)
    else:
        assert status == 1 and report['production_verified'] is False, report
        assert any(word in report['error'].lower() for word in ('sorry', 'axiom', 'warning')), report
        print('Rejected incomplete proof.', flush=True)

def fetch_bundle(directory, commit, name, expected):
    url = f'https://raw.githubusercontent.com/{config["repository"]}/{commit}/research/artifacts/{name}.json'
    with urlopen(url, timeout=30) as response:
        data = response.read(32769)
    assert len(data) <= 32768 and hashlib.sha256(data).hexdigest() == expected, name
    path = directory / (name + '.json')
    path.write_bytes(data)
    return path


def check_reuse(directory, number, candidate, upstream_id, upstream):
    artifact = fetch_bundle(directory, *candidate)
    dependency = fetch_bundle(directory, *upstream)
    manifest = directory / 'dependencies.json'
    manifest.write_text(json.dumps({'version': 1, 'artifacts': [{
        'id': upstream_id, 'bundle_hash': upstream[2], 'artifact_hash': upstream[2], 'path': str(dependency),
    }]}, indent=2) + '\n')
    status, report = verify(artifact, '--dependencies', str(manifest))
    assert status == 0 and report['production_verified'] is True, report.get('error')
    assert report['bundle_hash'] == candidate[2] and report['proof_body_uses'] == [upstream_id]
    print(f'PQC #{number} passed with verified reuse of {upstream_id}', flush=True)


with tempfile.TemporaryDirectory() as temporary:
    check(Path(temporary), 'Nat.sub_add_cancel h', True)
    check(Path(temporary), 'by sorry', False)
    check_reuse(Path(temporary), 18,
                ('31a676c15745ca53e5ba3db9eec7b0ea9d546166', 'two-five-six-digits-below-442',
                 'deb0ed2cec05eabb9b5ee3e54985aaeed2c47226b8ed8d039c964c2108352a33'),
                'pr-14-0fe451f099e7-41005857ee53',
                ('0fe451f099e73d181d6541f85d280a2175496728', 'chain-product-lym-average-cost',
                 '8ca7d7ad0b1e5a81031c05e7a7d10aa8f85adf3cab878ef136cf3e227a74f4bc'))
    check_reuse(Path(temporary), 24,
                ('fa986a99783749e56240caf26faa896cb2058cd8', 'parallel-verification-deadlines',
                 '581d53b25b0168044a46034ac66c6fde75d432a2cdd523f0c122174685fcd488'),
                'pr-7-44ae19c2bf86-e7c37fb31c45',
                ('44ae19c2bf8694af5f9aa80ea819baf176ed14ef', 'verification-budget-antichains',
                 'f2cbb7f759e52938fca1aded4216015acf3e66789b9489ef267db0dcba0db27f'))
