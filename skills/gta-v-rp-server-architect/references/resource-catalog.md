# Candidate discovery catalog (not an approved lockfile)

Do not automatically download these. At run time verify ownership, maintenance, exact release/commit, license for every file, dependencies, security and performance. A free listing may lack commercial or redistribution rights. If official upstream has moved, follow documented maintainer migration; reject unverifiable forks. Use framework-native resources first where sufficient.

| Domain | Starting candidates / discovery |
|---|---|
| Core | https://github.com/esx-framework/esx_core ; https://github.com/Qbox-project/qbx_core ; https://github.com/qbcore-framework/qb-core (conditional legacy) |
| Platform base | https://github.com/citizenfx/cfx-server-data ; official Cfx artifacts/txAdmin |
| Database / library / interaction / inventory | oxmysql, ox_lib, ox_target, ox_inventory; confirm current maintained upstream or documented fork through framework docs, don't assume all ox versions compatible |
| Voice | https://github.com/AvarianKnight/pma-voice ; selected framework-supported voice and radio |
| Jobs / character / vehicles / property | Official ESX addons, Qbox project repos and recipes, verified QB resources for legacy |
| World | Official Cfx releases forum, original authors' public GitHub releases, licensed map/MLO/YMAP/vehicle resources; reject branded or ripped assets without rights |
| UI / media | Framework NUI sources, original SVGs, properly licensed fonts and media; check npm license and transitive dependencies |
| Admin / security | Bundled txAdmin, server ACE/ACL, framework-supported free audited resources; own invariant checks over opaque anti-cheat |
| External | Official Discord/Telegram APIs and free libraries where requested; separate integration credentials and scopes |

Useful documentation: https://forum.cfx.re/ ; https://docs.fivem.net/docs/developers/server-security/ ; https://docs.qbox.re/migrating/resources ; https://docs.qbox.re/migrating/converting-resources ; https://docs.esx-framework.org/en/esx_core/es_extended/server/xplayer ; https://docs.fivem.net/docs/scripting-reference/resource-manifest/

## Decision record
For each feature list at least two feasible approaches where available (native, third-party, original). Hard gates first: free, legitimate license, supported Legacy/framework, no unexplained binary/code, dependency feasibility. Then score functionality 0–5, maintainability 0–5, security 0–5, performance evidence 0–5, UI fit 0–5, integration cost 0–5 (higher is better). Explain evidence, unknowns, rejected alternatives and selected revision. No numerical score may override a failed hard gate.

Import order: quarantine > license/source review > checksum/pin > dependency graph > static scan > private sandbox startup > negative and functional tests > performance comparison > approved integration. Do not expose secrets to unreviewed install scripts. No resource is approved simply because it is listed here.
