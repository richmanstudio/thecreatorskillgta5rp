#!/usr/bin/env bash
# Explicit FXServer launcher; no automatic install, firewall or credential changes.
set -euo pipefail
if [ "$#" -ne 2 ]; then echo "Usage: bash start-local.sh /path/to/FXServer/run.sh /path/to/server-data"; exit 2; fi
launcher="$(cd "$(dirname "$1")" && pwd)/$(basename "$1")"
data="$(cd "$2" && pwd)"
test -x "$launcher" || { echo "FXServer launcher missing/not executable"; exit 2; }
test -f "$data/server.cfg" || { echo "server.cfg missing"; exit 2; }
cd "$data"
exec "$launcher" +exec server.cfg
