"""Publish the prepared Fall 2026 HW 10 solutions after their release time."""

import hashlib
import io
import os
from pathlib import Path
import re
import subprocess
import sys
import zipfile
import tempfile
import time
from datetime import datetime, timedelta, timezone
from urllib.request import Request, urlopen

START = datetime(2026, 12, 9, 6, tzinfo=timezone.utc)
END = START + timedelta(days=2)
SITE = "https://eecs245.org"
RESOURCE = Path("resources/homeworks/hw10")
PACKAGE = Path("_incoming/hw10-solutions-2026.zip.enc")
MODULE = Path("_modules/week-14.md")
MARKER = Path(".github/releases/hw10-solutions-2026.complete")
STUDENT_PDF_SHA = "f24d67bdd358a47e67df039f792a733c1e3b6a3c2b7befc4cf9d89047c145653"
STUDENT_PAGE_SHA = "39d83c5a88844e394a04f362fc5ab0e07f13a5a78d92cb9fe8e2152e7515befa"
PACKAGE_SHA = "92d1b89227b8f300c224d8ad06dffe6d145a49e0fb22961f01f80ba230e603a1"
SOLUTION_PDF_SHA = "0c4c621476399b4cfd229e2c309cf9e5b84d9019bbcd09bb23d6dc57f16914a5"
PAYLOAD_FILES = {
    "hw10-code-solutions.py",
    "hw10-solutions.pdf",
    "imgs/lamb-0.png",
    "imgs/lamb-max.png",
    "imgs/state-hw10.png",
    "index.md",
}
HOMEWORK_LINK = "../resources/homeworks/hw10/"


def wait_for_release():
    now = datetime.now(timezone.utc)
    if not START - timedelta(hours=2) <= now < END:
        return False
    while (remaining := (START - datetime.now(timezone.utc)).total_seconds()) > 0:
        time.sleep(min(remaining, 30))
    return datetime.now(timezone.utc) < END


def prepare_release(validate_only):
    module = MODULE.read_text()
    events = list(re.finditer(r"(?m)^      - name: HW 10\n(?:^        .+\n)*", module))
    if len(events) != 1:
        raise RuntimeError("Expected exactly one HW 10 homepage event.")
    event = events[0]
    if (
        "        type: hw\n" not in event[0]
        or f"        problems: {HOMEWORK_LINK}\n" not in event[0]
    ):
        raise RuntimeError("The HW 10 homepage link changed.")

    if MARKER.exists():
        if hashlib.sha256((RESOURCE / "hw10-solutions.pdf").read_bytes()).hexdigest() != SOLUTION_PDF_SHA:
            raise RuntimeError("The released solutions PDF changed.")
        print("HW 10 solutions are already committed.")
        return False

    published = {"hw10.pdf": STUDENT_PDF_SHA, "index.md": STUDENT_PAGE_SHA}
    for name, expected in published.items():
        if hashlib.sha256((RESOURCE / name).read_bytes()).hexdigest() != expected:
            raise RuntimeError(f"The posted HW 10 {name} changed. Review the package before releasing.")

    payload = subprocess.run(
        [
            "openssl", "enc", "-d", "-aes-256-cbc", "-pbkdf2", "-iter", "200000",
            "-pass", "env:HW10_RELEASE_PASSWORD", "-in", str(PACKAGE),
        ],
        check=True, capture_output=True,
    ).stdout
    if hashlib.sha256(payload).hexdigest() != PACKAGE_SHA:
        raise RuntimeError("The decrypted package did not match the reviewed release.")

    sys.path.insert(0, str(Path("scripts").resolve()))
    from check_assignment_html import check_source_markdown

    with tempfile.TemporaryDirectory() as directory:
        staging = Path(directory) / "hw10"
        with zipfile.ZipFile(io.BytesIO(payload)) as archive:
            members = archive.namelist()
            if len(members) != len(PAYLOAD_FILES) or set(members) != PAYLOAD_FILES:
                raise RuntimeError("Unexpected files in the HW 10 release package.")
            archive.extractall(staging)
        page = staging / "index.md"
        failures = check_source_markdown(page, allow_solutions=True)
        if failures:
            raise RuntimeError("\n".join(failures))
        if page.read_text().count("<summary>Solution</summary>") != 25 or "hw10-solutions.pdf" not in page.read_text():
            raise RuntimeError("The HW 10 page must include the solutions and their PDF link.")
        if validate_only:
            print("The encrypted HW 10 package matches the posted assignment and passes validation.")
            return False
        for name in sorted(PAYLOAD_FILES):
            destination = RESOURCE / name
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_bytes((staging / name).read_bytes())

    updated_event = re.sub(r"(?m)^        solutions:.*\n", "", event[0])
    updated_event += "        solutions: true\n"
    MODULE.write_text(module[:event.start()] + updated_event + module[event.end():])
    MARKER.parent.mkdir(parents=True, exist_ok=True)
    MARKER.write_text("Released Fall 2026 HW 10 solutions.\n")
    return True


def fetch(path):
    request = Request(f"{SITE}/{path}?hw10-release={time.time_ns()}", headers={"Cache-Control": "no-cache"})
    with urlopen(request, timeout=20) as response:
        return response.read()


def live():
    try:
        homepage = fetch("").decode()
        page = fetch(f"{RESOURCE}/").decode()
        pdf = fetch(f"{RESOURCE}/hw10-solutions.pdf")
    except OSError:
        return False
    homepage_link = r'<a\b[^>]*href=["\'][^"\']*resources/homeworks/hw10/["\'][^>]*>\s*<b>'
    pdf_link = r'href=["\'][^"\']*hw10-solutions\.pdf["\']'
    return (
        re.search(homepage_link, homepage) is not None
        and re.search(pdf_link, page) is not None
        and len(re.findall(r"<summary>\s*Solution\s*</summary>", page)) == 25
        and "hw10-code-solutions.py" in page
        and hashlib.sha256(pdf).hexdigest() == SOLUTION_PDF_SHA
    )


def output(name, value):
    with open(os.environ["GITHUB_OUTPUT"], "a") as stream:
        stream.write(f"{name}={str(value).lower()}\n")


if __name__ == "__main__":
    command = sys.argv[1]
    if command == "window":
        output("due", wait_for_release())
    elif command == "prepare":
        validate_only = os.environ["VALIDATE_ONLY"] == "true"
        if not validate_only and not START <= datetime.now(timezone.utc) < END:
            raise SystemExit("Publication is outside the scheduled release window.")
        output("changed", prepare_release(validate_only))
    elif command == "live":
        output("live", live())
    elif command == "verify":
        deadline = time.monotonic() + 25 * 60
        while not live():
            if time.monotonic() >= deadline:
                raise SystemExit("The homepage, HW 10 solutions page, and solutions PDF did not all go live.")
            time.sleep(30)
        print(f"Verified the live homepage link and solutions at {SITE}/{RESOURCE}/")
    else:
        raise SystemExit(f"Unknown command {command}")
