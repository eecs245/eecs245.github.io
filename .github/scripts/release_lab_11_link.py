#!/usr/bin/env python3
"""Release Lab 11 at 5:31 PM Eastern on December 2, 2026."""
from datetime import datetime, timezone
from pathlib import Path
import os
import re
import sys

RELEASE_AT = datetime(2026, 12, 2, 22, 31, tzinfo=timezone.utc)
RELEASE_END = datetime(2026, 12, 5, tzinfo=timezone.utc)


def release(path: Path, now: datetime) -> tuple[bool, bool]:
    if not RELEASE_AT <= now < RELEASE_END:
        print("Outside the one-time Lab 11 release window.")
        return False, False
    text = path.read_text()
    pattern = r"(?m)^      - name: LAB 11\n(?:^        .*\n)*"
    matches = list(re.finditer(pattern, text))
    if len(matches) != 1:
        raise RuntimeError("Expected exactly one Lab 11 event.")
    match = matches[0]
    entry = match.group()
    if "        type: lab\n" not in entry:
        raise RuntimeError("Lab 11 has an unexpected event type.")
    updated = re.sub(r"(?m)^        (?:scheduled_problems|problems_release_at|problems):.*\n", "", entry)
    updated += "        problems: ../resources/labs/lab11/\n"
    changed = entry != updated
    if changed:
        path.write_text(text[:match.start()] + updated + text[match.end():])
    print("Lab 11 linked." if changed else "Lab 11 is already released.")
    return True, changed


if __name__ == "__main__":
    due, changed = release(Path(sys.argv[1] if len(sys.argv) > 1 else "_modules/week-14.md"), datetime.now(timezone.utc))
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a") as output:
            output.write(f"due={str(due).lower()}\nchanged={str(changed).lower()}\n")
