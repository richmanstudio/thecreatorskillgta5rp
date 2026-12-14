#!/usr/bin/env python3
"""Static FiveM manifest inventory and simple cfg diagnostics (not a Lua parser)."""
import argparse
import json
import re
from collections import defaultdict
from pathlib import Path

QUOTED = re.compile(r"""['"]([^'"]+)['"]""")
SINGLE = re.compile(r"(?m)^\s*dependency\s+(['\"])([^'\"]+)\1")
GROUP = re.compile(r"(?ms)^\s*dependencies\s*\{([^}]+)\}")
START = re.compile(r"^\s*(ensure|start)\s+([^\s#]+)", re.I)

def audit(root, cfg=None):
    findings, resources = [], defaultdict(list)
    for filename in ("fxmanifest.lua", "__resource.lua"):
        for path in sorted(root.rglob(filename)):
            if path.is_symlink() or any(p.is_symlink() for p in path.parents if p != root.parent):
                findings.append({"kind":"skipped_symlink","path":str(path.relative_to(root))})
                continue
            folder = path.parent
            text = path.read_text(encoding="utf-8", errors="replace")
            deps = set(m[2] for m in SINGLE.findall(text))
            for match in GROUP.findall(text):
                deps.update(QUOTED.findall(match))
            resources[folder.name].append({"path":str(folder.relative_to(root)), "dependencies":sorted(deps), "manifest":filename})
    for name, entries in resources.items():
        if len(entries) > 1:
            findings.append({"kind":"duplicate_name_or_manifest","resource":name,"paths":[e["path"] for e in entries]})
        for entry in entries:
            for dep in entry["dependencies"]:
                if not dep.startswith("/") and dep not in resources:
                    findings.append({"kind":"dependency_not_found_statically","resource":name,"dependency":dep})
    graph = {name: set(e["dependencies"][i] for e in entries for i in range(len(e["dependencies"])) if e["dependencies"][i] in resources) for name, entries in resources.items()}
    active, done = set(), set()
    def visit(name, trail):
        if name in active:
            findings.append({"kind":"possible_dependency_cycle","cycle":trail+[name]})
            return
        if name in done:
            return
        active.add(name)
        for dep in sorted(graph[name]):
            visit(dep, trail+[name])
        active.remove(name)
        done.add(name)
    for name in sorted(graph):
        visit(name, [])
    cores = sorted(set(resources) & {"es_extended","qb-core","qbx_core"})
    if len(cores) > 1:
        findings.append({"kind":"multiple_core_directories","resources":cores})
    starts = []
    if cfg:
        for line in cfg.read_text(encoding="utf-8", errors="replace").splitlines():
            if line.lstrip().startswith("#"):
                continue
            m = START.match(line)
            if m:
                name = m[2].strip("\"'")
                starts.append(name)
                if name not in resources and not (name.startswith("[") and name.endswith("]")):
                    findings.append({"kind":"cfg_start_not_found_statically","resource":name})
        if len(starts) != len(set(starts)):
            findings.append({"kind":"duplicate_cfg_start"})
    return {"resources":dict(resources),"core_directories":cores,"cfg_starts":starts,"findings":findings,"limitations":"Heuristic only: dynamic manifests, comments, provide aliases, cfg includes and runtime state require manual review; findings may be false positives."}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("resources", type=Path)
    p.add_argument("--cfg", type=Path)
    a = p.parse_args()
    if not a.resources.is_dir():
        p.error("resources directory missing")
    try:
        print(json.dumps(audit(a.resources.resolve(),a.cfg),indent=2))
    except (OSError, RecursionError) as e:
        print(f"ERROR: {type(e).__name__}")
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
