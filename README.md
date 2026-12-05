# 10x-eng

面向 Cursor、Claude Code、Codex 的精简 AI 编程规则与 Agent Skills。把人的稀缺注意力留在「选对问题、看清边界」上，少返工、不写小作文。

## 快速安装

一行命令安装全部 Skills（兼容 Cursor、Claude Code、Codex 等主流工具）：

```bash
npx skills add XTEAM2077/10x-eng
```

只装单个技能或全局安装：

```bash
npx skills add XTEAM2077/10x-eng --skill clarify
npx skills add XTEAM2077/10x-eng --global
```

<details>
<summary>手动安装（含 AGENTS.md 全局模板）</summary>

1. 复制 `templates/AGENTS.md` 到你的项目根目录 `./AGENTS.md`，按需填 3 行项目常用命令与入口。
2. 将 `skills/clarify`、`skills/extract` 复制到对应工具的技能目录：
   - Cursor / Codex：`.agents/skills/`（全局 `~/.agents/skills/`）
   - Claude Code：`.claude/skills/`（全局 `~/.claude/skills/`）

</details>

## 装完怎么用

1. **动手前对齐（`/clarify` 或 `$clarify`）**：涉及业务、架构、接口、库表、核心配置或不可逆操作时，AI 先自查代码事实，再**一次只问 1 题**并给出编号选项与推荐理由；动手前再列出「你可能没想到的 3 点」并指到具体文件与代码行。
2. **踩坑后沉淀（`/extract` 或 `$extract`）**：按 `架构 > 类型 > lint > 测试 > 文档` 把经验落到最窄层级，避免同类坑踩第二次，同时防止规则文件膨胀。

## 仓库内容

- [`skills/clarify/SKILL.md`](skills/clarify/SKILL.md) — 动手前澄清边界与盲区的对话规则技能
- [`skills/extract/SKILL.md`](skills/extract/SKILL.md) — 复盘沉淀与 `AGENTS.md` 防膨胀技能
- [`templates/AGENTS.md`](templates/AGENTS.md) — 严控 ≤ 10 条、≤ 1,000 字的常驻指令模板
- [`docs/10倍工程师方法框架.md`](docs/10倍工程师方法框架.md) — 四层方法骨架（单件事 → 多件事 → 跨时间 → 跨人）
- [`conclusions/01-agents-md-slimming.md`](conclusions/01-agents-md-slimming.md) — 实测结论：为什么规则越多 AI 越笨
- [`scripts/check_public_safety.py`](scripts/check_public_safety.py) — 开源与发文前脱敏检查脚本

## 设计原则

- **注意力是瓶颈**：能查代码确认的不问人，需要人拍板的一律给选项与推荐理由。
- **硬约束先于软文档**：能用架构、类型、lint、测试拦住的，绝不写进提示词占上下文。
- **规则宁缺毋滥**：全局 `AGENTS.md` 严控 ≤ 10 条、≤ 1,000 字，局部规范按需加载。

## License

MIT
