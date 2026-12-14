# The Creator Skill — GTA V RP 1.0.0

[Русская инструкция](README.ru.md) · [Changelog](CHANGELOG.md)

A reusable Agent Skill for Codex that builds, extends and verifies FiveM GTA V Legacy roleplay servers from a user brief. Uses an existing ESX Legacy, Qbox or verified QBCore framework; free, legally usable resources only. Not a prebuilt server or an official Rockstar/Cfx/OpenAI product.

## Install

Clone this repository into a temporary directory, review the skill, run `python install.py /path/to/target-project` (Python 3.10+) or manually copy `skills/gta-v-rp-server-architect/` into a skill directory supported by your Codex version (for example the target project's `.agents/skills/`). See [Codex skills](https://developers.openai.com/codex/skills) for current discovery rules. Open the target project in Codex Desktop, CLI or IDE; select the skill explicitly if supported.

## Use

`$gta-v-rp-server-architect Создай полноценный GTA V RP сервер. Сначала собери требования, затем самостоятельно выполни весь согласованный проект, тестирование и подготовку к запуску.`

The skill gathers requirements in a consolidated interview, researches upstream documentation, chooses one framework, acquires approved free resources, integrates and implements features, validates the running server and reports verified results. It can resume interrupted runs from project-local state. All requested features are conditional, not mandatory for every server.

## Prerequisites and limits

A supported coding-agent environment with workspace write access, terminal and network access; an authorized GTA V Legacy/FiveM installation for interactive acceptance; Cfx license key and other credentials provided by the owner through private local configuration. Free resources do not mean hosting or platform capacity is free. No paid resources, piracy or custom core. Never commit secrets, game binaries or third-party assets without redistribution permission. No automatic public deployment without authorization. Actual outcomes depend on available tools, access and runtime verification.

## Package

See `skills/gta-v-rp-server-architect/SKILL.md` and its references, scripts and templates. Original skill licensing is pending repository-owner selection; upstream resources retain their own licenses.

## Package checks

Run `python verify_package.py` from the repository root. This checks package structure, local links, Python syntax and helper smoke tests; it is not a model benchmark or in-game certification.
