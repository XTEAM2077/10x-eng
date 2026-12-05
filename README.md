# 10 倍工程师计划（10x-eng）

一套精简的 AI 编程工作流规则，帮 Cursor、Claude Code、Codex 在动手前对齐边界、事后沉淀经验。

## 核心内容

- [`templates/AGENTS.md`](templates/AGENTS.md) — 全局核心铁律模板（严控 ≤ 10 条、≤ 1,000 字）
- [`skills/clarify/SKILL.md`](skills/clarify/SKILL.md) — 动手前澄清技能：一次只问 1 题、给选项和推荐理由、反问 3 个盲区
- [`skills/extract/SKILL.md`](skills/extract/SKILL.md) — 踩坑沉淀技能：按架构 > 类型 > lint > 测试 > 文档归位
- [`docs/10倍工程师方法框架.md`](docs/10倍工程师方法框架.md) — 完整四层方法骨架
- [`conclusions/01-agents-md-slimming.md`](conclusions/01-agents-md-slimming.md) — 实测结论：为什么规则越多 AI 越笨
- [`scripts/check_public_safety.py`](scripts/check_public_safety.py) — 开源/发文前脱敏检查脚本

## 怎么用

按你用的工具把对应文件复制到项目根目录即可：

- **Cursor / Codex**：复制 `templates/AGENTS.md` 到 `./AGENTS.md`，复制 `skills/*` 到 `.agents/skills/`
- **Claude Code**：复制 `templates/AGENTS.md` 到 `./AGENTS.md`，复制 `skills/*` 到 `.claude/skills/`

想跨项目全局生效，把技能放到 `~/.agents/skills/` 或 `~/.claude/skills/`。

## 协议

MIT
