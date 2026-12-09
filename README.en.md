<div align="center">

<img src="assets/logo.png" width="88" alt="XTeam2077" />

# 10x-eng

**Fewer AI rewrites. Two agent skills and a 5-rule lean `AGENTS.md`, each backed by measured results.**

[![License: MIT](https://img.shields.io/github/license/XTEAM2077/10x-eng)](LICENSE)
[![Claude Code](https://img.shields.io/badge/Claude_Code-ready-D97757?logo=anthropic&logoColor=white)](#install)
[![Cursor](https://img.shields.io/badge/Cursor-ready-000000?logo=cursor&logoColor=white)](#install)
[![Codex](https://img.shields.io/badge/Codex-ready-412991)](#install)
[![Bilibili](https://img.shields.io/badge/Bilibili-10x_Eng_Series-00A1D6?logo=bilibili&logoColor=white)](https://space.bilibili.com/345067261/lists/9732078?type=season)

[简体中文](README.md) · **English**

</div>

## What it fixes

| Real failure mode | Fix | Video (Chinese) |
| --- | --- | --- |
| Agent rewrites 300 lines on a wrong guess | [`clarify`](skills/clarify/SKILL.md): reads the code first, then asks one numbered question at a time with a recommendation (fires only on 7 risky change types; small edits pass straight through) | [Why multiple choice beats long prompts](https://www.bilibili.com/video/BV1V2kYzuEgw) |
| Agent hits the same bug in the next session | [`extract`](skills/extract/SKILL.md): moves each lesson to the narrowest guard (`architecture > types > lint > tests > docs`) | Coming soon |
| More rules make the agent slower | [`AGENTS.md`](templates/AGENTS.md): 5 core rules (≤ 1,000 chars). Same tests passed, 61% faster, 70% fewer tokens ([benchmark](conclusions/01-agents-md-slimming.md)) | [4 layers of Agent authority](https://www.bilibili.com/video/BV1v2kZzLEji) |

> Skill files are currently written in Chinese.

## Install

Option 1 (CLI):

```bash
npx skills add XTEAM2077/10x-eng
```

Option 2 (tell Claude Code / Codex / Cursor directly):

```text
Install the skills from this repo: https://github.com/XTEAM2077/10x-eng
```

<details>
<summary>Manual install</summary>

Copy [`templates/AGENTS.md`](templates/AGENTS.md) to your repo root, and `skills/*` to `.agents/skills/` (Cursor, Codex) or `.claude/skills/` (Claude Code).

</details>

## 30-second test

After installing, give your agent a vague risky task in your repo:

```text
Use clarify to add a status column to the users table and update the API.
```

When working properly, the agent **will not edit code yet**—it reads the relevant files first and returns **1 numbered question with a recommendation and reason**.

## More

[Benchmarks](conclusions/) · [Pre-publish secret scan](scripts/check_public_safety.py) · [Method](docs/10倍工程师方法框架.md) · [Bilibili @XTeam2077](https://space.bilibili.com/345067261) · MIT
