#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Parse Markdown reading notes and compute the companion notes path."""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import re
from pathlib import Path


EMOJI_PREFIX_RE = re.compile(r"^[\W_]*\s*", re.UNICODE)


def clean_title(raw: str | None, fallback: str) -> str:
    if not raw:
        return fallback
    title = raw.strip()
    title = re.sub(r"^\s*[\U0001F300-\U0001FAFF\u2600-\u27BF]+\s*", "", title)
    title = title.strip(" -\t")
    return title or fallback


def value_after(line: str, marker: str) -> str | None:
    if marker not in line:
        return None
    return line.split(marker, 1)[1].strip()


def annotation_id(item: dict) -> str:
    stamp = re.sub(r"\D", "", item.get("date", ""))[:14] or "undated"
    digest = hashlib.sha1(item.get("highlight", "").encode("utf-8")).hexdigest()[:8]
    return f"{stamp}-{digest}"


def parse_notes(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    title_raw = None
    author = None
    annotations: list[dict] = []
    current: dict | None = None

    for line in lines:
        if line.startswith("Title::"):
            title_raw = value_after(line, "Title::")
        elif line.startswith("Author::"):
            author = value_after(line, "Author::")
        elif re.fullmatch(r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}", line.strip()):
            if current:
                annotations.append(current)
            current = {"date": line.strip(), "highlight": "", "note": "", "link": ""}
        elif current is not None:
            if line.strip() == "----":
                continue
            highlight = value_after(line, "Highlight::")
            note = value_after(line, "Note::")
            link = value_after(line, "Highlight Link::")
            if highlight is not None:
                current["highlight"] = highlight
            elif note is not None:
                current["note"] = "" if note == "N/A" else note
            elif link is not None:
                current["link"] = link
            elif current.get("highlight") and line.strip() and not line.startswith("- "):
                current["highlight"] += "\n" + line.strip()

    if current:
        annotations.append(current)

    for item in annotations:
        item["id"] = annotation_id(item)

    title = clean_title(title_raw, path.stem)
    output_path = path.with_name(f"{title}-Notes.md")
    return {
        "source_path": str(path),
        "output_path": str(output_path),
        "title": title,
        "raw_title": title_raw,
        "author": author,
        "annotation_count": len(annotations),
        "annotations": annotations,
    }


def markdown_template(parsed: dict) -> str:
    today = dt.date.today().isoformat()
    lines = [
        f"# {parsed['title']}-Notes",
        "",
        f"来源：{parsed['source_path']}",
        f"作者：{parsed.get('author') or '未知'}",
        f"生成日期：{today}",
        "处理规则：逐条摘录生成；最新摘录在前；摘录序号按时间从旧到新编号；已有摘录 ID 会跳过。",
        "",
        "## 整体视角",
        "",
    ]
    sorted_annotations = sorted(
        parsed["annotations"],
        key=lambda item: item.get("date", ""),
        reverse=True,
    )
    chronological_numbers = {
        item["id"]: index
        for index, item in enumerate(
            sorted(parsed["annotations"], key=lambda item: item.get("date", "")),
            start=1,
        )
    }
    for item in sorted_annotations:
        lines.extend(
            [
                f"## 摘录 {chronological_numbers[item['id']]}：",
                "",
                f"摘录 ID: {item['id']}",
                "",
                f"> {item.get('highlight', '').strip()}",
                "",
                "### 摘录本身",
                "",
                "### 现实生活连接",
                "",
                "### 可执行实践",
                "",
                "### 效率与幸福感提升",
                "",
            ]
        )
        if item.get("note"):
            lines.extend(["### 个人笔记回应", "", f"个人笔记：{item['note']}", ""])
        lines.extend(["### 小检查", "", f"摘录时间：{item.get('date', '未知')}", ""])
    return "\n".join(lines).rstrip() + "\n"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("--json", action="store_true", help="Print parsed data as JSON.")
    parser.add_argument("--template", action="store_true", help="Print a Markdown scaffold.")
    args = parser.parse_args()

    parsed = parse_notes(args.source.expanduser().resolve())
    if args.template:
        print(markdown_template(parsed), end="")
    else:
        print(json.dumps(parsed, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
