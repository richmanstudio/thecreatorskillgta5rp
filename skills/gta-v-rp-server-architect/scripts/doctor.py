#!/usr/bin/env python3
"""Report local tool availability without accessing secrets or installing software."""
import argparse
import json
import platform
import shutil
import sys
from pathlib import Path

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--project", type=Path, default=Path("."))
    args = p.parse_args()
    root = args.project.resolve(strict=True)
    if not root.is_dir():
        p.error("project must be a directory")
    tools = ["git", "python", "python3", "node", "npm", "pnpm", "lua", "luac", "dotnet", "docker", "mariadb", "mysql", "7z", "FXServer", "FXServer.exe", "pwsh", "bash"]
    report = {
        "os": platform.system(), "architecture": platform.machine(),
        "python": platform.python_version(),
        "disk_free_bytes": shutil.disk_usage(root).free,
        "tools_on_path": {name: shutil.which(name) is not None for name in tools},
        "project_files": {name: (root / name).exists() for name in ("AGENTS.md", ".git", ".creator", "server-data", "server.cfg")},
        "manual_confirmation_required": ["FXServer artifact/build and license key", "GTA V Legacy/FiveM client and test players", "database connection", "network permissions and target hardware"],
    }
    print(json.dumps(report, indent=2))
    return 0 if sys.version_info >= (3, 10) else 1

if __name__ == "__main__":
    raise SystemExit(main())
