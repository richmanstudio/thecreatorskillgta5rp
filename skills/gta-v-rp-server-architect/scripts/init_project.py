#!/usr/bin/env python3
"""Initialize nonsecret workflow records without overwriting existing files."""
import argparse
import json
from pathlib import Path

TEMPLATES = Path(__file__).resolve().parents[1] / "templates"

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    args = parser.parse_args()
    project = args.project.resolve()
    if not project.is_dir():
        parser.error("project must be an existing directory")
    state = project / ".creator"
    if state.is_symlink() or (state.exists() and not state.is_dir()):
        parser.error(".creator is not a safe directory")
    state.mkdir(exist_ok=True)
    evidence = state / "evidence"
    if evidence.is_symlink() or (evidence.exists() and not evidence.is_dir()):
        parser.error("evidence is not a safe directory")
    evidence.mkdir(exist_ok=True)
    for source, dest in (("project-state.json", "state.json"), ("resources.json", "resources.json"), ("requirements.md", "requirements.md"), ("evidence.md", "evidence.md")):
        target = state / dest
        if target.is_symlink():
            parser.error(f"unsafe symlink: {target}")
        try:
            with target.open("x", encoding="utf-8") as handle:
                handle.write((TEMPLATES / source).read_text(encoding="utf-8"))
            print(f"created {target}")
        except FileExistsError:
            print(f"preserved {target}")
    print("Initialized workflow records; no server or dependencies installed.")

if __name__ == "__main__":
    main()
