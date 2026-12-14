# Helper scripts

Python 3.10+; standard library only. Run init_project.py against an existing project directory. Keep .creator state free of secrets; gate and task evidence paths are relative to .creator, e.g. evidence/boot.log. State tasks contain id/status/evidence, gates contain id/status/evidence/reason. Use check_project.py <project> for record consistency and --release for strict release evidence presence; neither certifies gameplay or validates evidence contents. The evidence itself must be reviewed.

fetch_verified.py URL SHA256 quarantine/file.zip --allow-host example.org [--allow-host reviewed-redirect-host] only after upstream/source/license review. SHA256 must be independently known from trusted provenance, not simply copied from an unverified download. Script does not extract or execute, authenticate a release publisher, or replace code review. No automatic third-party downloads occur when installing this skill.

start-local.sh and start-local.ps1 are opt-in direct-launch wrappers for an already provisioned FXServer and correct private server.cfg. Check local binding, actual installed artifact launcher and database before running; use native txAdmin launch instead when required by selected recipe. Generate project-specific setup/start commands; do not treat these wrappers as a complete installer.

## Additional helpers (1.0)

- `doctor.py --project .`: nonsecret local capability inventory; does not detect every installed tool.
- `inspect_archive.py FILE.zip [--extract NEW_QUARANTINE_DIR]`: reject unsafe paths, special/encrypted entries, duplicates and oversized archives; does not review contents or authenticate source. Only use in private quarantine with no concurrent writers.
- `audit_resources.py RESOURCES_DIR [--cfg SERVER_CFG]`: static manifest dependency, duplicate, cycle and start diagnostics; review findings, not a Lua interpreter. Returns zero after a completed scan even if findings exist.
- `probe_server.py --port 30120`: bounded localhost info.json check, no real game connection or health guarantee.
- `model_economy.py templates/economy.json`: reproducible aggregate example; not empirical balance or load evidence. Copy and adjust assumptions before use. `--output` creates a new file only.
- `validate_plan.py PROJECT_PLAN.json`: enforce selected core, platform, free-only policy and valid scope/targets; not an implementation test.

From repository root, `python verify_package.py` checks basic helper behavior with local fixtures, never tests model quality or claims playable-server certification.
