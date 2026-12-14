# Quality gates and evidence

Statuses: PASS only from observed successful test/evidence; FAIL observed defect; BLOCKED cannot run or unmet dependency; NOT_APPLICABLE with explicit scope rationale. A gate may not be PASS if its mandatory subtests are blocked. No fake evidence, no silent exclusions. Distinguish code-complete, local boot verified, playable verified, staging ready, and public release ready. All required functionality, data-integrity, security and deployment gates must pass for release; if not, report partial readiness. No percent/10 rating without rubric.

| Gate | Required proof |
|---|---|
| G01 Scope & provenance | Requirements traceability, approved versions/license/asset rights, exclusions, no paid resources, Legacy and selected core verified |
| G02 Build | Fresh install from locked deps, lint/typecheck/unit/build exit codes, manifest and config checks, secret scan |
| G03 Runtime | Actual FXServer startup log, selected resources started, DB connection/migrations, no fatal startup errors |
| G04 Playability | Real client connection, character/spawn, agreed gameplay journeys, UI interactions, reconnect; screenshots/logs |
| G05 Persistence/integrity | Restart, reconnect, concurrent transfers/inventory, failed transaction rollback, migration & restore rehearsal |
| G06 Feature acceptance | Every MUST requirement tested end-to-end, negative/edge cases; no placeholder or dead control |
| G07 Security | Threat model, event and permission abuse tests, dependency review, no unresolved critical/high exploitable issue, retest |
| G08 Visual/world | Real client screenshot/route evidence, NUI focus and resolutions, selected assets/collision/streaming; browser evidence labeled separately |
| G09 Performance | Reproducible measurements vs targets, load profile, stated hardware/player count, actual profiler results and remediation |
| G10 Operations | One-command start after prerequisites, clean boot, backup restore, health/monitoring, staging config, rollback plan |
| G11 Handover | Docs, resource register, admin/player/dev guides, measured reports, known issues, costs, feature list and roadmap |
| G12 Public release | Explicit owner authorization, all applicable critical gates PASS, approved platform rules/config, actual deployment smoke test and version |

For each case: ID, requirement(s), test kind, setup/version, steps/command, expected, actual, exit code if relevant, status, evidence path, timestamp, environment, defect and retest. Use real logs and sanitize sensitive fields. Unit tests for deterministic logic, integration with actual selected core and database, browser tests for NUI with fixtures isolated, client E2E and multi-client tests for game behavior, manual tests where automation unsupported. Test crash/restart and repeated calls. Independent review if subagents available; otherwise review diff in separate pass. Do not create model skill benchmark suite (owner excluded it); structural package validation is allowed and not a substitute for server tests.

Use scripts/check_project.py to check state/lock/gate records and report structural errors. It cannot certify implementation or game behavior. Final docs: README/quickstart, architecture/ADRs, gameplay/GDD, configs and dependency licenses, admin/player/developer guides, security/performance reports, backup and incident runbook, migrations/rollback, requirement/test traceability, release status and roadmap. Deliver source and authorized resources; provide reproducible fetch for assets not redistributable. Provide exact commands and paths and blocker resolution steps.

## Release ordering clarification

G12 has two distinct moments: preflight confirms explicit authorization and G01–G11 readiness; deploy only after that. G12 PASS is recorded only after the actual authorized deployment and smoke test. Do not require G12 PASS before the deployment itself. For local-only scope, report G12 NOT_APPLICABLE with reason; do not claim public release. Use check_project.py --release only to check a completed public release record.
