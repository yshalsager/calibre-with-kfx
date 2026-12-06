import os
import subprocess
import sys
import tomllib
from pathlib import Path


def notification(before, after, commit_url, run_url):
    old, new = (lock['tools']['kp4'][0] for lock in (before, after))
    old_artifact, artifact = (entry['platforms.linux-x64'] for entry in (old, new))
    if (old['version'], old_artifact['checksum']) == (new['version'], artifact['checksum']):
        return ''
    return f'''Kindle Previewer changed
Version: {old['version']} → {new['version']}
Checksum: {old_artifact['checksum']} → {artifact['checksum']}
Installer: {artifact['url']}
Release notes: https://kindlepreviewer.s3.amazonaws.com/UG_ReleaseNotes_EN.txt
Commit: {commit_url}
Workflow: {run_url}'''


if __name__ == '__main__':
    before, after = (tomllib.loads(Path(path).read_text()) for path in sys.argv[1:])
    repository_url = f"{os.environ['GITHUB_SERVER_URL']}/{os.environ['GITHUB_REPOSITORY']}"
    commit = subprocess.check_output(['git', 'rev-parse', 'HEAD'], text=True).strip()
    print(notification(before, after, f'{repository_url}/commit/{commit}',
                       f"{repository_url}/actions/runs/{os.environ['GITHUB_RUN_ID']}"))
