#!/usr/bin/env python3
"""产物中文化校验（spec-checklist F 节，工厂内部使用，不进入产物包）。

用法：python checks/localization_check.py <产物目录>

F1 说明性文本必须中文；F2 代码注释必须中文；F3 平台要求的英文边界必须保留。
退出码：0 = 全部 PASS；1 = 存在 FAIL。
"""
import json
import pathlib
import re
import sys

ZH_RE = re.compile(r"[\u4e00-\u9fff]")
EN_WORD_RE = re.compile(r"\b[A-Za-z][A-Za-z\-]{2,}\b")
FRONTMATTER_RE = re.compile(r"\A---\s*\n.*?\n---\s*\n", re.S)
CODE_BLOCK_RE = re.compile(r"```.*?```", re.S)
INLINE_CODE_RE = re.compile(r"`[^`\n]*`")
COMMENT_DIRECTIVE_RE = re.compile(
    r"eslint|@ts-|@type|pragma|noqa|type:\s*int|coding[:=]|shebang", re.I
)

PROSE_MIN_ZH = 30
PROSE_MIN_RATIO = 0.5
COMMENT_MIN_EN = 6

SKIP_DIRS = {".git", "node_modules", "vendor", "__pycache__", "checks", "output"}
CODE_SUFFIXES = {".py", ".js", ".mjs", ".ts", ".sh"}


class CheckResult:
    """单条校验结果。"""

    def __init__(self, code, label, passed, detail=""):
        self.code = code
        self.label = label
        self.passed = passed
        self.detail = detail

    def __str__(self):
        status = "PASS" if self.passed else "FAIL"
        return ("[%s] %s %s %s" % (self.code, status, self.label, self.detail)).rstrip()


def strip_frontmatter(text):
    """去掉 SKILL.md / agent MD 的 YAML frontmatter。"""
    return FRONTMATTER_RE.sub("", text, count=1)


def strip_code(text):
    """去掉代码块与行内代码，保留自然语言叙述。"""
    text = CODE_BLOCK_RE.sub(" ", text)
    return INLINE_CODE_RE.sub(" ", text)


def count_zh(text):
    return len(ZH_RE.findall(text))


def count_en(text):
    return len(EN_WORD_RE.findall(text))


def iter_files(root, suffixes):
    """遍历产物内文件，跳过无关目录。"""
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        if any(part in SKIP_DIRS for part in path.relative_to(root).parts):
            continue
        if path.suffix.lower() in suffixes:
            yield path


def is_prose_file(path):
    name = path.name.lower()
    if name.startswith("license") or name in {"copying", "notice"}:
        return False
    return path.suffix.lower() == ".md"


def check_prose(root):
    """F1：说明性文本必须中文。"""
    results = []
    for path in iter_files(root, {".md"}):
        if not is_prose_file(path):
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        text = strip_code(strip_frontmatter(text))
        zh = count_zh(text)
        en = count_en(text)
        ratio = zh / (zh + en) if zh + en else 0.0
        passed = zh >= PROSE_MIN_ZH and ratio >= PROSE_MIN_RATIO
        detail = "zh=%d en=%d ratio=%.2f" % (zh, en, ratio)
        results.append(CheckResult("F1", str(path.relative_to(root)), passed, detail))
    return results


def extract_comments(text, suffix):
    """提取代码注释块，跳过 shebang、编码声明与指令型注释。"""
    blocks = []

    if suffix == ".py" or suffix == ".sh":
        for line in text.splitlines():
            stripped = line.strip()
            if stripped.startswith("#") and not stripped.startswith("#!"):
                blocks.append(stripped.lstrip("#").strip())
        return blocks

    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("//"):
            blocks.append(stripped[2:].strip())
    for match in re.finditer(r"/\*(.*?)\*/", text, re.S):
        blocks.append(match.group(1).strip())

    return [b for b in blocks if b and not COMMENT_DIRECTIVE_RE.search(b)]


def check_comments(root):
    """F2：代码注释必须中文。"""
    results = []
    for path in iter_files(root, CODE_SUFFIXES):
        if path.name.endswith(".min.js") or path.name.endswith(".min.mjs"):
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        comments = extract_comments(text, path.suffix.lower())
        bad = []
        for block in comments:
            zh = count_zh(block)
            en = count_en(block)
            if zh == 0 and en >= COMMENT_MIN_EN:
                bad.append(block[:80])
        if bad:
            detail = "%d 条英文注释，例：%s" % (len(bad), bad[0])
            results.append(CheckResult("F2", str(path.relative_to(root)), False, detail))
        else:
            results.append(CheckResult(
                "F2", str(path.relative_to(root)), True,
                "注释 %d 条，无整段英文" % len(comments),
            ))
    return results


def check_reserved_english(root):
    """F3：平台要求的英文边界必须保留，防止过度中文化。"""
    results = []
    plugin = root / ".codebuddy-plugin" / "plugin.json"
    if plugin.exists():
        try:
            data = json.loads(plugin.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            return [CheckResult("F3", "plugin.json", False, "解析失败：%s" % exc)]
        en_fields = [
            data.get("description", ""),
            data.get("displayName", {}).get("en", ""),
            data.get("profession", {}).get("en", ""),
            data.get("displayDescription", {}).get("en", ""),
            data.get("defaultInitPrompt", {}).get("en", ""),
        ]
        en_fields += [item.get("en", "") for item in data.get("tags", [])]
        en_fields += [item.get("en", "") for item in data.get("quickPrompts", [])]
        missing = [i for i, value in enumerate(en_fields) if count_en(str(value)) == 0]
        results.append(CheckResult(
            "F3", "plugin.json 英文字段", not missing,
            "缺失索引 %s" % missing if missing else "%d 处均有英文" % len(en_fields),
        ))

    for name in ("LICENSE", "LICENSE.md", "LICENSE.txt"):
        license_file = root / name
        if license_file.exists():
            head = license_file.read_text(encoding="utf-8", errors="replace")[:600]
            ok = "MIT License" in head or "Permission is hereby granted" in head
            results.append(CheckResult(
                "F3", str(license_file.relative_to(root)) + " 原文", ok,
                "保留英文原文" if ok else "许可原文缺失或被翻译",
            ))
            break

    for path in iter_files(root, {".md"}):
        if path.name != "SKILL.md":
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        missing = [f for f in ("display_name_en", "description_en") if not re.search(
            r"^%s:\s*\S+" % re.escape(f), text, re.M
        )]
        results.append(CheckResult(
            "F3", str(path.relative_to(root)) + " 英文 frontmatter", not missing,
            "缺失 %s" % missing if missing else "字段齐全",
        ))
    return results


def main():
    if len(sys.argv) != 2:
        print("用法：python checks/localization_check.py <产物目录>")
        return 2
    root = pathlib.Path(sys.argv[1])
    if not root.is_dir():
        print("ERROR: 目录不存在：%s" % root)
        return 2

    results = check_prose(root) + check_comments(root) + check_reserved_english(root)
    for result in results:
        print(result)
    failed = [r for r in results if not r.passed]
    counts = {code: len([r for r in results if r.code == code]) for code in ("F1", "F2", "F3")}
    pass_counts = {
        code: len([r for r in results if r.code == code and r.passed])
        for code in ("F1", "F2", "F3")
    }
    print("SUMMARY: %s" % " ".join(
        "%s %d/%d" % (code, pass_counts[code], counts[code])
        for code in ("F1", "F2", "F3")
    ))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
