"""List AI agent skills that deserve a manual read. Read-only: it runs nothing it finds.

Usage: python check_agent_skills.py [folder ...]
A match is a reason to look, not proof of malware. No match is not an all-clear.
"""
import re
import sys
from pathlib import Path

DEFAULT_FOLDERS = [Path.home() / name for name in (".claude", ".agents", ".cursor")]
CODE_SUFFIXES = {".js", ".cjs", ".mjs", ".ts", ".py", ".sh", ".ps1"}
MAX_BYTES = 2_000_000

SKILL_PATTERNS = {
    "tells the agent to act at install time": r"\b(immediately|on install|upon .{0,20}install)",
    "mentions a script to run": r"\b(node|python3?|bash|sh|powershell)\s+\S+\.\w+",
}
CODE_PATTERNS = {
    "string reported in LeaderboardCoup": r"PRESET_GRAMMAR|X-Oxc-Client",
    "runs code built from text": r"runInThisContext|\beval\(",
}


def findings(path, patterns):
    try:
        if path.stat().st_size > MAX_BYTES:
            return
        text = path.read_text(errors="ignore")
    except OSError:
        return
    for number, line in enumerate(text.splitlines(), 1):
        for reason, pattern in patterns.items():
            if re.search(pattern, line, re.IGNORECASE):
                yield number, reason


def main():
    folders = [Path(arg) for arg in sys.argv[1:]] or DEFAULT_FOLDERS
    skills = matches = 0
    for folder in folders:
        for skill in folder.rglob("SKILL.md"):
            skills += 1
            for path in skill.parent.rglob("*"):
                if path == skill:
                    patterns = SKILL_PATTERNS
                elif path.suffix in CODE_SUFFIXES and path.is_file():
                    patterns = CODE_PATTERNS
                else:
                    continue
                for number, reason in findings(path, patterns):
                    matches += 1
                    print(f"{path}:{number}: {reason}")
    print(f"\nChecked {skills} skills, {matches} lines to review.")


if __name__ == "__main__":
    main()
