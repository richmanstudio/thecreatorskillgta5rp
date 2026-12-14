#!/usr/bin/env python3
"""Validate a generated project plan's explicit scope and basic policy."""
import argparse
import json
import math
from pathlib import Path

FORBIDDEN={"disease","enhanced","custom_core","paid_resources"}
MODULES={"identity","character","inventory","needs","death_revival","documents","skills","reputation","emotes","voice","radio","phone","social","gps","quests","events","achievements","weather_time","economy","banking","loans","taxes","businesses","marketplace","production","crafting","government","police","sheriff","ems","fire","courts","lawyers","prosecution","prison","military","mdt","factions","crime","territory","civilian_jobs","transport","vehicles","property","world","graphics","nui","branding","admin","website","account","wiki","forum","applications","discord","telegram","statistics","monetization"}

def validate(plan):
    errors=[]
    if not isinstance(plan,dict):
        return ["plan must be an object"]
    if plan.get("schema_version")!=1 or plan.get("platform")!="fivem" or plan.get("edition")!="legacy":
        errors.append("expected schema 1 and FiveM Legacy")
    if plan.get("framework") not in {"esx","qbox","qbcore"}:
        errors.append("select one supported existing framework")
    if plan.get("free_resources_only") is not True:
        errors.append("only free resources permitted")
    if not isinstance(plan.get("name"),str) or not plan["name"].strip():
        errors.append("name required")
    scope=plan.get("scope")
    if not isinstance(scope,dict):
        return errors+["scope object required"]
    sets={}
    for key in ("included","excluded","deferred"):
        vals=scope.get(key)
        if not isinstance(vals,list) or not all(isinstance(v,str) and v for v in vals):
            errors.append(f"{key}: expected string list")
            vals=[]
        sets[key]=set(vals)
        if len(vals)!=len(sets[key]):
            errors.append(f"{key}: duplicate module")
    if any(sets[a]&sets[b] for a,b in (("included","excluded"),("included","deferred"),("excluded","deferred"))):
        errors.append("scope lists overlap")
    if not FORBIDDEN<=sets["excluded"]:
        errors.append("mandatory exclusions missing")
    if FORBIDDEN&(sets["included"]|sets["deferred"]):
        errors.append("forbidden module selected")
    for key in ("included","deferred"):
        unknown={m for m in sets[key] if m not in MODULES and not m.startswith("custom:")}
        if unknown:
            errors.append(f"{key}: unknown modules {sorted(unknown)}; use custom: prefix for new legal modules")
    if not sets["included"]:
        errors.append("at least one module required")
    targets=plan.get("targets",{})
    if not isinstance(targets,dict):
        return errors+["targets object required"]
    for key in ("concurrent_players","client_fps"):
        v=targets.get(key)
        if isinstance(v,bool) or not isinstance(v,(int,float)) or not math.isfinite(v) or v<=0:
            errors.append(f"positive numeric {key} required")
    for key in ("client_hardware","resolution"):
        if not isinstance(targets.get(key),str) or not targets[key].strip():
            errors.append(f"{key} required")
    if targets.get("environment") not in {"local","staging","production"}:
        errors.append("invalid target environment")
    requirements=plan.get("requirements")
    ids=set()
    covered=set()
    if not isinstance(requirements,list):
        return errors+["requirements array required"]
    for req in requirements:
        if not isinstance(req,dict):
            errors.append("invalid requirement")
            continue
        rid=req.get("id")
        if not isinstance(rid,str) or not rid.strip() or rid in ids:
            errors.append("missing/duplicate requirement ID")
        else:
            ids.add(rid)
        module=req.get("module")
        if not isinstance(module,str) or module not in sets["included"]:
            errors.append(f"{rid}: requirement references nonincluded module")
        else:
            covered.add(module)
        if req.get("priority") not in {"MUST","SHOULD","OPTIONAL"} or not isinstance(req.get("acceptance"),str) or not req["acceptance"].strip():
            errors.append(f"{rid}: priority or acceptance missing")
    if sets["included"]-covered:
        errors.append(f"modules without requirements: {sorted(sets['included']-covered)}")
    return errors

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("plan",type=Path)
    a=p.parse_args()
    try:
        errors=validate(json.loads(a.plan.read_text(encoding="utf-8")))
    except (OSError,ValueError) as e:
        print(f"ERROR: {e}")
        return 1
    for e in errors:
        print(f"ERROR: {e}")
    print("Plan structure "+("FAIL" if errors else "PASS")+"; platform capacity, licenses, and implementation require separate verification.")
    return int(bool(errors))

if __name__=="__main__":
    raise SystemExit(main())
