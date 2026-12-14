#!/usr/bin/env python3
"""Deterministic simplified aggregate in-game economy scenario; not real-player simulation."""
import argparse
import json
import math
import random
from pathlib import Path

def model(cfg):
    def number(obj, key, lo, hi):
        val = obj[key]
        if isinstance(val, bool) or not isinstance(val, (int, float)) or not math.isfinite(val) or not lo <= val <= hi:
            raise ValueError(f"invalid {key}")
        return val
    players = number(cfg, "players", 1, 10000)
    hours = number(cfg, "hours", 1, 8760)
    seed = number(cfg, "seed", 0, 2**32-1)
    if any(int(v) != v for v in (players, hours, seed)):
        raise ValueError("players, hours and seed must be integers")
    players, hours, seed = map(int, (players, hours, seed))
    if players * hours > 2_000_000:
        raise ValueError("scenario exceeds operation budget")
    initial = number(cfg, "starting_balance", 0, 1e9)
    roles = cfg["archetypes"]
    if not isinstance(roles, list) or not 1 <= len(roles) <= 100:
        raise ValueError("invalid archetypes")
    weights = [number(r, "weight", 0, 1e6) for r in roles]
    if not sum(weights):
        raise ValueError("weights cannot all be zero")
    params = [(number(r, "income_per_hour", 0, 1e9), number(r, "sink_per_hour", 0, 1e9)) for r in roles]
    rng = random.Random(seed)
    assigned = rng.choices(params, weights=weights, k=players)
    balances = [float(initial)] * players
    timeline = []
    total_source = total_sink = 0.0
    for hour in range(1, hours + 1):
        for i, (income, sink) in enumerate(assigned):
            source = income * rng.uniform(.8, 1.2)
            spent = min(balances[i] + source, sink * rng.uniform(.8, 1.2))
            balances[i] += source - spent
            total_source += source
            total_sink += spent
        if hour == hours or hour % max(1, hours // 24) == 0:
            timeline.append({"hour": hour, "money_supply": round(sum(balances), 2)})
    ordered = sorted(balances)
    return {"seed": seed, "players": players, "hours": hours, "starting_supply": initial * players, "total_sources": round(total_source, 2), "total_sinks": round(total_sink, 2), "ending_supply": round(sum(balances), 2), "p10_balance": round(ordered[(players-1)//10], 2), "median_balance": round(ordered[(players-1)//2], 2), "p90_balance": round(ordered[(players-1)*9//10], 2), "timeline": timeline, "limitations": "Simplified seeded income/sink model, no real players, prices, trading, inflation estimate, or empirical calibration."}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("config", type=Path)
    p.add_argument("--output", type=Path)
    a = p.parse_args()
    try:
        result = model(json.loads(a.config.read_text(encoding="utf-8")))
        out = json.dumps(result, indent=2) + "\n"
        if a.output:
            with a.output.open("x", encoding="utf-8") as f:
                f.write(out)
        else:
            print(out, end="")
    except (OSError, ValueError, KeyError, TypeError) as e:
        print(f"ERROR: {e}")
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
