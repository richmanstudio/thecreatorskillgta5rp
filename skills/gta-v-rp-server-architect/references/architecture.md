# Framework and resource architecture

Select exactly one core after checking upstream support and project fit. Score license, Legacy compatibility, current maintenance/security, requested features, dependencies, migration cost, docs, performance and free ecosystem. Use ESX Legacy for compatible ESX requirements, Qbox for suitable modern QB-style projects, QBCore for explicit compatibility or verified existing servers; verify current state rather than treating historical docs as guarantees. If a requested core is unsafe/unavailable, document and propose a compatible supported choice. No bespoke standalone framework. Avoid mixing cores, inventories, voice providers, character managers or money ledgers.

Use official version-specific install/txAdmin recipe when suitable; inspect every recipe action before executing. Pin artifact, core, runtime, database, game build, frontend dependencies and resource versions. Do not assume compatibility bridge covers all APIs. Confirm actual exports/events/schema by reading pinned source. Database typically MariaDB/MySQL with the core's supported driver; PostgreSQL only for independently compatible ancillary systems, not by forcing unsupported adapters.

## Modular architecture
Each domain is a resource with explicit dependencies, manifest, config, server/client/shared boundaries, documented exports/events, persistence, tests and ownership. Domain logic calls a thin framework adapter; adapters map the selected core's identity, character, jobs, inventory and money APIs rather than recreating them. Keep authoritative data in one source. No duplicated character IDs, balances or job tables. Implement migrations in dependency order. Use namespaces for events and stable resource names. No edits to vendor code unless needed; record minimal patches and update implications.

Suggested generated project (adapt to real framework):
- server-data/resources/[vendor] for approved dependencies and framework resources.
- server-data/resources/[project]/rp-* for original gameplay, adapters, UI, administration.
- migrations/, config/, tests/, docs/, .creator/, scripts/; private server config ignored by git.
- NUI sources and compiled dist within appropriate resource; build explicitly and include manifest file entries. Prefer Lua gameplay when framework APIs require it, TS/JS NUI and typed services where suitable, C# only if justified and supported. No language diversity for its own sake.

For every resource define: requirement IDs, dependency/version, load order, server-owned entities, inputs/outputs, events and exports, permission policy, invariants, migrations, failure/retry behavior, observability and acceptance. fxmanifest.lua uses actual supported fx_version/game, scripts and UI declarations; validate dependency graph and asset paths. server.cfg ensures foundational deps before consumers. OneSync/state bags/routing buckets only as appropriate and documented; never treat client replicas as authority.

Identity and persistence: separate connection/source ID from durable character/account IDs; handle disconnect/reconnect, resource restart and concurrent sessions. Use transactions, idempotency keys and row-level invariants for transfers or purchases. Migrate via controlled versioning and backup. Expose framework-specific APIs only through adapter where practical. Create architecture.md, ADRs, dependency diagram and contracts in project docs.
