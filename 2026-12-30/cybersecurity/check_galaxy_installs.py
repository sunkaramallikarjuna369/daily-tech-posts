"""List Ansible collections that were installed on or after 7 December 2026.

Read-only. It reads file dates and MANIFEST.json, changes nothing and makes no
network calls. A listed collection is NOT known to be bad: it is one to compare
with the publisher's git tag. An empty list is not an all-clear either, because
CI runners and containers that no longer exist cannot be checked here.

Usage: python check_galaxy_installs.py [folder ...]
"""
import datetime
import json
import os
import pathlib
import sys

SINCE = datetime.datetime(2026, 12, 7, tzinfo=datetime.timezone.utc)
# Namespaces of the 14 test uploads reported by StepSecurity on 28 December 2026.
REPORTED = ("exfilpoc", "exfilprobe")


def default_folders():
    env = os.environ.get("ANSIBLE_COLLECTIONS_PATH", "")
    return [p for p in env.split(os.pathsep) if p] or ["~/.ansible/collections", "/usr/share/ansible/collections"]


def installed(folder):
    root = pathlib.Path(folder).expanduser()
    if root.name != "ansible_collections":
        root = root / "ansible_collections"
    for manifest in sorted(root.glob("*/*/MANIFEST.json")):
        info = json.loads(manifest.read_text(encoding="utf-8"))["collection_info"]
        when = datetime.datetime.fromtimestamp(manifest.stat().st_mtime, datetime.timezone.utc)
        yield f"{info['namespace']}.{info['name']}", info["version"], when


def main(folders):
    total, recent = 0, 0
    for folder in folders:
        print(f"Looking in {folder}")
        for name, version, when in installed(folder):
            total += 1
            if any(word in name for word in REPORTED):
                print(f"  REPORTED NAME  {name} {version}. Investigate this machine.")
            if when >= SINCE:
                recent += 1
                print(f"  {when:%d %b %Y}  {name} {version}")
    print(f"{total} collections found, {recent} installed on or after 7 December.")
    if recent:
        print("Compare each one with the publisher's git tag, not with Galaxy.")


if __name__ == "__main__":
    main(sys.argv[1:] or default_folders())
