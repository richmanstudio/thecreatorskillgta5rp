# Practical execution and delivery

From the target workspace with Python 3.10+ and the skill path resolved:
- Run doctor.py --project . to identify tools; manually confirm FXServer, game client, Cfx credentials and network. Missing optional tools do not block unrelated work.
- Run init_project.py . once. Fill state, requirements, resources and evidence; add decisions, GDD, source notes and tasks. No secrets.
- Use fetch_verified.py for approved HTTPS downloads with known digest; inspect_archive.py archive.zip (list/validate), then --extract into a new quarantine path only after review. Use trusted native tools for non-ZIP archives. Review source/license and run in private isolated environment before import.
- Run audit_resources.py server-data/resources --cfg server-data/server.cfg for manifest/dependency/start diagnostics; static heuristics do not execute Lua or resolve dynamic manifests, aliases, cfg includes or runtime dependencies completely. Inspect findings manually.
- Generate project-specific install, migration, start/stop and health commands based on real recipe and OS; use supplied start-local wrappers only after confirming private binding and valid config. DB and key must be configured separately.
- Run probe_server.py --port 30120 (or actual authorized local port) after starting FXServer; capture output. It tests local HTTP response, not game connection or resource readiness.
- Use model_economy.py economy.json --output .creator/evidence/economy.json for deterministic aggregate scenario model. Calibrate with observed gameplay; model is not a real load test.
- Run check_project.py . for record structure. Complete G01–G11 preflight before authorized public deployment; after actual deployment and smoke test record G12 PASS and run --release. Local-only projects must not claim public release.

## User-facing handover
Provide actual folder/repository and commit, prerequisites, key configuration (private), one-command local startup after dependencies, exact client connect steps, selected framework/versions, feature and exclusion matrix, resource registry/licensing, architecture and code map, migrations/backup/restore, admin/player/developer guides, security/visual/performance evidence, tests and known blockers. Distinguish tool exit code, boot, actual gameplay and public release. Report what is measured and what is not. Provide specific owner actions for missing game client/key/credentials; never promise a future autonomous task.

## Completion behavior
Do not stop after installing a recipe or producing a plan. Continue feature by feature, run actual commands, inspect failures and fix. If a global blocker prevents runtime, complete independent code, static checks and documentation; do not mislabel it as a tested server. Preserve checkpoint and next actions for a future explicit continuation. Protect existing code and data, no destructive or public changes without authorization.
