# Requirements interview

Read the brief before asking. Consolidate unanswered items into one message, group by topic, give options plus recommended defaults; allow user to delegate decisions. Do not ask for raw passwords or tokens in chat; instruct the owner to supply them locally. Distinguish MUST, SHOULD, OPTIONAL and EXCLUDED; reflect contradictions and assumptions. An affirmative capability is not a requirement for each generated server.

## Interview bank
| Topic | Ask if unspecified |
|---|---|
| Product | Name, locale/languages, fictional setting, player audience, inspirations, distinguishing features, new or existing project, deadline and launch target |
| RP | Hard/medium/light, realism and rules, whitelist/open access, fictional law and government model, moderation philosophy, NPC population, onboarding, progression and retention |
| Platform | Windows/Linux host, local/staging/public target, GTA V Legacy client installed, available Cfx key, existing server resources, preferred ESX/Qbox/QBCore or delegate |
| Capacity | Peak concurrent players, target client hardware/resolution/FPS, connection time, host specs, storage, monthly budget, whether platform slot limits constrain target |
| Character | Appearance, slots, identity, login, spawn, needs, death/revival, documents, licenses, skills, reputation, emotes, voice/radio, phone, messaging, GPS, quests, events, achievements |
| Economy | Currency, starting balance, sinks/sources, wages, tax, loans, transfers, player businesses, inventory, crafting, marketplace, rent, supply chains, inflation, no real-world gambling or cash conversion unless independently reviewed and allowed |
| Factions | Police/sheriff, EMS/fire, government, judiciary/lawyers/prosecution, prisons, fictional military, jobs/ranks, dispatch/MDT, player governance; gangs/mafia, fictional territory and contraband, robberies, conflicts |
| Civilian | Jobs, unique gameplay loops, progression, business ownership, vehicle dealers and service; housing, garages, rental and furniture |
| World | Map regions, MLO/YMAP, traffic, weather, vehicles, textures, fictional brands, permitted assets, graphics target, accessibility |
| UX | References, visual identity, HUD, inventory, phone, interactions, loading, login, target aspect ratios, keyboard/controller, UI language |
| Admin | Staff roles, moderation, reports/appeals, audit, economy controls, configuration, metrics, web admin |
| Ecosystem | Optional website/account/wiki/forum/Discord/Telegram, integrations, privacy region, payments through permitted channels only |
| Delivery | Workspace and repository, external services already available, deployment authorization, test accounts, owner acceptance, backup/rollback requirements |

Defaults when delegated: private local development; current compatible stable free framework with verified docs; fictional Los Santos; medium RP; one character flow and economically meaningful civilian loop; server-authoritative gameplay; modest visual resource budgets; no monetization or public deployment; no external integrations unless requested; minimal personal data; English or user's language. Choose target concurrency within verified free platform allowance unless owner explicitly provides capacity. For ambitious long-lived servers, design staged progression; choose depth based on concept rather than promise hundreds of hours without content.

Produce requirements.md (ID, priority, acceptance, source/assumption), gdd.md, scope.json (included/excluded/deferred), decision log and target metrics. Explicitly exclude Enhanced, custom framework, paid mods and diseases. No new questions unless critical blockers, consent, or contradictions affecting the agreed product.
