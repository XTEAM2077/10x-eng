#!/usr/bin/env python3
"""发布前脱敏安全扫描脚本。

用于在开源推送或公开文章发布前做确定性硬门禁，防止本机路径、内网地址、
常见密钥或私有黑名单关键词意外泄露到公网。
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path
import re
import subprocess
import sys


# 常见敏感信息内置规则；拆出词典方便独立维护且避免误匹配脚本自身源码。
BUILTIN_RULES: list[tuple[str, re.Pattern[str]]] = [
    (
        "local_abs_path",
        re.compile(
            r"(?:(?<![A-Za-z0-9_])/(?:home|Users)/[A-Za-z0-9._-]+/"
            r"|[A-Za-z]:\\(?:Users|Documents|Work)\\"
            r"|(?<![A-Za-z0-9_])/mnt/[a-z]/)",
        ),
    ),
    (
        "private_ipv4",
        re.compile(
            r"\b(?:"
            r"10\.(?:\d{1,3}\.){2}\d{1,3}"
            r"|192\.168\.\d{1,3}\.\d{1,3}"
            r"|172\.(?:1[6-9]|2\d|3[01])\.\d{1,3}\.\d{1,3}"
            r"|100\.(?:6[4-9]|[7-9]\d|1[01]\d|12[0-7])\.\d{1,3}\.\d{1,3}"
            r")\b",
        ),
    ),
    (
        "intranet_domain",
        re.compile(
            r"\b[a-zA-Z0-9-]+(?:\.[a-zA-Z0-9-]+)*\.(?:internal|corp|lan|intranet|home\.arpa)\b",
            re.IGNORECASE,
        ),
    ),
    (
        "secret_token",
        re.compile(
            r"(?:"
            r"\b(?:gh[pousr]_[A-Za-z0-9_]{20,}|github_pat_[A-Za-z0-9_]{20,})\b"
            r"|\bsk-(?:proj-|live-|ant-)?[A-Za-z0-9_-]{20,}\b"
            r"|\bAKIA[0-9A-Z]{16}\b"
            r"|-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----"
            r"|\bBearer\s+[A-Za-z0-9._-]{24,}\b"
            r")",
        ),
    ),
]

# 仅排除纯二进制或版本库元数据目录，避免在二进制流里产生无意义误报。
SKIP_DIRS = {".git", "__pycache__", "node_modules", ".venv", "venv"}
BINARY_EXTS = {
    ".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".pdf",
    ".mp4", ".mp3", ".wav", ".zip", ".tar", ".gz", ".woff", ".woff2", ".ttf", ".ttc",
}


@dataclass(frozen=True)
class Finding:
    """记录单条命中，保留文件与行号以便发布前精准定位清理。"""

    path: Path
    line_no: int
    rule: str
    snippet: str


def load_denylist(deny_file: Path | None) -> list[tuple[str, re.Pattern[str]]]:
    """从本机私有黑名单加载公司名、内部系统名等自定义禁发词。

    私有词表放在仓库外或被 .gitignore 忽略，既能拦截敏感词，
    也不会把敏感词本身反向暴露在公开脚本源码里。
    """
    if deny_file is None:
        return []
    if not deny_file.is_file():
        raise FileNotFoundError(f"黑名单文件不存在: {deny_file}")

    rules: list[tuple[str, re.Pattern[str]]] = []
    for raw in deny_file.read_text(encoding="utf-8").splitlines():
        word = raw.strip()
        if not word or word.startswith("#"):
            continue
        rules.append((f"denylist:{word}", re.compile(re.escape(word), re.IGNORECASE)))
    return rules


def collect_staged_files(repo_dir: Path) -> list[Path]:
    """仅收集即将提交的 Git 暂存区文件，避免被未跟踪的本地草稿误阻断。"""
    proc = subprocess.run(
        ["git", "diff", "--cached", "--name-only", "--diff-filter=ACMR", "-z"],
        cwd=str(repo_dir),
        capture_output=True,
        check=True,
    )
    paths: list[Path] = []
    for entry in proc.stdout.split(b"\x00"):
        if not entry:
            continue
        p = (repo_dir / entry.decode("utf-8", errors="replace")).resolve()
        if p.is_file():
            paths.append(p)
    return paths


def collect_target_files(targets: list[Path]) -> list[Path]:
    """递归展开传入的文件或目录，跳过版本库元数据与常见二进制素材。"""
    out: list[Path] = []
    for t in targets:
        resolved = t.resolve()
        if resolved.is_file():
            out.append(resolved)
            continue
        if not resolved.is_dir():
            raise FileNotFoundError(f"扫描目标不存在: {t}")
        for p in sorted(resolved.rglob("*")):
            if not p.is_file():
                continue
            if any(part in SKIP_DIRS for part in p.parts):
                continue
            if p.suffix.lower() in BINARY_EXTS:
                continue
            out.append(p)
    return out


def scan_file(path: Path, rules: list[tuple[str, re.Pattern[str]]]) -> list[Finding]:
    """逐行扫描单个文本文件；忽略脚本自身定义正则表达式的行，防止自检死循环。"""
    if path.suffix.lower() in BINARY_EXTS:
        return []
    try:
        content = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return []

    is_self = path.resolve() == Path(__file__).resolve()
    findings: list[Finding] = []
    for line_no, line in enumerate(content.splitlines(), 1):
        # 仅跳过扫描器自身用于声明规则的正则字面量行，外部文件与黑名单仍全量严检。
        if is_self and "re.compile" in line:
            continue
        for rule_name, rx in rules:
            if rx.search(line):
                findings.append(
                    Finding(
                        path=path,
                        line_no=line_no,
                        rule=rule_name,
                        snippet=line.strip()[:120],
                    )
                )
    return findings


def main(argv: list[str] | None = None) -> int:
    """命令行入口：全部干净返回 0，任意命中返回 1 阻断发布。"""
    ap = argparse.ArgumentParser(description="开源/发文前脱敏安全扫描（命中即返回非零退出码阻断发布）")
    ap.add_argument("targets", nargs="*", help="要扫描的文件或目录（默认当前目录）")
    ap.add_argument("--staged", action="store_true", help="仅扫描当前 Git 暂存区即将提交的文件")
    ap.add_argument("--deny-file", type=Path, default=None, help="本机私有黑名单文件（每行一个词，# 开头为注释）")
    args = ap.parse_args(argv)

    rules = [*BUILTIN_RULES, *load_denylist(args.deny_file)]

    if args.staged:
        files = collect_staged_files(Path.cwd())
    else:
        raw_targets = [Path(x) for x in args.targets] if args.targets else [Path.cwd()]
        files = collect_target_files(raw_targets)

    all_findings: list[Finding] = []
    for f in files:
        all_findings.extend(scan_file(f, rules))

    if all_findings:
        print(f"[BLOCK] 发现 {len(all_findings)} 处疑似敏感内容（共扫描 {len(files)} 个文件）：", file=sys.stderr)
        for item in all_findings:
            print(f"  - {item.path}:{item.line_no} [{item.rule}] {item.snippet}", file=sys.stderr)
        return 1

    print(f"[PASS] 脱敏扫描通过：共检查 {len(files)} 个文件，0 命中。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
