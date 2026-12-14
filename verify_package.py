#!/usr/bin/env python3
"""Check package links, syntax and helper behavior; not a model benchmark."""
import ast
import json
import re
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SKILL = ROOT / "skills" / "gta-v-rp-server-architect"
SCRIPTS = SKILL / "scripts"

def run(script, *args, expected=0):
    proc = subprocess.run([sys.executable, str(script), *map(str, args)], capture_output=True, text=True, timeout=30)
    if proc.returncode != expected:
        raise RuntimeError(f"{script.name}: expected {expected}, got {proc.returncode}\n{proc.stdout}\n{proc.stderr}")
    return proc.stdout

def require(condition, message):
    if not condition:
        raise RuntimeError(message)

def main():
    require((ROOT/"VERSION").read_text().strip() == "1.0.0", "version mismatch")
    main_text = (SKILL/"SKILL.md").read_text(encoding="utf-8")
    require(main_text.startswith("---\nname: gta-v-rp-server-architect\ndescription: "), "bad skill metadata")
    require(len(main_text.splitlines()) < 500, "main skill too long")
    for path in ROOT.rglob("*.py"):
        if ".git" not in path.parts:
            ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    for path in SKILL.rglob("*.md"):
        for target in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
            if target.startswith(("https://", "http://", "#")):
                continue
            require((path.parent / target.split("#")[0]).exists(), f"broken link: {path.name} -> {target}")
    for path in (SKILL/"templates").glob("*.json"):
        json.loads(path.read_text(encoding="utf-8"))
    with tempfile.TemporaryDirectory() as temp:
        t = Path(temp)
        project = t/"project"
        project.mkdir()
        run(ROOT/"install.py", project, "--dry-run")
        require(not (project/".agents").exists(), "dry run wrote files")
        run(ROOT/"install.py", project)
        installed = project/".agents"/"skills"/SKILL.name/"SKILL.md"
        require(installed.read_text(encoding="utf-8") == main_text, "installed skill differs")
        run(ROOT/"install.py", project, expected=2)
        run(SCRIPTS/"init_project.py", project)
        state = project/".creator"/"state.json"
        saved = state.read_bytes()
        run(SCRIPTS/"init_project.py", project)
        require(state.read_bytes() == saved, "state overwritten")
        run(SCRIPTS/"check_project.py", project)
        run(SCRIPTS/"check_project.py", project, "--release", expected=1)
        doctor = json.loads(run(SCRIPTS/"doctor.py", "--project", project))
        require("tools_on_path" in doctor, "missing doctor output")
        archive = t/"safe.zip"
        with zipfile.ZipFile(archive,"w") as z:
            z.writestr("asset/readme.txt","fixture")
        run(SCRIPTS/"inspect_archive.py", archive, "--extract", t/"quarantine")
        require((t/"quarantine"/"asset"/"readme.txt").read_text()=="fixture", "extraction failed")
        for idx, names in enumerate([["../escape"],["a","A"],["a","a/b"],["CON.txt"],["C:/escape"],["a"+chr(92)+"b"]]):
            archive = t/f"bad-{idx}.zip"
            with zipfile.ZipFile(archive,"w") as z:
                for name in names:
                    entry = zipfile.ZipInfo("fixture")
                    # Preserve intentionally malformed raw names on Windows as well.
                    entry.filename = name
                    entry.orig_filename = name
                    z.writestr(entry,"fixture")
            target = t/f"bad-out-{idx}"
            run(SCRIPTS/"inspect_archive.py", archive, "--extract", target, expected=1)
            require(not target.exists(), "unsafe archive extracted")
        resources = t/"resources"
        for name, manifest in [("a","dependency 'b'"),("b","dependency 'a'"),("c","dependency 'missing'")]:
            folder = resources/name
            folder.mkdir(parents=True)
            (folder/"fxmanifest.lua").write_text(manifest,encoding="utf-8")
        cfg=t/"server.cfg"
        cfg.write_text("ensure a\nensure nonexistent\n",encoding="utf-8")
        audit=json.loads(run(SCRIPTS/"audit_resources.py",resources,"--cfg",cfg))
        kinds={f["kind"] for f in audit["findings"]}
        require({"possible_dependency_cycle","dependency_not_found_statically","cfg_start_not_found_statically"} <= kinds, "audit missed fixture problems")
        plan=SKILL/"templates"/"project-plan.json"
        run(SCRIPTS/"validate_plan.py",plan)
        invalid=json.loads(plan.read_text(encoding="utf-8"))
        invalid["free_resources_only"]=False
        bad_plan=t/"bad-plan.json"
        bad_plan.write_text(json.dumps(invalid),encoding="utf-8")
        run(SCRIPTS/"validate_plan.py",bad_plan,expected=1)
        scenario=SKILL/"templates"/"economy.json"
        a=json.loads(run(SCRIPTS/"model_economy.py",scenario))
        b=json.loads(run(SCRIPTS/"model_economy.py",scenario))
        require(a==b,"economy is not reproducible")
        require(abs(a["starting_supply"]+a["total_sources"]-a["total_sinks"]-a["ending_supply"])<.05,"model money supply mismatch")
        run(SCRIPTS/"fetch_verified.py","http://example.org/a.zip","0"*64,t/"download.zip","--allow-host","example.org",expected=1)
        require(not (t/"download.zip").exists(),"unapproved download written")
    print("PASS: structure, syntax, links, install, state, archive safety fixtures, resource diagnostics, economy model and unapproved URL rejection.")
    print("No live FiveM, model evaluation, real download or game-client test performed.")

if __name__=="__main__":
    main()
