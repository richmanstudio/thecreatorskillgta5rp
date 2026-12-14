# Delivery lifecycle and continuity

Keep working state under .creator/ in the generated project. Initialize using the supplied script; do not overwrite existing state. Record nonsecret requirements, sources, resource locks, decisions, tasks, gates and evidence. Use relative paths; redact logs. Store credentials outside version control. Existing project policy takes precedence for branch, deployment and permissions.

| Phase | Required exit evidence |
|---|---|
| P0 Discovery | Workspace inspection, access/capability matrix, existing baseline, interview or documented assumptions |
| P1 Research/design | Current official references, framework decision, license review, resource plan, GDD, design tokens, requirements and task DAG |
| P2 Bootstrap | Pinned artifact/core/deps, local config, database, first boot logs, no unexpected public bind |
| P3 Vertical slice | Account/character/spawn, earn/spend and persistence verified with available client/runtime |
| P4 Gameplay | Each selected module has migration, resource contract, UI/permissions, tests, integration with economy/state |
| P5 World and UI | Approved assets, coherent NUI, visual captures, conflicts and streaming checked |
| P6 Security/operations | Threat model, attack-resistance tests, backup/restore, admin permissions, monitoring, profiling |
| P7 Acceptance | Traceable gates with commands and evidence, clean install rehearsal, docs, remaining limitations |
| P8 Release | Owner consent, protected configuration, rollback plan, applicable gates pass, release evidence |

Tasks carry ID, requirement IDs, dependencies, owner, status, changed paths, verification and evidence. Use pending/in_progress/blocked/done; never mark done just because code exists. Do not skip a failed gate. Run independent tasks while blocked. Prefer thin vertical slices; review each diff and rerun affected tests. Reconcile integration conflicts, do not have agents edit same shared files concurrently. Subagents receive scoped worktree/path ownership, interfaces, requirements, license policy and test expectations. Review all returned code; orchestrator owns final integration.

Checkpoint after each significant change: update tasks, gates, sources, next action, branch and commit hash (if authorized), commands and blockers. On resume, inspect actual git state and logs, compare checkpoint, revalidate stale assumptions and continue incomplete work. Never rely on a purported background task. Limit repeated failed approaches: after two identical failures inspect root cause, change strategy or mark blocked and continue.

Existing server: inventory configuration/resources/schema/data, create a private backup, establish baseline tests, preserve custom data and existing features, use additive migrations and feature flags, avoid destructive upgrade or resetting live state. Greenfield: separate third-party pinned resources from original modules; do not vend game binaries.
