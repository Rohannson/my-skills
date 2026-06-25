---
name: distill-reading-notes
description: Summarize Markdown book notes excerpt by excerpt and turn highlights into a practical self-improvement companion note. Use when the user asks to summarize reading notes, process Obsidian/Apple Books exported Markdown annotations, extract meaning from each highlight, connect excerpts to real-life situations, create executable habits or reflection prompts, keep newest excerpts at the top while numbering excerpts chronologically from oldest to newest, skip already-processed excerpts, or write/update a sibling Markdown file named "{original book title}-Notes.md".
---

# Distill Reading Notes

## Overview

Transform a Markdown book-note file into a companion Markdown note that treats each excerpt as the primary unit of analysis. Preserve the source title, summarize the overall reading lightly, then generate practical, life-connected reflections for each unprocessed highlight.

Use the script when the source appears to be an Obsidian/Apple Books export with fields like `Title::`, `Author::`, `Highlight::`, `Note::`, and `Highlight Link::`. The script extracts structured annotations, assigns stable excerpt IDs, and computes the expected output path.

## Workflow

1. Confirm the user provided a source Markdown file path or clearly identified the note to process.
2. Run `scripts/prepare_reading_notes.py <source.md> --json` to inspect the parsed title, author, annotations, stable `id` values, and output path.
3. Read the source Markdown directly when nuance matters; do not rely only on the parser output for interpretation.
4. Create or update the sibling file named `{原书名}-Notes.md`, where `{原书名}` comes from `Title::` after removing leading emoji and extra whitespace. If no `Title::` exists, use the source filename stem.
5. Display source annotations newest-first by `date`. The newest excerpt section must appear immediately after `## 整体视角`; older sections follow below it.
6. If the output file already exists, scan it for lines matching `摘录 ID: <id>`. Skip every source annotation whose `id` is already present.
7. Number excerpt headings chronologically from oldest to newest. The oldest excerpt is `摘录 1`; the newest excerpt has the largest number, even though it appears at the top of the file.
8. When adding new excerpt sections, insert newer sections above older sections, then renumber every `## 摘录 N：...` heading by excerpt time so the visible top section may have the largest number.
9. If the user asks for a new version or rewrite, replace the generated content with the new structure unless they explicitly ask to preserve the previous version.
10. Write the result in the same language as the notes unless the user asks otherwise.

## Output Structure

Default to an excerpt-first structure:

```markdown
# {原书名}-Notes

来源：{source file}
作者：{author if available}
生成日期：{YYYY-MM-DD}
处理规则：逐条摘录生成；最新摘录在前；摘录序号按时间从旧到新编号；已有摘录 ID 会跳过。

## 整体视角

## 摘录 {chronological number}：{short theme}

摘录 ID: {id}

> {original highlight}

### 摘录本身

### 现实生活连接

### 可执行实践

### 效率与幸福感提升

### 个人笔记回应

### 小检查
```

Omit `### 个人笔记回应` when the source annotation has no user note, has `N/A`, or has no real question/comment. Do not add an empty placeholder.

## Per-Excerpt Lens

For each unprocessed excerpt, generate content from these angles:

- `摘录本身`: Explain the core idea of this exact excerpt, not just the book's global theme.
- `现实生活连接`: Name 1-2 concrete situations where the excerpt applies.
- `可执行实践`: Give a small action the user can do in the next 24 hours.
- `效率与幸福感提升`: Explain how practicing this excerpt may reduce friction, emotional waste, avoidance, or dependency on external validation.
- `个人笔记回应`: Only include when the user's note has a question or substantive comment; answer it directly and turn it into a practice.
- `小检查`: Add a measurable cue such as "Did I pause for 10 seconds before replying?"

## Interpretation Guidelines

- Make the excerpt the center of gravity. Avoid collapsing all highlights into one generalized self-improvement framework.
- Keep excerpt sections ordered newest-first by excerpt time. Do not append new excerpts to the bottom when they are newer than existing sections.
- Keep excerpt numbers ordered oldest-first by excerpt time. The first visible excerpt may have the largest number.
- Distinguish the author's idea, the user's own note, and application advice.
- Prefer small repeatable actions over ambitious life overhauls.
- Include emotional and relational applications, not only task-management applications.
- If the source has few highlights, say the synthesis is based on limited excerpts and keep claims modest.
- Do not fabricate chapters, page numbers, or arguments not present in the note.
- Keep existing user-written content unless the user asks for a rewrite or new version.

## Script

Use:

```bash
python3 /path/to/distill-reading-notes/scripts/prepare_reading_notes.py "/path/to/book.md" --json
python3 /path/to/distill-reading-notes/scripts/prepare_reading_notes.py "/path/to/book.md" --template
```

`--json` prints structured metadata and annotations with stable IDs. `--template` prints an excerpt-first Markdown scaffold; fill in the analysis sections yourself.
