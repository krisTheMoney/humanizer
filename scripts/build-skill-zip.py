#!/usr/bin/env python3
"""Build a ZIP of the Humanizer skill that Claude accepts as an upload."""

from __future__ import annotations

import re
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
SKILL_NAME = "humanizer"
DIST = ROOT / "dist"
FILES = ("SKILL.md", "LICENSE")


def read_version(skill: str) -> str:
    metadata = re.match(r"\A---\n(.*?)\n---\n", skill, re.DOTALL)
    if metadata is None:
        raise SystemExit("SKILL.md must begin with YAML metadata")
    version = re.search(
        r'(?m)^\s+version:\s*["\']([^"\']+)["\']\s*$', metadata.group(1)
    )
    if version is None:
        raise SystemExit("Add metadata.version to SKILL.md")
    return version.group(1)


def main() -> None:
    version = read_version((ROOT / "SKILL.md").read_text(encoding="utf-8"))
    DIST.mkdir(exist_ok=True)
    archive = DIST / f"{SKILL_NAME}.zip"

    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as bundle:
        for name in FILES:
            source = ROOT / name
            if not source.is_file():
                raise SystemExit(f"Missing package file: {name}")
            bundle.write(source, f"{SKILL_NAME}/{name}")

    size_kb = archive.stat().st_size / 1024
    print(f"Built {archive.relative_to(ROOT)} for v{version} ({size_kb:.1f} KB)")
    print(f"Upload it to Claude as the skill folder {SKILL_NAME}/")


if __name__ == "__main__":
    main()
