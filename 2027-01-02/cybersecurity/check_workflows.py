"""Read-only check of GitHub Actions workflow files for four common risks.

    pip install pyyaml
    python check_workflows.py path/to/repo

It reads .github/workflows/*.yml and *.yaml, changes nothing and sends nothing.
A clean result is not proof of safety. The rules follow GitHub's secure use guide:
https://docs.github.com/en/actions/reference/security/secure-use
"""
import re
import sys
from pathlib import Path

import yaml

SHA = re.compile(r"@[0-9a-f]{40}$")
# Values that an outsider can write, such as a pull request title.
UNTRUSTED = re.compile(
    r"\$\{\{[^}]*github\.(head_ref|event\.[\w.*\[\]-]*(title|body|message|name|email|ref|label|default_branch))\b[^}]*\}\}"
)


def triggers(doc):
    on = doc.get("on", doc.get(True))  # YAML 1.1 reads the key `on` as True
    if isinstance(on, str):
        return {on}
    return set(on or ())


def check(text):
    doc = yaml.safe_load(text)
    if not isinstance(doc, dict):
        return ["not a workflow file"]
    found = []
    jobs = doc.get("jobs") or {}
    for name, job in jobs.items():
        if "permissions" not in doc and "permissions" not in job:
            found.append(f"{name}: no permissions set, so the token uses the repository default")
        if (doc.get("permissions") == "write-all") or job.get("permissions") == "write-all":
            found.append(f"{name}: token has write-all permissions")
        uses = [job["uses"]] if "uses" in job else []
        for step in job.get("steps") or []:
            if "uses" in step:
                uses.append(step["uses"])
            if UNTRUSTED.search(str(step.get("run", ""))):
                found.append(f"{name}: outside text goes straight into a shell command")
            ref = str((step.get("with") or {}).get("ref", ""))
            if (
                "pull_request_target" in triggers(doc)
                and str(step.get("uses", "")).startswith("actions/checkout")
                and re.search(r"head|merge", ref)
            ):
                found.append(f"{name}: pull_request_target checks out the pull request's code")
        for u in uses:
            if not u.startswith(("./", "docker://")) and not SHA.search(u):
                found.append(f"{name}: {u} is not pinned to a full commit SHA")
    return found


def main(repo):
    folder = Path(repo) / ".github" / "workflows"
    files = sorted([*folder.glob("*.yml"), *folder.glob("*.yaml")])
    if not files:
        print(f"No workflow files in {folder}")
        return 0
    total = 0
    for f in files:
        try:
            found = check(f.read_text(encoding="utf-8"))
        except yaml.YAMLError as e:
            found = [f"could not read: {type(e).__name__}"]
        total += len(found)
        print(f"{f.name}: {len(found)} to review")
        for line in found:
            print(f"  - {line}")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
