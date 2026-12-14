# Feature implementation playbook

Apply only selected features. Every resource ships a real manifest, versioned data model, adapter contract, server validation, client/UI workflow, locale/config, failure and restart behavior, acceptance and evidence. Use actual framework API calls verified in pinned source; these contracts are logical requirements, not invented framework exports.

## Common contract
Each action has actor from authoritative server context, durable character ID, requested operation and bounded payload. Resolve permissions, target entity, proximity/state, prices/rewards and inventory from trusted server data. Return structured success/failure, audit sensitive transitions, update UI only after committed result. Deduplicate operation IDs scoped to actor/action; handle disconnect, resource restart and race conditions. Use one canonical ledger/inventory/identity. For cross-resource operations lacking atomic APIs, use documented transaction or durable compensating workflow with reconciliation; don't pretend two unrelated exports are atomic. Schema names are illustrative; integrate actual upstream tables without duplicating them.

## Character and interaction
Identity: connection -> account resolution -> whitelist if selected -> character list/create -> appearance -> spawn -> ready -> save/disconnect. Validate ownership on selection, reserved slots/unique IDs, names and appearance ranges, initial grants exactly once, reconnect and restart. Preserve persistent IDs independent of ephemeral source. Use framework character/spawn system where compatible. Needs tick server-side with bounded decay; save on meaningful changes; revive only permitted role/state, prevent duplication on death. No disease simulation. Skills/reputation use server-authorized gains, caps and thresholds. Documents/license records carry issuer, subject, status, validity and revocation; verify permission at use. Emotes/animations validate eligible asset and cleanup on interruption.

Inventory: slot or weight rules, server-known item metadata, stack constraints, durable container ownership; transfer/drop/use/craft with validation, ordered locking or atomic supported operations and idempotent retries. Stash access from role/property/vehicle ownership; don't accept arbitrary stash ID. Test full inventory, simultaneous transfers, invalid metadata, disconnected actors, rollback. UI uses authoritative snapshot and reconciles failures.

Phone/voice/radio: one provider; connection state, channel/participant authorization, mute/disconnect/reconnect; phone contact/message/call IDs, pagination, rate and spam limits, safe text, private thread access, notification delivery, GPS coordinates from authorized target; no secret tokens client-side. Test two actual clients, overlapping channels, blocked user, resource restart.

## Economy and businesses
Use framework ledger APIs and one authoritative balance source. Server determines unit price, tax, inventory stock and destination. Model purchase as quote/version -> validate -> atomic debit + item/ownership grant (or durable compensation) -> receipt -> audit. Money transfers: actor authorization, positive integer minor units, sufficient funds, single transaction or supported invariant-preserving implementation; no arbitrary client amounts beyond intended transfer field. Loans: caps, schedule, repayments, default policy, no real-world lending. Wages and rewards computed from verified progress; business role permissions separate owner/staff, inventory stock and supplier orders, price bounds, tax/sinks and audits. Marketplace escrow or reservation, concurrent buy, cancel and expiry, fee policy and duplicate protection. Production input/output from recipe config, inventory capacity, time/progress and cancel. Dynamic price updates with bounded frequency and supply/demand limits; simulate first. Prevent money creation outside defined sources and document all sinks.

## Jobs and progression
Shared job definition: role/eligibility, state machine, start location, tasks, allowed entities, route/zone, verification, reward curve, progression, cooldown, abandon/reconnect cleanup, manager permission. Give distinct loops:
- Taxi/bus: passenger/route, legitimate stops, fare and completion; don't award merely for entering a marker.
- Trucking/courier: verified cargo pickup, destination delivery, condition/time, cancellation.
- Fishing/farming/mining/factory: bounded resource nodes, tools, stock/regrowth, skill gates, processing chain.
- Mechanic: customer request, inspection, authorized parts/labor, quote/payment, vehicle state.
- Construction/security: tasks or patrol zones, event validation, team/cooperation where appropriate.
- Restaurants/dealers: stock/menu, order/quote, staff permissions, payment, receipt, vehicle ownership.
Admin-defined jobs use a validated config schema and approved task types, never executable arbitrary code. Track progress server-side; reject repeat reward, teleport-like impossible progress and stale session.

## Government and factions
Define organization, membership, grade, duty status, capabilities and audit. Police/sheriff dispatch -> incident -> assignment -> interaction -> case -> disposition; verify permitted duty role, subject, context, reason and evidence. MDT search scopes and audit; wanted/fine/arrest records have issuer/time/status and appeal/reversal; prison timer server-owned and persistent; no unbounded client jail action. EMS/fire: dispatch, scene, service, transport/revival state and payment; avoid contradictory death/revive states. Government, courts, attorneys/prosecution, military: fictional laws, cases/hearings, rulings, delegated roles and review; no real legal authority. Electronic documents have version, issuer and access scope. Test rank escalation, unauthorized queries, dismissal/revocation and reconnect.

## Fictional criminal gameplay
Organization membership, hierarchy and permissions; territory state transitions with cooldowns, disputes and balancing, map visibility and anti-grief rules. Robbery, fictional contraband, prohibited-substance and black-market tasks: purely fictional mechanics, configured objectives, risk/reward, server-owned eligibility and timers, no real-world instructions; atomic rewards and police alert if concept calls for it. Vehicle theft uses game-specific state and approved mechanics; no external lock bypass. Test repeat reward, contested objective, disconnect, law enforcement balance and exploit paths.

## Transport
Persistent vehicle ID, plate uniqueness, owner/authorized users, location/garage, state, fuel/damage, insurance and tuning. Purchase transaction grants exactly one ownership record; spawn reserves one active instance, handles failure/disconnect/restart, prevents duplicate sale/spawn; store verifies vehicle identity and authorization; transfer changes owner/keys atomically or reconciles. Service/tuning validate eligible parts and state, charge only on successful committed work; dealership stock/price authoritative. Verify player-owned entity cleanup and streaming budget; use supported OneSync ownership/state patterns.

## Property
Property record, unit/interior, owner/tenant, access roles, rent schedule, storage and furnishings. Purchase/lease validates availability and transfers rights; entry checks authorization and correct instance/routing; exit/reset cleans state. Furniture placement validates allowed models/positions/limits and persistence; stash restricted to current authorized users; eviction/expiry defines safe item recovery. Test simultaneous purchase, unauthorized entry/stash, reconnect and restart, rent failure and furniture reload.

## Content and world
Quest/event state machine with prerequisites, current objective, cooldown, grant record, replay protection; achievements based on verified actions. Time/weather synchronized from one authority; handle late join and restart. NPC density and routing changes must not delete player-owned entities. See world.md for maps and visual QA.

## Administration and external ecosystem
In-game and web panels share scoped service permissions, separate sessions, audit, pagination, safe moderation text; actions have reason and target, confirm high impact, prevent self-escalation. Reports/appeals include status/assignee/history; ban duration/reason and review. Configuration validated and versioned, change audit and rollback, no arbitrary execution. Website/account/wiki/forum/applications are optional; actual authentication/linking/revocation, documented CORS/CSRF, rate limits, privacy/retention. Bot integrations use official APIs and scoped tokens; only approved channels/data. No real payment integration unless platform terms and owner authorization permit; no paid mod acquisition.

## Acceptance artifact per module
Write requirement IDs, dependencies/revisions, data owner/schema migration, state transitions, server events/exports and UI contract, permissions, operational config, negative tests, client test, rollback, actual evidence. Never mark complete from resource existence alone. For unsupported integrations, build original legal feature if possible, otherwise report blocker instead of faking a button or data.
