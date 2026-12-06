from pathlib import Path
from runpy import run_path

notification = run_path(str(Path(__file__).resolve().parents[1] / 'scripts/kp4-notification.py'))['notification']


def lock(version='4.0.5+old', checksum='md5:old'):
    return {'tools': {'kp4': [{'version': version, 'platforms.linux-x64': {
        'checksum': checksum, 'url': 'https://example.invalid/installer.exe',
    }}]}}


before = lock()
commit_url = 'https://github.com/example/repo/commit/new-sha'
run_url = 'https://github.com/example/repo/actions/runs/123'
assert notification(before, lock(), commit_url, run_url) == ''
after = lock()
after['tools']['calibre'] = [{'version': '9.20.0'}]
assert notification(before, after, commit_url, run_url) == ''

for after in (lock('4.0.6+new'), lock('4.0.5+new'), lock(checksum='md5:new')):
    message = notification(before, after, commit_url, run_url)
    assert f"Version: 4.0.5+old → {after['tools']['kp4'][0]['version']}" in message
    assert f"Checksum: md5:old → {after['tools']['kp4'][0]['platforms.linux-x64']['checksum']}" in message
    for expected in ('https://example.invalid/installer.exe',
                     'https://kindlepreviewer.s3.amazonaws.com/UG_ReleaseNotes_EN.txt', commit_url, run_url):
        assert expected in message

print('Previewer notification checks passed')
