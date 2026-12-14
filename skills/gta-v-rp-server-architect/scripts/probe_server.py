#!/usr/bin/env python3
"""Probe the local FXServer info endpoint; never fetch remote hosts or follow redirects."""
import argparse
import http.client
import json
import time

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--port", type=int, default=30120)
    p.add_argument("--attempts", type=int, default=5)
    p.add_argument("--interval", type=float, default=2)
    a = p.parse_args()
    if not 1 <= a.port <= 65535 or not 1 <= a.attempts <= 60 or not 0 <= a.interval <= 30:
        p.error("invalid probe settings")
    for attempt in range(1, a.attempts + 1):
        conn = http.client.HTTPConnection("127.0.0.1", a.port, timeout=5)
        try:
            conn.request("GET", "/info.json", headers={"Accept": "application/json"})
            res = conn.getresponse()
            raw = res.read(2 * 1024 * 1024 + 1)
            if res.status != 200 or len(raw) > 2 * 1024 * 1024:
                raise ValueError(f"HTTP {res.status} or excessive response size")
            info = json.loads(raw)
            if not isinstance(info, dict) or not any(k in info for k in ("resources", "server", "vars")):
                raise ValueError("unexpected info response")
            resources = info.get("resources")
            print(json.dumps({"status": "HTTP endpoint responds", "port": a.port, "attempt": attempt, "advertised_resource_count": len(resources) if isinstance(resources, list) else None, "limitations": "not proof of resource health or client gameplay"}))
            return 0
        except (OSError, ValueError, http.client.HTTPException) as e:
            print(f"Attempt {attempt}: {type(e).__name__}; local endpoint not verified")
        finally:
            conn.close()
        if attempt < a.attempts:
            time.sleep(a.interval)
    return 1

if __name__ == "__main__":
    raise SystemExit(main())
