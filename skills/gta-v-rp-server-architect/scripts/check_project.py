#!/usr/bin/env python3
"""Validate project workflow records; does not execute or certify game tests."""
import argparse
import json
import re
from pathlib import Path, PurePosixPath
from urllib.parse import urlparse

GATES = {f"G{i:02}" for i in range(1, 13)}
GATE_STATES = {"PASS", "FAIL", "BLOCKED", "NOT_APPLICABLE"}
TASK_STATES = {"pending", "in_progress", "blocked", "done"}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("project", type=Path)
    p.add_argument("--release", action="store_true", help="require gate records and applicable release checks to pass")
    a = p.parse_args()
    root = a.project.resolve() / ".creator"
    errors = []
    def load(name):
        try:
            result = json.loads((root / name).read_text(encoding="utf-8"))
            if not isinstance(result, dict):
                raise ValueError("expected object")
            if result.get("schema_version") != 1:
                errors.append(f"{name}: unsupported schema_version")
            return result
        except (OSError, ValueError) as e:
            errors.append(f"{name}: {e}")
            return {}
    def array(obj, key):
        value = obj.get(key)
        if not isinstance(value, list):
            errors.append(f"{key}: expected list")
            return []
        return value
    def evidence_exists(path):
        if not isinstance(path, str) or not path:
            return False
        candidate = (root / path).resolve()
        return candidate.is_relative_to(root.resolve()) and candidate.is_file()
    state, lock = load("state.json"), load("resources.json")
    names = set()
    for r in array(lock, "resources"):
        if not isinstance(r, dict):
            errors.append("invalid resource entry")
            continue
        name = r.get("name")
        if not isinstance(name, str) or not name or name in names:
            errors.append("missing or duplicate resource name")
            continue
        names.add(name)
        if r.get("review_status") != "approved" or r.get("free") is not True:
            errors.append(f"{name}: not approved/free")
        for field in ("source_url", "revision", "license", "license_url", "install_path", "reviewed_at"):
            if not isinstance(r.get(field), str) or not r[field].strip():
                errors.append(f"{name}: missing {field}")
        for field in ("source_url", "license_url"):
            u = urlparse(str(r.get(field, "")))
            if u.scheme != "https" or not u.hostname or u.username or u.password:
                errors.append(f"{name}: invalid {field}")
        path = PurePosixPath(str(r.get("install_path", "")))
        if path.is_absolute() or ".." in path.parts or ":" in str(path) or chr(92) in str(path):
            errors.append(f"{name}: unsafe install_path")
        if str(r.get("revision", "")).lower() in {"main", "master", "latest", "head"}:
            errors.append(f"{name}: unpinned revision")
        digest = r.get("sha256")
        if digest is not None and not re.fullmatch(r"[a-fA-F0-9]{64}", str(digest)):
            errors.append(f"{name}: invalid sha256")
    task_ids = set()
    for t in array(state, "tasks"):
        if not isinstance(t, dict):
            errors.append("invalid task entry")
            continue
        tid = t.get("id")
        if not isinstance(tid, str) or not tid or tid in task_ids:
            errors.append("missing/duplicate task id")
            continue
        task_ids.add(tid)
        if t.get("status") not in TASK_STATES:
            errors.append(f"{tid}: invalid task status")
        if t.get("status") == "done" and not evidence_exists(t.get("evidence")):
            errors.append(f"{tid}: missing evidence file")
        if a.release and t.get("status") != "done":
            errors.append(f"{tid}: task incomplete")
    seen = set()
    for g in array(state, "gates"):
        if not isinstance(g, dict):
            errors.append("invalid gate entry")
            continue
        gid, status = g.get("id"), g.get("status")
        if gid not in GATES or gid in seen:
            errors.append(f"invalid or duplicate gate: {gid}")
            continue
        seen.add(gid)
        if status not in GATE_STATES:
            errors.append(f"{gid}: invalid status")
        if status == "PASS" and not evidence_exists(g.get("evidence")):
            errors.append(f"{gid}: missing evidence file")
        if status == "NOT_APPLICABLE" and not g.get("reason"):
            errors.append(f"{gid}: missing scope rationale")
        if a.release and (status not in {"PASS", "NOT_APPLICABLE"} or (gid in {"G01","G02","G03","G04","G05","G06","G07","G09","G10","G11","G12"} and status != "PASS")):
            errors.append(f"{gid}: release gate not passed")
    if a.release:
        for missing in sorted(GATES - seen):
            errors.append(f"{missing}: missing gate")
        if not task_ids or not names:
            errors.append("release requires populated tasks and resource registry")
        if state.get("framework") not in {"esx", "qbox", "qbcore"}:
            errors.append("release requires selected framework: esx/qbox/qbcore")
    for e in errors:
        print(f"ERROR: {e}")
    print(f"Structural validation: {'FAIL' if errors else 'PASS'}; not proof of runtime quality.")
    return 1 if errors else 0

if __name__ == "__main__":
    raise SystemExit(main())
