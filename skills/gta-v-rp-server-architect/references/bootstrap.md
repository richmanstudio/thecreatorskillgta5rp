# Framework bootstrap and migration

## Source and platform decisions
Verify Cfx setup and artifact documentation, supported Legacy game build, license/slot rules, framework docs and pinned recipe, dependencies and security status. Cfx txAdmin is bundled in FXServer. Qbox documentation describes QBCore as deprecated and its txAdmin recipe removed; do not assume QBCore is a greenfield default. Treat QBCore as a conditional legacy compatibility choice after checking actual repository, maintenance, patches and installability. Qbox targets MariaDB, not MySQL/XAMPP; verify the current minimum. ESX uses its version-specific installation path. Do not invent compatibility across inventory, core, DB or voice versions.

Sources to refresh:
- https://docs.fivem.net/docs/server-manual/setting-up-a-server-txadmin/
- https://docs.fivem.net/docs/server-manual/setting-up-a-server-vanilla/
- https://docs.fivem.net/docs/resources/txAdmin/
- https://docs.qbox.re/installation
- https://docs.qbox.re/migrating
- https://docs.esx-framework.org/en
- https://docs.qbcore.org/

## Bootstrap sequence
1. Run doctor.py, inspect existing repo/AGENTS.md and installed FXServer/GTA client. Record capability matrix. Determine OS, host resources, disk, free ports and private networking. Do not install games or obtain keys from unauthorized sources. Use owner's licensed client and own Cfx key.
2. Select official supported artifact channel and immutable build. Inspect canonical download/archive; verify published checksums if available, record observed digest and provenance. Use trusted OS archiver for 7z/tar; inspect contents and extraction path first; use inspect_archive.py for ZIP only. Never fetch unsigned executables from unofficial mirrors.
3. Install MariaDB or verified supported DB in private isolated environment; create per-environment database/account with minimal schema/runtime grants, no root application credential. Store private config outside tracked files. Use strong generated secrets locally; never send them to logs or chat. Back up existing DB first.
4. Fetch pinned framework recipe and inspect every action, repository/revision, archive, SQL statement, file overwrite, command and remote dependency. Use txAdmin recipe where safe; otherwise materialize a reviewed equivalent and record differences. Do not use the txAdmin web GUI unless available and authorized; provide the exact manual steps if required.
5. ESX: select es_extended and official compatible resources; inspect imports, xPlayer/account/inventory APIs and character model; choose one inventory and identity flow; apply ESX schema in documented order. Qbox: qbx_core, documented ox dependencies and Qbox recipe schema, configure ox_inventory items and group/job model. QBCore: qb-core, compatible versioned resources; inspect bridge assumptions and schema. Do not mix framework-native and external components that own same state.
6. Generate private config from actual recipe, not an imaginary universal server.cfg. Ensure framework dependencies before consumers and no duplicate core. Keep license key/connection string private; verify local bind and no unintended public listings/exposed DB or admin. Set game build/OneSync only as verified and required. Configure txAdmin permissions separately.
7. Boot with documented launcher (Windows FXServer.exe, Linux artifact run.sh or txAdmin profile). Capture exit codes/logs, test local info endpoint with probe_server.py, verify every required resource started via real console logs/status. A listening HTTP endpoint is not proof of readiness. Fix missing artifacts, manifests, DB credentials, missing schema and resource dependencies first.
8. With real client, connect using local address through supported FiveM UI, select character, spawn, reconnect, complete vertical slice. If no client access, mark G04/G08/G09 blocked as applicable and provide precise owner test steps. Do not fabricate client sessions.

## Existing server migration
Inventory actual resources, file hashes, cfg includes, manifests, DB tables and migrations, vendor customizations, player-owned items/assets, admin access and integrations. Save private backup and verify restore to separate database; never write a live migration without approval. Use pinned old/new versions and compatibility matrix. For QB to Qbox, follow current official migration docs, especially item conversion and group/job changes; do not import legacy SQL blindly over new tables. Compare row counts, ownership, balances, items, vehicles, character IDs and login on restored copy; reconcile anomalies before cutover. Use feature flags/maintenance mode, rehearse rollback with restored copy, obtain explicit consent. Preserve data and user modifications.

## Fault isolation
Process exits: inspect artifact/OS runtime, paths and logs. DB unavailable: check private host/port, actual driver, URI encoding, grants, schema and migration logs; never print connection string. Missing dependency: compare lock and manifest; fetch approved revision, not random fork. Duplicate core/inventory: choose one and migrate explicitly. NUI blank: build dist, manifest paths and browser console, then focus/callbacks. Client cannot connect: confirm supported client build, private endpoint, correct Cfx key, allowed firewall settings and OneSync configuration; do not disable platform protections.
