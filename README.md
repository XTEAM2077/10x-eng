<div align="center">

<img src="assets/logo.png" width="88" alt="XTeam2077" />

# 10x-eng

**让 AI 少返工。2 个技能 + 1 份 5 条精简 `AGENTS.md`，每条都有实测数据与失效边界。**

[![License: MIT](https://img.shields.io/github/license/XTEAM2077/10x-eng)](LICENSE)
[![Claude Code](https://img.shields.io/badge/Claude_Code-ready-D97757?logo=anthropic&logoColor=white)](#安装)
[![Cursor](https://img.shields.io/badge/Cursor-ready-000000?logo=cursor&logoColor=white)](#安装)
[![Codex](https://img.shields.io/badge/Codex-ready-412991)](#安装)
[![Bilibili](https://img.shields.io/badge/B站-10倍工程师计划-00A1D6?logo=bilibili&logoColor=white)](https://space.bilibili.com/345067261/lists/9732078?type=season)

**简体中文** · [English](README.en.md)

</div>

## 解决什么

| 真实翻车 | 对应解法 | 配套视频 |
| --- | --- | --- |
| AI 猜错需求，闷头改烂几百行 | [`clarify`](skills/clarify/SKILL.md)：先查代码，再一次只问 1 道选择题并给推荐理由（仅 7 类高危改动触发，小改直接放行） | [为什么别写小作文，反而让它出选择题？](https://www.bilibili.com/video/BV1V2kYzuEgw) |
| 同一个坑明天换窗口照样踩 | [`extract`](skills/extract/SKILL.md)：按 `架构 > 类型 > lint > 测试 > 文档`，把防呆沉淀到最窄的一层 | 制作中 |
| 规则越写越长，AI 越跑越慢 | [`AGENTS.md`](templates/AGENTS.md)：5 条核心规则（≤ 1,000 字）。单测照样全过，快 61%，Token 省 70%（[实测记录](conclusions/01-agents-md-slimming.md)） | [拆透 Agent 四层权力](https://www.bilibili.com/video/BV1v2kZzLEji) |

## 安装

方式一（命令行一键装）：

```bash
npx skills add XTEAM2077/10x-eng
```

方式二（直接对 Claude Code / Codex / Cursor 说）：

```text
帮我安装这个仓库里的 skills：https://github.com/XTEAM2077/10x-eng
```

<details>
<summary>手动复制安装</summary>

把 [`templates/AGENTS.md`](templates/AGENTS.md) 复制到项目根目录，`skills/*` 复制到 `.agents/skills/`（Cursor、Codex）或 `.claude/skills/`（Claude Code）。

</details>

## 30 秒试跑

装完后，在你的项目里随便提一个改接口或改表的模糊需求，比如：

```text
用 clarify 帮我给用户表加个状态字段并改下对应接口
```

正常生效时，AI **不会直接改代码**，而是先读完相关文件，只丢给你 **1 道带推荐和理由的编号选择题**；你回个数字，它才继续推进。

## 更多

[实测结论库](conclusions/) · [发布前脱敏扫描](scripts/check_public_safety.py) · [10 倍工程师方法框架](docs/10倍工程师方法框架.md) · [B 站主页 @XTeam2077](https://space.bilibili.com/345067261) · MIT
