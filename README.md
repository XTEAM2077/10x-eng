# 10 倍工程师起步包（最小版）

围绕**「提升单位注意力的产出」**，把日常 AI 编程里最立竿见影的 3 件套整理成可直接复制使用的通用模板（完整四层方法框架见 [`docs/10倍工程师方法框架.md`](docs/10倍工程师方法框架.md)）。

```text
AGENTS.md（常驻底线）→ clarify（动手前选对问题）→ 执行与验证 → extract（事后沉淀复利）
```

## 包含内容

| 文件 | 解决什么问题 | 核心约束 |
|---|---|---|
| [`templates/AGENTS.md`](templates/AGENTS.md) | 规则越写越长，AI 顾此失彼 | 严控 **≤ 10 条、≤ 1,000 字**，只放高频铁律与入口指针 |
| [`skills/clarify/SKILL.md`](skills/clarify/SKILL.md) | AI 没听懂就开干，写错返工 | 七类先审边界 + 逐题选择题 + 反问 3 个盲区 + 代码行级影响面 |
| [`skills/extract/SKILL.md`](skills/extract/SKILL.md) | 同一个坑 AI 反复踩，规则越堆越乱 | `架构 > 类型 > lint > 测试 > 文档` 五层沉淀 + 进一出一瘦身护栏 |
| [`scripts/check_public_safety.py`](scripts/check_public_safety.py) | 开源或公开文章意外带出本机路径/内网/密钥 | 发布前确定性硬门禁，支持 `--staged` 与本机私有 `--deny-file` |

## 快速安装（三端通用）

把 `templates/AGENTS.md` 和 `skills/` 复制到目标项目对应位置即可生效：

| 工具 | 全局指令文件 | 项目 Skill 目录 | 手动触发方式 |
|---|---|---|---|
| **Cursor** | `./AGENTS.md` | `.agents/skills/`（或 `.cursor/skills/`） | `/clarify`、`/extract` |
| **Claude Code** | `./AGENTS.md`（无 `CLAUDE.md` 时新版原生读取；已有 `CLAUDE.md` 可用 `@AGENTS.md` 引入） | `.claude/skills/` | `/clarify`、`/extract` |
| **Codex** | `./AGENTS.md` | `.agents/skills/` | `$clarify`、`$extract` 或 `/skills` |

### 一键复制到你的项目

在你的目标项目根目录运行（把 `<PATH_TO_STARTER>` 换成本目录路径）：

```bash
# 1. 全局指令（Cursor / Codex / Claude Code 通用）
cp <PATH_TO_STARTER>/templates/AGENTS.md ./AGENTS.md

# 2. 技能：Cursor & Codex 放 .agents/skills/
mkdir -p .agents/skills
cp -r <PATH_TO_STARTER>/skills/clarify <PATH_TO_STARTER>/skills/extract .agents/skills/

# 3. 技能：如果你用 Claude Code，复制到 .claude/skills/
mkdir -p .claude/skills
cp -r <PATH_TO_STARTER>/skills/clarify <PATH_TO_STARTER>/skills/extract .claude/skills/
```

如果想跨所有项目全局生效，把技能目录换成 `~/.agents/skills/`（Cursor / Codex）或 `~/.claude/skills/`（Claude Code）。

## 上手 3 步

1. **填 3 行项目入口**：打开复制后的 `AGENTS.md`，补上你项目的常用命令与核心模块入口（只写去哪查，别把目录树抄进去）。
2. **碰关键边界先跑 `clarify`**：涉及业务逻辑、架构、接口、库表、核心配置或不可逆操作前，先用选择题把边界和盲区对齐，再让 AI 一次跑完。
3. **踩坑复盘跑 `extract`**：先看能不能用代码、类型、lint、测试永久拦住；必须留文档的再按影响范围放进 `AGENTS.md`、路径条件规则或 Skill。

## 当前状态

当前为**最小起步版**，只收录最核心的 3 件套。后续会随「10 倍工程师计划」陆续补齐对比验证脚本、开源复现结论库与更多工程技能。
