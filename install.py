#!/usr/bin/env python3
"""Install the reviewed skill into an existing project's .agents/skills directory."""
import argparse
import shutil
import tempfile
from pathlib import Path

NAME = "gta-v-rp-server-architect"
SOURCE = Path(__file__).resolve().parent / "skills" / NAME

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("project", type=Path)
    p.add_argument("--dry-run", action="store_true")
    args = p.parse_args()
    project = args.project.resolve(strict=True)
    if not project.is_dir() or not (SOURCE / "SKILL.md").is_file():
        p.error("project or source missing")
    for item in SOURCE.rglob("*"):
        if item.is_symlink() or not (item.is_file() or item.is_dir()):
            p.error(f"unexpected source entry: {item}")
    parent = project / ".agents" / "skills"
    for path in (project / ".agents", parent):
        if path.is_symlink() or (path.exists() and not path.is_dir()):
            p.error(f"unsafe install path: {path}")
    target = parent / NAME
    if target.exists() or target.is_symlink():
        p.error(f"existing skill preserved: {target}; review and remove/backup manually")
    if args.dry_run:
        print(f"Would install {SOURCE} -> {target}")
        return
    parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".creator-install-", dir=parent) as tmp:
        staged = Path(tmp) / NAME
        shutil.copytree(SOURCE, staged, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        # Reserve target atomically; copy without overwriting existing files.
        target.mkdir()
        try:
            shutil.copytree(staged, target, dirs_exist_ok=True)
        except Exception:
            print(f"Install interrupted; inspect incomplete directory: {target}")
            raise
    print(f"Installed: {target}")
    print("Open the project in Codex and explicitly invoke $gta-v-rp-server-architect.")

if __name__ == "__main__":
    main()
