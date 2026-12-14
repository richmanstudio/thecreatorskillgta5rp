# Acceptance matrix

Execute only on owned private test server, using test characters and non-production DB. Record actual client count, hardware, artifacts, DB schema and commit. No fake player/client results. Map these scenarios to the user's requirements; add bespoke scenarios for requested mechanics.

| ID | Scenario | Expected invariant |
|---|---|---|
| A01 | Clean checkout, reviewed dependency install, fresh DB migrate, launch | All required resources start; no missing secrets in repo |
| A02 | Connect actual client, create/select character, spawn, reconnect | Durable identity and state preserved; initial rewards once |
| A03 | Select other account's character | Denied, no side effects |
| A04 | Inventory move, full destination, simultaneous move, item use | Quantity/weight conservation, no duplicate |
| A05 | Job start, legitimate completion, repeated completion, abandon | Reward only once; cleanup |
| A06 | Purchase/transfer valid, insufficient funds, negative, oversized, replay, concurrency | Atomic balance/item changes; no duplicate, no negative |
| A07 | Restart between action and reconnect, DB failure during action | Recovered or rolled back; consistent ledger |
| A08 | Craft/market/business order, cancel, expiry, concurrent purchase | Stock, ownership, payments reconcile |
| A09 | Duty/role check, authorized fine/arrest/MDT, unauthorized query | Permission enforced, audit and review |
| A10 | Death/revive with permitted and unpermitted actor | Valid state transition, inventory policy preserved |
| A11 | Faction territory/fictional robbery/event contention, reconnect | Cooldown and reward invariant, no stale ownership |
| A12 | Buy/store/spawn/transfer vehicle, duplicate request, restart | One ownership and active vehicle, keys consistent |
| A13 | Buy/rent property, unauthorized entry/stash, furniture, restart | Rights and instance isolation, persistence |
| A14 | Two real clients voice/radio/phone switching, disconnect | Intended participants only, cleanup |
| A15 | UI at target resolutions, focus, invalid callback, error/loading | No dead controls, focus returns to game, real response |
| A16 | MLO entrance/exit, dense route, collisions, weather, late join | Assets correct; synchronized world; no unexpected despawn |
| A17 | Admin permissions, unauthorized elevation, report/appeal | Denied elevation, audit trail and state history |
| A18 | Web/bot link, expiry/revocation, invalid token, rate limit | Authorized data only; no secrets or unreviewed exposure |
| A19 | Dependency/secret scan, event payload mutation, unauthorized spam | No exploitable critical/high finding; retest |
| A20 | Measured baseline and representative load, profile/tune/retest | Targets evaluated with actual evidence; limitations recorded |
| A21 | Backup, restore isolated copy, migration and rollback rehearsal | Data invariants verified; documented RPO/RTO |
| A22 | Authorized staging/public deployment smoke test | Correct version, secure configuration, real runtime evidence |

For each selected requirement include successful case, denied case, concurrent case if mutable, restart/disconnect case if persistent, UI case if interactive. Mark unsupported tools BLOCKED, excluded feature NOT_APPLICABLE with explicit reason. Capture sanitized logs, screenshots and measurements; evidence paths relative to .creator. Final acceptance must be auditable by owner.
