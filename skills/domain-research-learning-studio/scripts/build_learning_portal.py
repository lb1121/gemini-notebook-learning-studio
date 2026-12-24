#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# ///
"""
Editorial-Grade Unified Local Learning Portal Builder (`index.html`).
Styled according to `frontend-design` best practices:
- Archival Alabaster (#FAF8F5) & Blueprint Cobalt (#0F4C81) Swiss technical monograph aesthetic
  with seamless Night Study Mode (#101318 Obsidian Desk).
- Asymmetric two-column Book-Spine layout (proximity & hairline drafting rules instead of nested SaaS card soup).
- Serif monograph headings + 70ch comfortable prose measure + auto-extracted sticky Chapter Outline TOC.
- Persistent custom Acoustic Lecture Console (HTML5 Audio API scrubber, tabular timecode, -15/+15s, 1x-2x speed).
- 100% Python 3.10+ standard library (built-in zipfile/XML .xlsx parser, Markdown renderer, Mind Map JSON explorer,
  and Markdown Flashcards/Quiz fallback parser for standalone single-file `--canvas-preview` mode).
"""
import argparse
import base64
import csv
import html
import json
import mimetypes
import os
import re
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path


def parse_xlsx_stdlib(xlsx_path: Path) -> list[list[str]]:
    ns = {"main": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
    rows_out: list[list[str]] = []
    try:
        with zipfile.ZipFile(xlsx_path, "r") as zf:
            shared_strings: list[str] = []
            if "xl/sharedStrings.xml" in zf.namelist():
                ss_root = ET.fromstring(zf.read("xl/sharedStrings.xml"))
                for si in ss_root.findall("main:si", ns):
                    shared_strings.append("".join(t.text or "" for t in si.findall(".//main:t", ns)))
            sheets = sorted(n for n in zf.namelist() if n.startswith("xl/worksheets/sheet") and n.endswith(".xml"))
            if not sheets:
                return []
            sh_root = ET.fromstring(zf.read(sheets[0]))
            for row_el in sh_root.findall(".//main:sheetData/main:row", ns):
                vals: list[str] = []
                for c_el in row_el.findall("main:c", ns):
                    c_type = c_el.attrib.get("t", "")
                    v_el = c_el.find("main:v", ns)
                    is_el = c_el.find("main:is", ns)
                    raw_val = ""
                    if c_type == "s" and v_el is not None and v_el.text is not None:
                        idx = int(v_el.text)
                        raw_val = shared_strings[idx] if 0 <= idx < len(shared_strings) else v_el.text
                    elif c_type == "inlineStr" and is_el is not None:
                        raw_val = "".join(t.text or "" for t in is_el.findall(".//main:t", ns))
                    elif v_el is not None and v_el.text is not None:
                        raw_val = v_el.text
                    vals.append(raw_val.strip())
                if any(vals):
                    rows_out.append(vals)
    except Exception:
        return []
    while len(rows_out) > 2 and sum(1 for x in rows_out[0] if x) <= 2 and sum(1 for x in rows_out[1] if x) <= 2:
        rows_out.pop(0)
    while len(rows_out) > 1 and sum(1 for x in rows_out[0] if x) <= 2 and sum(1 for x in rows_out[1] if x) >= 4:
        rows_out.pop(0)
    return rows_out


def inline_md(text: str) -> str:
    esc = html.escape(text)
    esc = re.sub(r"`([^`]+)`", r"<code>\1</code>", esc)
    esc = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", esc)
    esc = re.sub(r"\[([^\]]+)\]\((https?://[^\s)]+)\)", r'<a href="\2" target="_blank" rel="noopener">\1</a>', esc)
    return esc


def markdown_to_html_with_toc(md_text: str, prefix: str) -> tuple[str, list[dict]]:
    lines = md_text.splitlines()
    out: list[str] = []
    toc: list[dict] = []
    in_code = False
    code_buf: list[str] = []
    in_list = False
    table_buf: list[list[str]] = []
    sec_idx = 0

    def flush_list():
        nonlocal in_list
        if in_list:
            out.append("</ul>")
            in_list = False

    def flush_table():
        nonlocal table_buf
        if not table_buf:
            return
        out.append('<div class="ledger-scroll"><table class="ledger-table">')
        header = table_buf[0]
        out.append("<thead><tr>" + "".join(f"<th>{inline_md(c)}</th>" for c in header) + "</tr></thead><tbody>")
        for row in table_buf[1:]:
            if all(re.fullmatch(r"[:\-\s]+", c or "-") for c in row):
                continue
            out.append("<tr>" + "".join(f"<td>{inline_md(c)}</td>" for c in row) + "</tr>")
        out.append("</tbody></table></div>")
        table_buf = []

    for line in lines:
        if line.strip().startswith("```"):
            flush_list()
            flush_table()
            if not in_code:
                in_code = True
                code_buf = []
            else:
                in_code = False
                out.append("<pre><code>" + html.escape("\n".join(code_buf)) + "</code></pre>")
            continue
        if in_code:
            code_buf.append(line)
            continue

        stripped = line.strip()
        if stripped.startswith("|") and stripped.endswith("|") and stripped.count("|") >= 2:
            flush_list()
            table_buf.append([c.strip() for c in stripped.strip("|").split("|")])
            continue
        else:
            flush_table()

        if not stripped or stripped == "---":
            flush_list()
            continue

        m_h = re.match(r"^(#{1,4})\s+(.*)$", stripped)
        if m_h:
            flush_list()
            lvl = len(m_h.group(1))
            clean_title = re.sub(r"[`*_]", "", m_h.group(2)).strip()
            sec_idx += 1
            anchor_id = f"{prefix}-sec-{sec_idx}"
            if lvl in (2, 3):
                toc.append({"id": anchor_id, "level": lvl, "title": clean_title})
            out.append(f'<h{lvl} id="{anchor_id}">{inline_md(m_h.group(2))}</h{lvl}>')
            continue

        if stripped.startswith(("- ", "* ")):
            if not in_list:
                out.append('<ul class="prose-list">')
                in_list = True
            out.append(f"<li>{inline_md(stripped[2:])}</li>")
            continue

        m_num = re.match(r"^\d+\.\s+(.*)$", stripped)
        if m_num:
            if not in_list:
                out.append('<ul class="prose-list">')
                in_list = True
            out.append(f"<li>{inline_md(m_num.group(1))}</li>")
            continue

        if stripped.startswith(">"):
            flush_list()
            out.append(f'<blockquote class="editorial-note">{inline_md(stripped.lstrip("> "))}</blockquote>')
            continue

        flush_list()
        out.append(f"<p>{inline_md(stripped)}</p>")

    flush_list()
    flush_table()
    if in_code and code_buf:
        out.append("<pre><code>" + html.escape("\n".join(code_buf)) + "</code></pre>")
    return "\n".join(out), toc


def clean_latex_text(s: str) -> str:
    s = s.replace(r"\rightarrow", "→").replace(r"\beta", "β").replace(r"\alpha", "α").replace(r"\times", "×")
    s = re.sub(r"\\text\{([^}]*)\}", r"\1", s)
    s = re.sub(r"\\frac\{([^}]*)\}\{([^}]*)\}", r"(\1) ÷ \2", s)
    s = re.sub(r"_\{?(\d+)\}?", r"\1", s)
    return s.replace("$", "").strip()


def parse_flashcards_md(md_path: Path | None) -> list[dict]:
    if not md_path or not md_path.is_file():
        return []
    text = md_path.read_text(encoding="utf-8", errors="ignore")
    cards = []
    fb_matches = re.findall(
        r"\*\*(?:Front|Question|正面|问题)[:：]?\*\*\s*(.+?)\s*\n+\s*\*\*(?:Back|Answer|背面|答案)[:：]?\*\*\s*(.+?)(?=\n+\s*(?:---|##\s+Card|\*\*(?:Front|Question))|\Z)",
        text,
        flags=re.DOTALL | re.IGNORECASE,
    )
    if fb_matches:
        for front_raw, back_raw in fb_matches:
            front = clean_latex_text(" ".join(ln.strip() for ln in front_raw.strip().splitlines() if ln.strip()))
            back = clean_latex_text(" ".join(ln.strip() for ln in back_raw.strip().splitlines() if ln.strip()))
            if front and back:
                cards.append({"front": front, "back": back})
        return cards[:60]

    blocks = re.split(r"\n(?=#{2,3}\s+|(?:Q\d+[:：.]|Card\s+\d+))", text)
    for b in blocks:
        lines = [ln.strip() for ln in b.strip().splitlines() if ln.strip() and ln.strip() != "---"]
        if len(lines) >= 2:
            front = clean_latex_text(re.sub(r"^(?:#{1,4}\s*|\*\*(?:Front|Question|正面|问题)[:：]?\*\*|Q\d*[:：.]\s*)", "", lines[0]).strip(" *"))
            back = clean_latex_text(" ".join(re.sub(r"^(?:\*\*(?:Back|Answer|背面|答案)[:：]?\*\*|A[:：.]\s*)", "", ln).strip() for ln in lines[1:]))
            if front and back and len(front) < 260:
                cards.append({"front": front, "back": back})
    return cards[:60]


def parse_quiz_md(md_path: Path | None) -> list[dict]:
    if not md_path or not md_path.is_file():
        return []
    text = md_path.read_text(encoding="utf-8", errors="ignore")
    questions: list[dict] = []
    blocks = re.split(r"\n(?=##\s*(?:Question|题目|第)\s*\d*)", text)
    for b in blocks:
        lines = [ln.strip() for ln in b.strip().splitlines() if ln.strip() and ln.strip() != "---"]
        if not lines or not re.match(r"^##\s*(?:Question|题目|第)", lines[0], re.IGNORECASE):
            continue
        stem_parts: list[str] = []
        raw_opts: list[dict] = []
        hint = ""
        for ln in lines[1:]:
            m_opt = re.match(r"^-\s*\[([xX\s])\]\s*(.+)$", ln)
            m_hint = re.match(r"^\*\*(?:Hint|提示|解析)[:：]?\*\*\s*(.+)$", ln, re.IGNORECASE)
            if m_opt:
                raw_opts.append({
                    "correct": m_opt.group(1).lower() == "x",
                    "text": clean_latex_text(m_opt.group(2)),
                })
            elif m_hint:
                hint = clean_latex_text(m_hint.group(1))
            elif not raw_opts and not hint:
                stem_parts.append(clean_latex_text(ln))
        if stem_parts and len(raw_opts) >= 2:
            q_idx = len(questions)
            shift = (q_idx * 3 + 1) % len(raw_opts)
            rotated = raw_opts[shift:] + raw_opts[:shift]
            answer_idx = next((i for i, o in enumerate(rotated) if o["correct"]), 0)
            questions.append({
                "question": " ".join(stem_parts),
                "options": [o["text"] for o in rotated],
                "answer": answer_idx,
                "hint": hint,
            })
    return questions[:30]


def rel_path(target: Path | None, base: Path) -> str | None:
    if target is None or not target.exists():
        return None
    return os.path.relpath(target, base).replace("\\", "/")


def find_first(candidates: list[Path], predicate) -> Path | None:
    for p in candidates:
        if predicate(p):
            return p
    return None


def discover_assets(project_dir: Path) -> dict:
    all_files: list[Path] = []
    for sub in [project_dir / "studio_outputs", project_dir / "sources", project_dir]:
        if sub.is_dir():
            for fp in sorted(sub.iterdir()):
                if fp.is_file() and fp.name not in {"index.html", "Unified_Learning_Portal.html", "Unified_Learning_Portal_Preview.html"}:
                    if fp not in all_files:
                        all_files.append(fp)

    def by_ext_and_kw(exts: set[str], kws: tuple[str, ...]) -> Path | None:
        return find_first(all_files, lambda p: p.suffix.lower() in exts and any(k in p.name.lower() for k in kws))

    mindmap = by_ext_and_kw({".json"}, ("mindmap", "mind_map", "脑图"))
    recipe_poster = by_ext_and_kw({".png", ".jpg", ".jpeg", ".webp"}, ("一图流", "菜谱", "recipe_sheet", "cheatsheet", "速查海报"))
    recipes_json = by_ext_and_kw({".json"}, ("recipes_", "recipe_cards", "菜谱"))
    infographic = find_first(
        all_files,
        lambda p: p != recipe_poster and p.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"} and any(k in p.name.lower() for k in ("infographic", "信息图", "全景图")),
    )
    comic = by_ext_and_kw({".pdf"}, ("comic", "漫画"))
    audio = by_ext_and_kw({".m4a", ".mp3", ".wav"}, ("audio", "播客", "对谈"))
    video = by_ext_and_kw({".mp4", ".webm"}, ("video", "视频"))
    slides_pdf = by_ext_and_kw({".pdf"}, ("slide", "讲义", "deck"))
    slides_pptx = by_ext_and_kw({".pptx"}, ("slide", "讲义", "deck"))
    datatable = by_ext_and_kw({".xlsx", ".csv"}, ("datatable", "data-table", "table", "速查表"))
    flashcards_html = by_ext_and_kw({".html"}, ("flashcard", "闪卡"))
    flashcards_md = by_ext_and_kw({".md"}, ("flashcard", "闪卡"))
    quiz_html = by_ext_and_kw({".html"}, ("quiz", "测验", "自测"))
    quiz_md = by_ext_and_kw({".md"}, ("quiz", "测验", "自测"))

    html_tutorials = [
        p for p in all_files
        if p.suffix.lower() == ".html" and p not in {flashcards_html, quiz_html}
    ]

    md_reports = [
        p for p in all_files
        if p.suffix.lower() == ".md"
        and p not in {flashcards_md, quiz_md}
        and any(k in p.name.lower() for k in ("00_", "07_report", "report", "总报告", "教程手册", "精讲底稿", "12_"))
    ]

    source_files = [
        p for p in all_files
        if p.suffix.lower() in {".md", ".pdf"}
        and p not in {comic, slides_pdf, flashcards_md, quiz_md}
    ]

    return {
        "mindmap": mindmap,
        "recipe_poster": recipe_poster,
        "recipes_json": recipes_json,
        "infographic": infographic,
        "comic": comic,
        "audio": audio,
        "video": video,
        "slides_pdf": slides_pdf,
        "slides_pptx": slides_pptx,
        "datatable": datatable,
        "flashcards_html": flashcards_html,
        "flashcards_md": flashcards_md,
        "quiz_html": quiz_html,
        "quiz_md": quiz_md,
        "html_tutorials": html_tutorials,
        "md_reports": md_reports,
        "source_files": source_files,
    }


def clean_display_name(raw_stem: str) -> str:
    cleaned = re.sub(r"^\d+[_-]", "", raw_stem)
    return cleaned.replace("_", " ").strip()


def generate_html_string(payload: dict) -> str:
    payload_json = json.dumps(payload, ensure_ascii=False).replace("</script>", "<\\/script>")
    title_esc = html.escape(payload["title"])

    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title_esc}</title>
  <style>
    :root {{
      /* Archival Alabaster & Blueprint Cobalt Token System (frontend-design Pass 1) */
      --paper: #FAF8F5;
      --rail: #F1EEE8;
      --sheet: #FFFFFF;
      --ink: #14181F;
      --ink-2: #4F5969;
      --ink-3: #7B8494;
      --rule: #D9D4CA;
      --cobalt: {payload.get("accent_day", "#0F4C81")};
      --cobalt-soft: {payload.get("accent_soft_day", "rgba(15, 76, 129, 0.08)")};
      --pine: #166534;
      --code-surface: #131720;
      --code-ink: #E6EDF3;
      --serif: "Source Han Serif SC", "Songti SC", "STSong", "Noto Serif CJK SC", Georgia, "Times New Roman", serif;
      --sans: "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      --mono: "JetBrains Mono", "SF Mono", ui-monospace, Menlo, Consolas, monospace;
    }}
    [data-theme="night"] {{
      --paper: #101318;
      --rail: #151921;
      --sheet: #191F29;
      --ink: #E8ECF2;
      --ink-2: #9AA4B5;
      --ink-3: #6E7889;
      --rule: #283140;
      --cobalt: {payload.get("accent_night", "#68A8E8")};
      --cobalt-soft: {payload.get("accent_soft_night", "rgba(104, 168, 232, 0.12)")};
      --pine: #4ADE80;
      --code-surface: #0B0E13;
      --code-ink: #E6EDF3;
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    html {{ scroll-behavior: smooth; }}
    body {{
      font-family: var(--sans);
      background: var(--paper);
      color: var(--ink);
      line-height: 1.65;
      -webkit-font-smoothing: antialiased;
    }}
    a {{ color: var(--cobalt); text-decoration: none; }}
    a:hover {{ text-decoration: underline; }}
    button, input, select {{
      font: inherit;
      color: inherit;
    }}
    button {{ cursor: pointer; background: none; border: none; }}
    :focus-visible {{ outline: 2px solid var(--cobalt); outline-offset: 2px; }}

    /* Two-Column Book-Spine Architecture */
    .desk-shell {{
      display: grid;
      grid-template-columns: 272px minmax(0, 1fr);
      min-height: 100vh;
    }}
    .spine-rail {{
      background: var(--rail);
      border-right: 1px solid var(--rule);
      padding: 28px 22px 96px;
      position: sticky;
      top: 0;
      height: 100vh;
      overflow-y: auto;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 24px;
    }}
    .spine-domain {{
      font-size: 12px;
      color: var(--cobalt);
      font-weight: 600;
      margin-bottom: 8px;
    }}
    .spine-title {{
      font-family: var(--serif);
      font-size: 19px;
      line-height: 1.38;
      font-weight: 700;
      letter-spacing: -0.01em;
      margin-bottom: 10px;
    }}
    .spine-sub {{
      font-size: 12.5px;
      color: var(--ink-2);
      line-height: 1.55;
      padding-bottom: 18px;
      border-bottom: 1px solid var(--rule);
    }}
    .spine-nav {{
      display: flex;
      flex-direction: column;
      gap: 2px;
      margin-top: 16px;
    }}
    .nav-item {{
      text-align: left;
      padding: 9px 12px;
      border-left: 2px solid transparent;
      font-size: 13.5px;
      color: var(--ink-2);
      border-radius: 0 6px 6px 0;
      display: flex;
      justify-content: space-between;
      align-items: center;
      transition: background 0.14s ease, color 0.14s ease;
    }}
    .nav-item:hover {{
      color: var(--ink);
      background: rgba(127, 127, 127, 0.06);
    }}
    .nav-item.active {{
      color: var(--cobalt);
      font-weight: 600;
      border-left-color: var(--cobalt);
      background: var(--cobalt-soft);
    }}
    .nav-count {{
      font-family: var(--mono);
      font-size: 11.5px;
      font-variant-numeric: tabular-nums;
      color: var(--ink-3);
    }}
    .nav-item.active .nav-count {{ color: var(--cobalt); }}

    .spine-meta {{
      border-top: 1px solid var(--rule);
      padding-top: 16px;
      display: flex;
      flex-direction: column;
      gap: 8px;
      font-size: 12.5px;
    }}
    .action-btn {{
      border: 1px solid var(--rule);
      background: var(--sheet);
      color: var(--ink);
      padding: 7px 12px;
      border-radius: 6px;
      font-size: 12.5px;
      font-weight: 500;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 6px;
      text-decoration: none;
      transition: border-color 0.14s ease;
    }}
    .action-btn:hover {{
      border-color: var(--cobalt);
      text-decoration: none;
    }}
    .action-btn.solid {{
      background: var(--cobalt);
      border-color: var(--cobalt);
      color: #FFFFFF;
    }}
    [data-theme="night"] .action-btn.solid {{
      color: #0B0F17;
      font-weight: 600;
    }}

    /* Main Study Stage */
    .study-stage {{
      padding: 36px 44px 112px;
      max-width: 1180px;
      width: 100%;
    }}
    .stage-header {{
      padding-bottom: 22px;
      border-bottom: 1px solid var(--rule);
      margin-bottom: 28px;
    }}
    .stage-header h1 {{
      font-family: var(--serif);
      font-size: 28px;
      line-height: 1.3;
      letter-spacing: -0.015em;
      font-weight: 700;
      margin-bottom: 8px;
    }}
    .stage-lead {{
      font-size: 15px;
      color: var(--ink-2);
      max-width: 72ch;
    }}

    /* Overview Ledger & True 4-Stage Curriculum Sequence */
    .inventory-strip {{
      display: flex;
      flex-wrap: wrap;
      gap: 28px;
      padding: 18px 0;
      border-bottom: 1px solid var(--rule);
      margin-bottom: 30px;
    }}
    .inv-metric {{
      display: flex;
      flex-direction: column;
      gap: 2px;
    }}
    .inv-num {{
      font-family: var(--serif);
      font-size: 26px;
      font-weight: 700;
      font-variant-numeric: tabular-nums;
      color: var(--ink);
      line-height: 1.15;
    }}
    .inv-label {{
      font-size: 12.5px;
      color: var(--ink-2);
    }}

    .curriculum-list {{
      display: flex;
      flex-direction: column;
    }}
    .curriculum-row {{
      display: grid;
      grid-template-columns: 112px minmax(0, 1fr) auto;
      gap: 24px;
      padding: 22px 0;
      border-bottom: 1px solid var(--rule);
      align-items: start;
    }}
    .step-ord {{
      font-family: var(--mono);
      font-size: 12px;
      font-weight: 600;
      color: var(--cobalt);
      padding-top: 4px;
    }}
    .step-body h2 {{
      font-family: var(--serif);
      font-size: 19px;
      margin-bottom: 6px;
    }}
    .step-body p {{
      font-size: 14px;
      color: var(--ink-2);
      max-width: 66ch;
      margin-bottom: 10px;
    }}
    .modality-links {{
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
    }}
    .chip-btn {{
      font-size: 12.5px;
      padding: 4px 10px;
      border: 1px solid var(--rule);
      background: var(--sheet);
      border-radius: 4px;
      color: var(--ink);
    }}
    .chip-btn:hover {{
      border-color: var(--cobalt);
      color: var(--cobalt);
    }}

    /* Workspace Switching Bar */
    .subbar {{
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
      padding-bottom: 14px;
      margin-bottom: 20px;
      border-bottom: 1px solid var(--rule);
    }}
    .switcher {{
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
    }}
    .sw-btn {{
      padding: 6px 13px;
      font-size: 13px;
      border: 1px solid var(--rule);
      border-radius: 5px;
      background: transparent;
      color: var(--ink-2);
    }}
    .sw-btn:hover {{ color: var(--ink); border-color: var(--ink-3); }}
    .sw-btn.active {{
      background: var(--sheet);
      color: var(--cobalt);
      border-color: var(--cobalt);
      font-weight: 600;
    }}

    .sheet-frame {{
      width: 100%;
      height: 76vh;
      min-height: 560px;
      border: 1px solid var(--rule);
      border-radius: 6px;
      background: var(--sheet);
    }}

    /* Monograph Reader (70ch Measure + Sticky Chapter TOC) */
    .monograph-grid {{
      display: grid;
      grid-template-columns: minmax(0, 72ch) minmax(190px, 240px);
      gap: 44px;
      align-items: start;
    }}
    .monograph-prose {{
      font-size: 15.5px;
      line-height: 1.82;
      color: var(--ink);
    }}
    .monograph-prose h1 {{
      font-family: var(--serif);
      font-size: 25px;
      line-height: 1.35;
      margin: 8px 0 18px;
    }}
    .monograph-prose h2 {{
      font-family: var(--serif);
      font-size: 20px;
      line-height: 1.4;
      margin: 34px 0 12px;
      padding-bottom: 8px;
      border-bottom: 1px solid var(--rule);
    }}
    .monograph-prose h3 {{
      font-family: var(--serif);
      font-size: 17px;
      margin: 24px 0 8px;
    }}
    .monograph-prose h4 {{
      font-size: 15px;
      font-weight: 600;
      margin: 18px 0 6px;
    }}
    .monograph-prose p {{ margin-bottom: 14px; }}
    .prose-list {{
      padding-left: 22px;
      margin-bottom: 16px;
    }}
    .prose-list li {{ margin-bottom: 7px; }}
    .monograph-prose code {{
      font-family: var(--mono);
      font-size: 13px;
      background: var(--rail);
      padding: 2px 5px;
      border-radius: 4px;
    }}
    .monograph-prose pre {{
      background: var(--code-surface);
      color: var(--code-ink);
      padding: 16px 18px;
      border-radius: 6px;
      overflow-x: auto;
      margin: 16px 0;
      line-height: 1.55;
    }}
    .monograph-prose pre code {{
      background: transparent;
      color: inherit;
      padding: 0;
    }}
    .editorial-note {{
      border-left: 3px solid var(--cobalt);
      padding: 8px 0 8px 16px;
      margin: 16px 0;
      color: var(--ink-2);
    }}
    .toc-aside {{
      position: sticky;
      top: 28px;
      border-left: 1px solid var(--rule);
      padding-left: 16px;
      max-height: 78vh;
      overflow-y: auto;
    }}
    .toc-heading {{
      font-size: 12px;
      font-weight: 600;
      color: var(--ink-3);
      margin-bottom: 10px;
    }}
    .toc-link {{
      display: block;
      font-size: 12.5px;
      color: var(--ink-2);
      padding: 4px 0;
      line-height: 1.45;
    }}
    .toc-link.lvl-3 {{ padding-left: 12px; font-size: 12px; color: var(--ink-3); }}
    .toc-link:hover {{ color: var(--cobalt); text-decoration: none; }}

    /* Data Tables */
    .ledger-scroll {{
      overflow-x: auto;
      border: 1px solid var(--rule);
      border-radius: 6px;
      background: var(--sheet);
      margin: 16px 0;
    }}
    .ledger-table {{
      width: 100%;
      border-collapse: collapse;
      font-size: 13px;
      line-height: 1.55;
    }}
    .ledger-table th, .ledger-table td {{
      padding: 11px 14px;
      border-bottom: 1px solid var(--rule);
      text-align: left;
      vertical-align: top;
    }}
    .ledger-table th {{
      background: var(--rail);
      font-weight: 600;
      color: var(--ink);
      white-space: nowrap;
    }}
    .ledger-table tr:last-child td {{ border-bottom: none; }}

    .search-input {{
      border: 1px solid var(--rule);
      background: var(--sheet);
      padding: 7px 12px;
      border-radius: 5px;
      font-size: 13px;
      min-width: 240px;
    }}

    /* Mind Map Tree */
    .tree-branch {{
      margin-left: 20px;
      padding-left: 14px;
      border-left: 1px solid var(--rule);
      margin-top: 8px;
    }}
    .tree-btn {{
      padding: 5px 10px;
      border: 1px solid var(--rule);
      background: var(--sheet);
      border-radius: 4px;
      font-size: 13.5px;
      display: inline-flex;
      align-items: center;
      gap: 8px;
    }}
    .tree-btn:hover {{ border-color: var(--cobalt); }}

    .recipe-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
      gap: 18px;
      margin-top: 18px;
    }}
    .recipe-card {{
      border: 1px solid var(--rule);
      background: var(--sheet);
      border-radius: 8px;
      padding: 20px;
      display: flex;
      flex-direction: column;
      gap: 10px;
    }}
    .recipe-head {{
      display: flex;
      justify-content: space-between;
      align-items: baseline;
      gap: 10px;
      border-bottom: 1px solid var(--rule);
      padding-bottom: 10px;
    }}
    .recipe-slot {{
      font-size: 12px;
      font-weight: 600;
      color: var(--cobalt);
    }}
    .recipe-kcal {{
      font-family: var(--mono);
      font-size: 15px;
      font-weight: 700;
      color: var(--cobalt);
      font-variant-numeric: tabular-nums;
    }}
    .macro-pills {{
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
      font-family: var(--mono);
      font-size: 12px;
    }}
    .macro-pill {{
      background: var(--rail);
      padding: 3px 8px;
      border-radius: 4px;
      color: var(--ink-2);
    }}

    /* Offline Native Flashcards & Interactive Quiz */
    .fc-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
      gap: 16px;
    }}
    .fc-item {{
      border: 1px solid var(--rule);
      background: var(--sheet);
      border-radius: 8px;
      padding: 18px 20px;
      text-align: left;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 14px;
      min-height: 162px;
      transition: border-color 0.15s ease, background 0.15s ease;
    }}
    .fc-item:hover {{ border-color: var(--cobalt); }}
    .fc-item.flipped {{
      border-color: var(--cobalt);
      background: var(--cobalt-soft);
    }}
    .quiz-list {{
      display: flex;
      flex-direction: column;
      gap: 18px;
    }}
    .quiz-card {{
      border: 1px solid var(--rule);
      background: var(--sheet);
      border-radius: 8px;
      padding: 20px 22px;
    }}
    .quiz-q {{
      font-family: var(--serif);
      font-size: 16.5px;
      font-weight: 700;
      line-height: 1.55;
      margin-bottom: 14px;
    }}
    .quiz-opts {{
      display: flex;
      flex-direction: column;
      gap: 8px;
    }}
    .quiz-opt {{
      text-align: left;
      padding: 10px 14px;
      border: 1px solid var(--rule);
      border-radius: 6px;
      background: var(--paper);
      font-size: 14px;
      line-height: 1.5;
      display: flex;
      gap: 10px;
      align-items: flex-start;
    }}
    .quiz-opt:hover {{ border-color: var(--cobalt); }}
    .quiz-opt.correct {{
      border-color: #16A34A;
      background: rgba(22, 163, 74, 0.11);
      color: var(--ink);
      font-weight: 600;
    }}
    .quiz-opt.wrong {{
      border-color: #DC2626;
      background: rgba(220, 38, 38, 0.10);
      color: var(--ink-2);
    }}
    .quiz-hint {{
      margin-top: 12px;
      padding: 10px 13px;
      border-radius: 6px;
      font-size: 13px;
      background: var(--rail);
      color: var(--ink-2);
      border-left: 3px solid var(--cobalt);
    }}

    /* Signature Element: Persistent Acoustic Lecture Console */
    .lecture-dock {{
      position: fixed;
      left: 0;
      right: 0;
      bottom: 0;
      z-index: 80;
      background: var(--sheet);
      border-top: 1px solid var(--rule);
      padding: 10px 24px;
      display: grid;
      grid-template-columns: minmax(180px, 260px) auto minmax(180px, 1fr) auto;
      align-items: center;
      gap: 18px;
    }}
    .dock-title {{
      font-size: 13px;
      font-weight: 600;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }}
    .dock-sub {{
      font-size: 11.5px;
      color: var(--ink-2);
    }}
    .dock-controls {{
      display: flex;
      align-items: center;
      gap: 8px;
    }}
    .play-trigger {{
      background: var(--cobalt);
      color: #FFFFFF;
      padding: 6px 14px;
      border-radius: 4px;
      font-size: 12.5px;
      font-weight: 600;
      min-width: 72px;
    }}
    [data-theme="night"] .play-trigger {{ color: #0B0F17; }}
    .scrubber-wrap {{
      display: flex;
      align-items: center;
      gap: 12px;
    }}
    .timecode {{
      font-family: var(--mono);
      font-size: 12px;
      font-variant-numeric: tabular-nums;
      color: var(--ink-2);
      white-space: nowrap;
    }}
    .scrubber {{
      width: 100%;
      accent-color: var(--cobalt);
      cursor: pointer;
    }}

    @media (max-width: 960px) {{
      .desk-shell {{ grid-template-columns: 1fr; }}
      .spine-rail {{
        position: static;
        height: auto;
        padding: 20px;
        border-right: none;
        border-bottom: 1px solid var(--rule);
      }}
      .study-stage {{ padding: 24px 18px 130px; }}
      .monograph-grid {{ grid-template-columns: 1fr; }}
      .toc-aside {{ display: none; }}
      .curriculum-row {{ grid-template-columns: 1fr; gap: 8px; }}
      .lecture-dock {{ grid-template-columns: 1fr; gap: 8px; padding: 10px 16px; }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      * {{ transition: none !important; scroll-behavior: auto !important; }}
    }}
  </style>
</head>
<body>
  <div class="desk-shell">
    <aside class="spine-rail">
      <div>
        <div class="spine-domain" id="spDomain"></div>
        <div class="spine-title" id="spTitle"></div>
        <p class="spine-sub" id="spSub"></p>
        <nav class="spine-nav" id="spNav" aria-label="课程模块导航"></nav>
      </div>
      <div class="spine-meta" id="spMeta"></div>
    </aside>

    <main class="study-stage" id="stageMain"></main>
  </div>

  <footer class="lecture-dock" id="lectureDock" style="display:none;"></footer>

  <script>
    const PORTAL = {payload_json};

    const SECTIONS = [
      {{ id: "desk", label: "学习总览与四阶路线", count: "4 阶" }},
      ...(PORTAL.recipe_poster || (PORTAL.recipes && PORTAL.recipes.length) ? [{{ id: "recipes", label: "一图流菜谱与快手卡", count: String((PORTAL.recipes && PORTAL.recipes.length) ? PORTAL.recipes.length + " 道" : "1 图") }}] : []),
      {{ id: "visuals", label: "全景图解与故事漫画", count: String(PORTAL.visual_count || ((PORTAL.infographic ? 1 : 0) + (PORTAL.mindmap ? 1 : 0) + (PORTAL.comic ? 1 : 0))) }},
      {{ id: "media", label: "视频精讲与演示课件", count: String(PORTAL.media_count || ((PORTAL.video ? 1 : 0) + (PORTAL.slides_pdf ? 1 : 0))) }},
      {{ id: "tutorials", label: "交互式专题指南", count: String(PORTAL.tutorial_count || PORTAL.tutorials.length || "") }},
      {{ id: "reports", label: "深度精读与实战手册", count: String(PORTAL.reports.length) }},
      {{ id: "ledger", label: PORTAL.ledger_label || "核心数据对比速查表", count: PORTAL.table_rows.length > 1 ? String(PORTAL.table_rows.length - 1) : "" }},
      {{ id: "recall", label: "闯关自测与资料库", count: String(PORTAL.sources.length) }}
    ];

    let state = {{
      theme: "day",
      section: "desk",
      tutIdx: 0,
      visTab: PORTAL.infographic ? "infographic" : "mindmap",
      zoom: 100,
      mediaTab: PORTAL.video ? "video" : "slides",
      repIdx: 0,
      tableFilter: "",
      recallTab: ((PORTAL.quiz_parsed && PORTAL.quiz_parsed.length) || PORTAL.quiz_html) ? "quiz" : ((PORTAL.flashcards_parsed.length || PORTAL.flashcards_html) ? "flashcards" : "sources"),
      mmSearch: "",
      mmFolded: {{}},
      fcFlipped: {{}},
      quizPicked: {{}}
    }};

    function esc(s) {{
      return String(s == null ? "" : s)
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;")
        .replace(/"/g, "&quot;");
    }}

    function fmtTime(sec) {{
      if (!sec || !isFinite(sec)) return "00:00";
      const m = Math.floor(sec / 60);
      const s = Math.floor(sec % 60);
      return (m < 10 ? "0" + m : m) + ":" + (s < 10 ? "0" + s : s);
    }}

    function goSection(secId, subKey, subVal) {{
      state.section = secId;
      if (subKey) state[subKey] = subVal;
      renderStage();
      renderSpineNav();
      window.scrollTo({{ top: 0, behavior: "smooth" }});
    }}

    function initSpineAndDock() {{
      document.getElementById("spDomain").textContent = PORTAL.domain_tag;
      document.getElementById("spTitle").textContent = PORTAL.title;
      document.getElementById("spSub").textContent = PORTAL.subtitle;

      const meta = document.getElementById("spMeta");
      let metaHtml = '<button type="button" class="action-btn" id="themeSwitchBtn">切换夜间深色研读</button>';
      if (PORTAL.studio_url) {{
        metaHtml += '<a class="action-btn solid" href="' + esc(PORTAL.studio_url) + '" target="_blank" rel="noopener">打开云端 NotebookLM Studio</a>';
      }}
      if (PORTAL.gemini_url) {{
        metaHtml += '<a class="action-btn" href="' + esc(PORTAL.gemini_url) + '" target="_blank" rel="noopener">在 Gemini 对话中引用此库</a>';
      }}
      meta.innerHTML = metaHtml;
      document.getElementById("themeSwitchBtn").addEventListener("click", function () {{
        state.theme = state.theme === "day" ? "night" : "day";
        document.documentElement.setAttribute("data-theme", state.theme === "night" ? "night" : "");
        this.textContent = state.theme === "night" ? "切换纸质浅色研读" : "切换夜间深色研读";
      }});

      if (PORTAL.audio) {{
        const dock = document.getElementById("lectureDock");
        dock.style.display = "grid";
        dock.innerHTML =
          '<div><div class="dock-title">双人深潜伴学播客讲堂</div><div class="dock-sub">切换任意章节时音频持续伴学</div></div>' +
          '<div class="dock-controls">' +
            '<button type="button" class="chip-btn" id="audBack15">-15s</button>' +
            '<button type="button" class="play-trigger" id="audPlayBtn">播放讲堂</button>' +
            '<button type="button" class="chip-btn" id="audFwd15">+15s</button>' +
          '</div>' +
          '<div class="scrubber-wrap">' +
            '<span class="timecode" id="audCur">00:00</span>' +
            '<input type="range" class="scrubber" id="audScrub" min="0" max="1000" value="0" aria-label="音频进度" />' +
            '<span class="timecode" id="audDur">21:15</span>' +
          '</div>' +
          '<div class="switcher" id="audRates">' +
            [1.0, 1.25, 1.5, 2.0].map(function (r) {{
              return '<button type="button" class="chip-btn"' + (r === 1.0 ? ' style="border-color:var(--cobalt);color:var(--cobalt);font-weight:600;"' : '') + ' data-rate="' + r + '">' + r + 'x</button>';
            }}).join("") +
          '</div>' +
          '<audio id="audEl" preload="metadata" src="' + esc(PORTAL.audio) + '" style="display:none;"></audio>';

        const aud = document.getElementById("audEl");
        const playBtn = document.getElementById("audPlayBtn");
        const scrub = document.getElementById("audScrub");
        const curEl = document.getElementById("audCur");
        const durEl = document.getElementById("audDur");

        playBtn.addEventListener("click", function () {{
          if (aud.paused) {{ aud.play(); }} else {{ aud.pause(); }}
        }});
        aud.addEventListener("play", function () {{ playBtn.textContent = "暂停"; }});
        aud.addEventListener("pause", function () {{ playBtn.textContent = "播放讲堂"; }});
        aud.addEventListener("loadedmetadata", function () {{ durEl.textContent = fmtTime(aud.duration); }});
        aud.addEventListener("timeupdate", function () {{
          curEl.textContent = fmtTime(aud.currentTime);
          if (aud.duration) scrub.value = String(Math.round((aud.currentTime / aud.duration) * 1000));
        }});
        scrub.addEventListener("input", function () {{
          if (aud.duration) aud.currentTime = (Number(scrub.value) / 1000) * aud.duration;
        }});
        document.getElementById("audBack15").addEventListener("click", function () {{ aud.currentTime = Math.max(0, aud.currentTime - 15); }});
        document.getElementById("audFwd15").addEventListener("click", function () {{ if (aud.duration) aud.currentTime = Math.min(aud.duration, aud.currentTime + 15); }});
        dock.querySelectorAll("[data-rate]").forEach(function (b) {{
          b.addEventListener("click", function () {{
            aud.playbackRate = Number(b.getAttribute("data-rate"));
            dock.querySelectorAll("[data-rate]").forEach(function (x) {{ x.removeAttribute("style"); }});
            b.setAttribute("style", "border-color:var(--cobalt);color:var(--cobalt);font-weight:600;");
          }});
        }});
      }}
    }}

    function renderSpineNav() {{
      const nav = document.getElementById("spNav");
      nav.innerHTML = SECTIONS.map(function (s) {{
        return '<button type="button" class="nav-item' + (state.section === s.id ? ' active' : '') + '" data-sec="' + s.id + '">' +
          '<span>' + esc(s.label) + '</span>' +
          (s.count ? '<span class="nav-count">' + esc(s.count) + '</span>' : '') +
        '</button>';
      }}).join("");
      nav.querySelectorAll("[data-sec]").forEach(function (b) {{
        b.addEventListener("click", function () {{ goSection(b.getAttribute("data-sec")); }});
      }});
    }}

    function renderDeskView() {{
      const modalityCount = PORTAL.total_modalities || (
        (PORTAL.infographic ? 1 : 0) + (PORTAL.mindmap ? 1 : 0) + (PORTAL.comic ? 1 : 0) +
        (PORTAL.audio ? 1 : 0) + (PORTAL.video ? 1 : 0) + (PORTAL.slides_pdf ? 1 : 0) +
        (PORTAL.tutorials.length ? 1 : 0) + (PORTAL.reports.length ? 1 : 0) +
        (PORTAL.table_rows.length > 1 ? 1 : 0) +
        ((PORTAL.flashcards_html || PORTAL.flashcards_parsed.length) ? 1 : 0) +
        (((PORTAL.quiz_parsed && PORTAL.quiz_parsed.length) || PORTAL.quiz_html) ? 1 : 0));

      return '' +
        '<header class="stage-header">' +
          '<h1>' + esc(PORTAL.title) + '</h1>' +
          '<p class="stage-lead">本学习书桌将专属 Gemini Notebook 整理的一手权威资料、通俗精读手册与全部本地多模态学习内容汇总在同一书脊目录之下。建议顺着下方四阶路径，从建立整体直觉一路走到实战应用与自测巩固。</p>' +
        '</header>' +

        '<section class="inventory-strip" aria-label="本地知识资产统计">' +
          '<div class="inv-metric"><span class="inv-num">' + modalityCount + '</span><span class="inv-label">已融合教学模态</span></div>' +
          '<div class="inv-metric"><span class="inv-num">' + PORTAL.reports.length + '</span><span class="inv-label">精读指南与实战手册</span></div>' +
          '<div class="inv-metric"><span class="inv-num">' + Math.max(0, PORTAL.table_rows.length - 1) + '</span><span class="inv-label">核心数据速查条目</span></div>' +
          '<div class="inv-metric"><span class="inv-num">' + PORTAL.sources.length + '</span><span class="inv-label">清洗入库一手文献</span></div>' +
        '</section>' +

        '<section class="curriculum-list" aria-label="由浅入深四阶学习路径">' +
          '<div class="curriculum-row">' +
            '<div class="step-ord">第一阶 · 破冰</div>' +
            '<div class="step-body">' +
              '<h2>建立全局直觉与避坑常识</h2>' +
              '<p>先用一张全景信息图和可展开收起的思维导图看清核心脉络，再通过轻松的四幕故事漫画记住新手最容易踩的常见误区。</p>' +
              '<div class="modality-links">' +
                (PORTAL.infographic ? '<button type="button" class="chip-btn" data-go="visuals" data-subk="visTab" data-subv="infographic">浏览核心全景信息图</button>' : '') +
                (PORTAL.mindmap ? '<button type="button" class="chip-btn" data-go="visuals" data-subk="visTab" data-subv="mindmap">展开交互式知识脑图</button>' : '') +
                (PORTAL.comic ? '<button type="button" class="chip-btn" data-go="visuals" data-subk="visTab" data-subv="comic">阅读四幕故事避坑漫画</button>' : '') +
              '</div>' +
            '</div>' +
            '<button type="button" class="action-btn" data-go="visuals">进入图解室</button>' +
          '</div>' +

          '<div class="curriculum-row">' +
            '<div class="step-ord">第二阶 · 串讲</div>' +
            '<div class="step-body">' +
              '<h2>视听双通道串讲与图文课件</h2>' +
              '<p>观看可视化讲解视频理清核心脉络，开启底部双人伴学播客边听边看，配合结构化图文演示课件掌握关键方法。</p>' +
              '<div class="modality-links">' +
                (PORTAL.video ? '<button type="button" class="chip-btn" data-go="media" data-subk="mediaTab" data-subv="video">播放可视化讲解视频</button>' : '') +
                (PORTAL.slides_pdf ? '<button type="button" class="chip-btn" data-go="media" data-subk="mediaTab" data-subv="slides">浏览图文演示课件</button>' : '') +
                (PORTAL.slides_pptx ? '<a class="chip-btn" href="' + esc(PORTAL.slides_pptx) + '" download>下载可编辑 PPTX</a>' : '') +
              '</div>' +
            '</div>' +
            '<button type="button" class="action-btn" data-go="media">进入放映厅</button>' +
          '</div>' +

          '<div class="curriculum-row">' +
            '<div class="step-ord">第三阶 · 实战</div>' +
            '<div class="step-body">' +
              '<h2>实操指南、一图流速查与数据对比</h2>' +
              '<p>结合一图流实战卡片、交互式专题网页、70 字符舒适宽度的精读手册与可实时搜索的数据速查表，把知识直接变成每天能用的行动方案。</p>' +
              '<div class="modality-links">' +
                ((PORTAL.recipe_poster || (PORTAL.recipes && PORTAL.recipes.length)) ? '<button type="button" class="chip-btn" style="border-color:var(--cobalt);color:var(--cobalt);font-weight:600;" data-go="recipes">查看一图流实战菜谱</button>' : '') +
                (PORTAL.tutorials.length ? '<button type="button" class="chip-btn" data-go="tutorials">打开交互式专题指南</button>' : '') +
                '<button type="button" class="chip-btn" data-go="reports">阅读深度精读手册</button>' +
                '<button type="button" class="chip-btn" data-go="ledger">检索核心数据速查表</button>' +
              '</div>' +
            '</div>' +
            '<button type="button" class="action-btn" data-go="reports">进入专著室</button>' +
          '</div>' +

          '<div class="curriculum-row">' +
            '<div class="step-ord">第四阶 · 闭环</div>' +
            '<div class="step-body">' +
              '<h2>翻卡记忆、情景闯关自测与一手资料溯源</h2>' +
              '<p>通过高频重点记忆闪卡与贴近真实生活场景的自测题检验掌握程度，并可随时查阅本地归档的一手权威指南与资料。</p>' +
              '<div class="modality-links">' +
                (((PORTAL.quiz_parsed && PORTAL.quiz_parsed.length) || PORTAL.quiz_html) ? '<button type="button" class="chip-btn" data-go="recall" data-subk="recallTab" data-subv="quiz">开始情景闯关自测</button>' : '') +
                ((PORTAL.flashcards_html || PORTAL.flashcards_parsed.length) ? '<button type="button" class="chip-btn" data-go="recall" data-subk="recallTab" data-subv="flashcards">练习核心记忆闪卡</button>' : '') +
                '<button type="button" class="chip-btn" data-go="recall" data-subk="recallTab" data-subv="sources">查阅一手文献档案库</button>' +
              '</div>' +
            '</div>' +
            '<button type="button" class="action-btn" data-go="recall">进入自测室</button>' +
          '</div>' +
        '</section>';
    }}

    function renderRecipesView() {{
      const posterBlock = PORTAL.recipe_poster
        ? '<div style="border:1px solid var(--rule); border-radius:8px; background:var(--sheet); padding:16px; margin-bottom:24px;">' +
            '<div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:12px;">' +
              '<strong>一图流实战菜谱速查海报（可保存打印贴冰箱）</strong>' +
              '<a class="action-btn solid" href="' + esc(PORTAL.recipe_poster) + '" download>保存高清菜谱大图</a>' +
            '</div>' +
            '<img src="' + esc(PORTAL.recipe_poster) + '" alt="一图流实战菜谱海报" style="width:100%; height:auto; border-radius:6px; display:block;" />' +
          '</div>'
        : '';
      const cardsBlock = (PORTAL.recipes && PORTAL.recipes.length)
        ? '<div class="recipe-grid">' + PORTAL.recipes.map(function (r) {{
            return '<article class="recipe-card">' +
              '<div class="recipe-head">' +
                '<div><div class="recipe-slot">' + esc(r.slot) + '</div><h3 style="font-family:var(--serif);font-size:17.5px;margin-top:2px;">' + esc(r.title) + '</h3></div>' +
                '<span class="recipe-kcal">' + esc(r.kcal) + ' kcal</span>' +
              '</div>' +
              '<div class="macro-pills">' +
                '<span class="macro-pill">蛋白质 ' + esc(r.protein_g) + 'g</span>' +
                '<span class="macro-pill">碳水 ' + esc(r.carbs_g) + 'g</span>' +
                '<span class="macro-pill">脂肪 ' + esc(r.fat_g) + 'g</span>' +
                '<span class="macro-pill">' + esc(r.time_min) + ' 分钟</span>' +
              '</div>' +
              '<p style="font-size:13px;color:var(--ink-2);"><strong>配料：</strong>' + esc(r.ingredients) + '</p>' +
              '<ol style="padding-left:18px;font-size:13px;color:var(--ink);display:flex;flex-direction:column;gap:4px;">' +
                (r.steps || []).map(function (st) {{ return '<li>' + esc(st) + '</li>'; }}).join("") +
              '</ol>' +
              '<div style="font-size:12.5px;color:var(--cobalt);background:var(--cobalt-soft);padding:7px 10px;border-radius:5px;margin-top:auto;">' + esc(r.highlight) + '</div>' +
            '</article>';
          }}).join("") + '</div>'
        : '';
      return '<header class="stage-header"><h1>一图流实战菜谱与 15 分钟快手食谱卡</h1><p class="stage-lead">按照 211 平衡餐盘精确配比到克数与三大营养素，告别寡淡水煮菜，15 分钟做出高蛋白美味减脂餐。</p></header>' +
        posterBlock + cardsBlock;
    }}

    function renderTutorialsView() {{
      if (!PORTAL.tutorials.length) {{
        return '<header class="stage-header"><h1>交互式实战教程</h1><p class="stage-lead">当前目录未包含独立 HTML 教程文件（可在上方其他模块直接交互浏览脑图、报告与选型表）。</p></header>';
      }}
      const cur = PORTAL.tutorials[state.tutIdx] || PORTAL.tutorials[0];
      return '' +
        '<header class="stage-header"><h1>交互式专题学习指南</h1><p class="stage-lead">在同一窗口无缝切换深精定制交互实验台与 Gemini Notebook Sites 生成版教程站点。</p></header>' +
        '<div class="subbar">' +
          '<div class="switcher">' +
            PORTAL.tutorials.map(function (t, i) {{
              return '<button type="button" class="sw-btn' + (i === state.tutIdx ? ' active' : '') + '" data-tut="' + i + '">' + esc(t.name) + '</button>';
            }}).join("") +
          '</div>' +
          '<a class="action-btn" href="' + esc(cur.rel) + '" target="_blank" rel="noopener">在新标签页全屏打开</a>' +
        '</div>' +
        '<iframe class="sheet-frame" src="' + esc(cur.rel) + '" title="' + esc(cur.name) + '"></iframe>';
    }}

    function renderTree(node, path) {{
      if (!node) return "";
      const name = node.name || node.title || "节点";
      const kids = node.children || [];
      const kw = state.mmSearch.trim().toLowerCase();
      const matchSelf = !kw || name.toLowerCase().indexOf(kw) !== -1;
      const kidBlocks = kids.map(function (c, i) {{ return renderTree(c, path + "." + i); }}).filter(Boolean);
      if (kw && !matchSelf && !kidBlocks.length) return "";
      const folded = !kw && state.mmFolded[path];
      const prefix = kids.length ? (folded ? "+ " : "− ") : "· ";
      return '<div class="tree-branch">' +
        '<button type="button" class="tree-btn" data-tpath="' + esc(path) + '">' +
          '<span>' + prefix + esc(name) + '</span>' +
          (kids.length ? '<span class="nav-count">' + kids.length + '</span>' : '') +
        '</button>' +
        (!folded && kidBlocks.length ? '<div>' + kidBlocks.join("") + '</div>' : '') +
      '</div>';
    }}

    function renderVisualsView() {{
      let inner = "";
      if (state.visTab === "infographic" && PORTAL.infographic) {{
        const isDataUri = PORTAL.infographic.indexOf("data:") === 0;
        inner = '<div style="display:flex; flex-wrap:wrap; align-items:center; justify-content:space-between; gap:12px; margin-bottom:14px;">' +
          '<div style="display:flex; align-items:center; gap:12px; font-size:13px;">' +
            '<span>图纸缩放：<strong style="font-family:var(--mono);">' + state.zoom + '%</strong></span>' +
            '<input type="range" id="imgZoom" min="50" max="220" step="10" value="' + state.zoom + '" />' +
          '</div>' +
          (!isDataUri ? '<a class="action-btn" href="' + esc(PORTAL.infographic) + '" target="_blank" rel="noopener">打开原始高分大图</a>' : '') +
        '</div>' +
        '<div style="overflow:auto; border:1px solid var(--rule); border-radius:6px; background:var(--sheet); padding:16px;">' +
          '<img src="' + esc(PORTAL.infographic) + '" alt="核心全景信息图" style="width:' + state.zoom + '%; max-width:none; height:auto; display:block;" />' +
        '</div>';
      }} else if (state.visTab === "comic" && PORTAL.comic) {{
        inner = '<div style="margin-bottom:12px; text-align:right;"><a class="action-btn" href="' + esc(PORTAL.comic) + '" target="_blank" rel="noopener">独立窗口阅读漫画 PDF</a></div>' +
          '<iframe class="sheet-frame" src="' + esc(PORTAL.comic) + '" title="四幕故事避坑漫画"></iframe>';
      }} else if (PORTAL.mindmap) {{
        inner = '<div style="display:flex; flex-wrap:wrap; gap:10px; align-items:center; margin-bottom:14px;">' +
          '<input type="text" class="search-input" id="mmFilter" placeholder="输入关键词筛选脑图分支..." value="' + esc(state.mmSearch) + '" />' +
          '<button type="button" class="action-btn" id="mmOpenAll">展开全部分支</button>' +
        '</div>' +
        '<div style="padding:4px 0 20px;">' + renderTree(PORTAL.mindmap, "0") + '</div>';
      }} else {{
        inner = '<p class="stage-lead">当前目录暂无该项视觉产物。</p>';
      }}

      return '' +
        '<header class="stage-header"><h1>全景信息图、知识脑图与故事漫画</h1><p class="stage-lead">通过一图看懂的全景图、可展开的层级知识树与趣味故事漫画，轻松掌握核心脉络与避坑要点。</p></header>' +
        '<div class="subbar"><div class="switcher">' +
          (PORTAL.infographic ? '<button type="button" class="sw-btn' + (state.visTab === "infographic" ? ' active' : '') + '" data-vtab="infographic">核心全景信息图</button>' : '') +
          (PORTAL.mindmap ? '<button type="button" class="sw-btn' + (state.visTab === "mindmap" ? ' active' : '') + '" data-vtab="mindmap">可折叠知识体系脑图</button>' : '') +
          (PORTAL.comic ? '<button type="button" class="sw-btn' + (state.visTab === "comic" ? ' active' : '') + '" data-vtab="comic">四幕故事避坑漫画</button>' : '') +
        '</div></div>' + inner;
    }}

    function renderMediaView() {{
      let body = "";
      if (state.mediaTab === "video" && PORTAL.video) {{
        body = '<video controls preload="metadata" src="' + esc(PORTAL.video) + '" style="width:100%; max-height:74vh; border:1px solid var(--rule); border-radius:6px; background:#0B0E14;"></video>';
      }} else if (PORTAL.slides_pdf) {{
        body = '<iframe class="sheet-frame" src="' + esc(PORTAL.slides_pdf) + '" title="培训讲义课件"></iframe>';
      }} else {{
        body = '<p class="stage-lead">本地完整版门户（index.html）已直连视频 MP4 与讲义 PDF/PPTX 文件，在本地浏览器打开即可流畅播放与下载。</p>';
      }}

      return '' +
        '<header class="stage-header"><h1>可视化讲解视频与图文演示课件</h1><p class="stage-lead">用精炼动画串联核心知识点，配套完整可下载的 PDF 与可编辑 PPTX 演示课件。</p></header>' +
        '<div class="subbar">' +
          '<div class="switcher">' +
            (PORTAL.video ? '<button type="button" class="sw-btn' + (state.mediaTab === "video" ? ' active' : '') + '" data-mtab="video">可视化精讲视频</button>' : '') +
            (PORTAL.slides_pdf ? '<button type="button" class="sw-btn' + (state.mediaTab === "slides" ? ' active' : '') + '" data-mtab="slides">图文演示课件 (PDF)</button>' : '') +
          '</div>' +
          '<div style="display:flex; gap:8px;">' +
            (PORTAL.slides_pptx ? '<a class="action-btn solid" href="' + esc(PORTAL.slides_pptx) + '" download>下载可编辑 PPTX 课件</a>' : '') +
            (PORTAL.slides_pdf ? '<a class="action-btn" href="' + esc(PORTAL.slides_pdf) + '" target="_blank" rel="noopener">新窗口阅读 PDF</a>' : '') +
          '</div>' +
        '</div>' + body;
    }}

    function renderReportsView() {{
      if (!PORTAL.reports.length) return '<header class="stage-header"><h1>深度精读与实战手册</h1><p class="stage-lead">暂无报告文件。</p></header>';
      const cur = PORTAL.reports[state.repIdx] || PORTAL.reports[0];
      const tocHtml = (cur.toc && cur.toc.length)
        ? '<aside class="toc-aside"><div class="toc-heading">本篇章节大纲</div>' +
            cur.toc.map(function (item) {{
              return '<a class="toc-link lvl-' + item.level + '" href="#' + esc(item.id) + '">' + esc(item.title) + '</a>';
            }}).join("") +
          '</aside>'
        : '';

      return '' +
        '<header class="stage-header"><h1>深度精读指南与落地实战手册</h1><p class="stage-lead">遵循 70 字符最佳阅读行宽排版，右侧大纲可直达任意小节。</p></header>' +
        '<div class="subbar">' +
          '<div class="switcher">' +
            PORTAL.reports.map(function (r, i) {{
              return '<button type="button" class="sw-btn' + (i === state.repIdx ? ' active' : '') + '" data-rep="' + i + '">' + esc(r.display) + '</button>';
            }}).join("") +
          '</div>' +
          (cur.rel ? '<a class="action-btn" href="' + esc(cur.rel) + '" target="_blank" rel="noopener">打开原始 Markdown</a>' : '') +
        '</div>' +
        '<div class="monograph-grid">' +
          '<article class="monograph-prose">' + cur.html + '</article>' +
          tocHtml +
        '</div>';
    }}

    function renderLedgerView() {{
      if (!PORTAL.table_rows || PORTAL.table_rows.length < 2) {{
        return '<header class="stage-header"><h1>核心数据对比速查表</h1><p class="stage-lead">暂无表格数据。</p></header>';
      }}
      const hdr = PORTAL.table_rows[0];
      const kw = state.tableFilter.trim().toLowerCase();
      const rows = PORTAL.table_rows.slice(1).filter(function (r) {{
        return !kw || r.join(" ").toLowerCase().indexOf(kw) !== -1;
      }});

      return '' +
        '<header class="stage-header"><h1>核心数据与营养/指标对比速查表</h1><p class="stage-lead">直接解析自本地数据表（Excel / CSV），支持按分类、关键词、数值指标与使用场景实时搜索过滤。</p></header>' +
        '<div class="subbar">' +
          '<input type="text" class="search-input" id="ledgerInput" placeholder="输入名称、分类或关键词实时筛选（如：优质蛋白、慢升糖主食、高饱腹）..." value="' + esc(state.tableFilter) + '" style="flex:1; max-width:460px;" />' +
          '<div style="display:flex; align-items:center; gap:12px;">' +
            '<span class="nav-count">匹配 ' + rows.length + ' / ' + (PORTAL.table_rows.length - 1) + ' 项</span>' +
            (PORTAL.datatable_rel ? '<a class="action-btn solid" href="' + esc(PORTAL.datatable_rel) + '" download>下载原始数据表</a>' : '') +
          '</div>' +
        '</div>' +
        '<div class="ledger-scroll"><table class="ledger-table">' +
          '<thead><tr>' + hdr.map(function (h) {{ return '<th>' + esc(h) + '</th>'; }}).join("") + '</tr></thead>' +
          '<tbody>' + rows.map(function (r) {{
            return '<tr>' + hdr.map(function (_, i) {{
              return '<td>' + (i <= 1 ? '<strong>' + esc(r[i] || "") + '</strong>' : esc(r[i] || "")) + '</td>';
            }}).join("") + '</tr>';
          }}).join("") + '</tbody>' +
        '</table></div>';
    }}

    function renderRecallView() {{
      const hasQuiz = Boolean((PORTAL.quiz_parsed && PORTAL.quiz_parsed.length) || PORTAL.quiz_html);
      const hasFc = Boolean((PORTAL.flashcards_parsed && PORTAL.flashcards_parsed.length) || PORTAL.flashcards_html);
      let content = "";
      if (state.recallTab === "quiz" && PORTAL.quiz_parsed && PORTAL.quiz_parsed.length) {{
        let answered = 0, correctCnt = 0;
        PORTAL.quiz_parsed.forEach(function (q, qi) {{
          if (state.quizPicked[qi] !== undefined) {{
            answered++;
            if (state.quizPicked[qi] === q.answer) correctCnt++;
          }}
        }});
        const letters = ["A", "B", "C", "D", "E"];
        content =
          '<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:16px;font-size:13.5px;">' +
            '<span>生活情景实战闯关（离线即点即判 · 共 <strong>' + PORTAL.quiz_parsed.length + '</strong> 题）</span>' +
            '<span style="font-family:var(--mono);color:var(--cobalt);font-weight:700;">当前得分：' + correctCnt + ' / ' + PORTAL.quiz_parsed.length + '（已作答 ' + answered + ' 题）</span>' +
          '</div>' +
          '<div class="quiz-list">' +
            PORTAL.quiz_parsed.map(function (q, qi) {{
              const picked = state.quizPicked[qi];
              const done = picked !== undefined;
              return '<article class="quiz-card">' +
                '<div class="quiz-q"><span style="font-family:var(--mono);color:var(--cobalt);margin-right:8px;">Q' + (qi + 1) + '.</span>' + esc(q.question) + '</div>' +
                '<div class="quiz-opts">' +
                  q.options.map(function (opt, oi) {{
                    let cls = "quiz-opt";
                    let badge = letters[oi] || String(oi + 1);
                    if (done) {{
                      if (oi === q.answer) {{ cls += " correct"; badge = "✓ " + badge; }}
                      else if (oi === picked) {{ cls += " wrong"; badge = "✗ " + badge; }}
                    }}
                    return '<button type="button" class="' + cls + '" data-qz="' + qi + ':' + oi + '">' +
                      '<span style="font-family:var(--mono);font-weight:700;min-width:34px;color:var(--cobalt);">' + esc(badge) + '</span>' +
                      '<span>' + esc(opt) + '</span>' +
                    '</button>';
                  }}).join("") +
                '</div>' +
                (done && q.hint ? '<div class="quiz-hint"><strong>科学解析：</strong>' + esc(q.hint) + '</div>' : '') +
              '</article>';
            }}).join("") +
          '</div>';
      }} else if (state.recallTab === "quiz" && PORTAL.quiz_html) {{
        content = '<iframe class="sheet-frame" src="' + esc(PORTAL.quiz_html) + '" title="情景闯关自测"></iframe>';
      }} else if (state.recallTab === "flashcards" && PORTAL.flashcards_parsed && PORTAL.flashcards_parsed.length) {{
        const flippedCount = Object.keys(state.fcFlipped).filter(function (k) {{ return state.fcFlipped[k]; }}).length;
        content =
          '<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:14px;font-size:13.5px;color:var(--ink-2);">' +
            '<span>点击任意卡片翻转查看原理解析（离线全量收录 <strong>' + PORTAL.flashcards_parsed.length + '</strong> 张高频记忆卡）：</span>' +
            '<span style="font-family:var(--mono);color:var(--cobalt);font-weight:600;">已翻阅 ' + flippedCount + ' / ' + PORTAL.flashcards_parsed.length + ' 张</span>' +
          '</div>' +
          '<div class="fc-grid">' +
          PORTAL.flashcards_parsed.map(function (c, idx) {{
            const flipped = Boolean(state.fcFlipped[idx]);
            return '<button type="button" class="fc-item' + (flipped ? ' flipped' : '') + '" data-fc="' + idx + '">' +
              '<div>' +
                '<div style="font-family:var(--mono);font-size:11px;color:var(--cobalt);font-weight:700;margin-bottom:6px;">CARD #' + (idx + 1 < 10 ? '0' + (idx + 1) : (idx + 1)) + (flipped ? ' · 答案与解析' : ' · 核心问题') + '</div>' +
                '<div style="font-size:14.2px; line-height:1.6; font-weight:' + (flipped ? '500' : '600') + '; color:var(--ink);">' +
                  esc(flipped ? c.back : c.front) +
                '</div>' +
              '</div>' +
              '<div class="nav-count" style="color:var(--cobalt);font-weight:600;">' + (flipped ? '↺ 点击翻回问题' : '☞ 点击翻转查看答案') + '</div>' +
            '</button>';
          }}).join("") + '</div>';
      }} else if (state.recallTab === "flashcards" && PORTAL.flashcards_html) {{
        content = '<iframe class="sheet-frame" src="' + esc(PORTAL.flashcards_html) + '" title="核心概念记忆闪卡"></iframe>';
      }} else {{
        content = '<div class="ledger-scroll"><table class="ledger-table">' +
          '<thead><tr><th>整理入库的一手权威指南与核心参考资料</th><th>类型</th><th>体积</th><th>本地查看</th></tr></thead>' +
          '<tbody>' + PORTAL.sources.map(function (s) {{
            return '<tr><td>' + esc(s.name) + '</td><td><code>' + esc(s.ext) + '</code></td><td style="font-family:var(--mono);">' + s.size_kb + ' KB</td><td>' +
              (s.rel ? '<a href="' + esc(s.rel) + '" target="_blank" rel="noopener">打开原件</a>' : '已归档') + '</td></tr>';
          }}).join("") + '</tbody></table></div>';
      }}

      return '' +
        '<header class="stage-header"><h1>主动回忆自测与一手资料档案库</h1><p class="stage-lead">完成情景闯关自测与重点记忆闪卡（100% 离线原生交互），并可随时翻阅全部入库的一手权威资料。</p></header>' +
        '<div class="subbar"><div class="switcher">' +
          (hasQuiz ? '<button type="button" class="sw-btn' + (state.recallTab === "quiz" ? ' active' : '') + '" data-rtab="quiz">情景闯关自测' + (PORTAL.quiz_parsed && PORTAL.quiz_parsed.length ? ' (' + PORTAL.quiz_parsed.length + '题)' : '') + '</button>' : '') +
          (hasFc ? '<button type="button" class="sw-btn' + (state.recallTab === "flashcards" ? ' active' : '') + '" data-rtab="flashcards">核心记忆闪卡' + (PORTAL.flashcards_parsed && PORTAL.flashcards_parsed.length ? ' (' + PORTAL.flashcards_parsed.length + '张)' : '') + '</button>' : '') +
          '<button type="button" class="sw-btn' + (state.recallTab === "sources" ? ' active' : '') + '" data-rtab="sources">一手文献档案库 (' + PORTAL.sources.length + ')</button>' +
        '</div></div>' + content;
    }}

    function renderStage() {{
      const stage = document.getElementById("stageMain");
      if (state.section === "desk") stage.innerHTML = renderDeskView();
      else if (state.section === "recipes") stage.innerHTML = renderRecipesView();
      else if (state.section === "tutorials") stage.innerHTML = renderTutorialsView();
      else if (state.section === "visuals") stage.innerHTML = renderVisualsView();
      else if (state.section === "media") stage.innerHTML = renderMediaView();
      else if (state.section === "reports") stage.innerHTML = renderReportsView();
      else if (state.section === "ledger") stage.innerHTML = renderLedgerView();
      else stage.innerHTML = renderRecallView();

      stage.querySelectorAll("[data-go]").forEach(function (b) {{
        b.addEventListener("click", function () {{
          goSection(b.getAttribute("data-go"), b.getAttribute("data-subk"), b.getAttribute("data-subv"));
        }});
      }});
      stage.querySelectorAll("[data-tut]").forEach(function (b) {{
        b.addEventListener("click", function () {{ state.tutIdx = Number(b.getAttribute("data-tut")); renderStage(); }});
      }});
      stage.querySelectorAll("[data-vtab]").forEach(function (b) {{
        b.addEventListener("click", function () {{ state.visTab = b.getAttribute("data-vtab"); renderStage(); }});
      }});
      const iz = document.getElementById("imgZoom");
      if (iz) {{
        iz.addEventListener("input", function () {{ state.zoom = Number(iz.value); renderStage(); }});
      }}
      stage.querySelectorAll("[data-tpath]").forEach(function (b) {{
        b.addEventListener("click", function () {{
          const p = b.getAttribute("data-tpath");
          state.mmFolded[p] = !state.mmFolded[p];
          renderStage();
        }});
      }});
      const mmf = document.getElementById("mmFilter");
      if (mmf) {{
        mmf.addEventListener("input", function () {{
          state.mmSearch = mmf.value;
          const pos = mmf.selectionStart;
          renderStage();
          const el = document.getElementById("mmFilter");
          if (el) {{ el.focus(); try {{ el.setSelectionRange(pos, pos); }} catch (e) {{}} }}
        }});
      }}
      const mmo = document.getElementById("mmOpenAll");
      if (mmo) {{
        mmo.addEventListener("click", function () {{ state.mmFolded = {{}}; renderStage(); }});
      }}
      stage.querySelectorAll("[data-mtab]").forEach(function (b) {{
        b.addEventListener("click", function () {{ state.mediaTab = b.getAttribute("data-mtab"); renderStage(); }});
      }});
      stage.querySelectorAll("[data-rep]").forEach(function (b) {{
        b.addEventListener("click", function () {{ state.repIdx = Number(b.getAttribute("data-rep")); renderStage(); }});
      }});
      const li = document.getElementById("ledgerInput");
      if (li) {{
        li.addEventListener("input", function () {{
          state.tableFilter = li.value;
          const pos = li.selectionStart;
          renderStage();
          const el = document.getElementById("ledgerInput");
          if (el) {{ el.focus(); try {{ el.setSelectionRange(pos, pos); }} catch (e) {{}} }}
        }});
      }}
      stage.querySelectorAll("[data-rtab]").forEach(function (b) {{
        b.addEventListener("click", function () {{ state.recallTab = b.getAttribute("data-rtab"); renderStage(); }});
      }});
      stage.querySelectorAll("[data-fc]").forEach(function (b) {{
        b.addEventListener("click", function () {{
          const k = b.getAttribute("data-fc");
          state.fcFlipped[k] = !state.fcFlipped[k];
          renderStage();
        }});
      }});
      stage.querySelectorAll("[data-qz]").forEach(function (b) {{
        b.addEventListener("click", function () {{
          const parts = b.getAttribute("data-qz").split(":");
          state.quizPicked[Number(parts[0])] = Number(parts[1]);
          renderStage();
        }});
      }});
    }}

    try {{
      const params = new URLSearchParams(window.location.search);
      if (params.get("section")) state.section = params.get("section");
      if (params.get("visTab")) state.visTab = params.get("visTab");
      if (params.get("recallTab")) state.recallTab = params.get("recallTab");
      if (params.get("tableFilter")) state.tableFilter = params.get("tableFilter");
      if (params.get("theme") === "night") {{
        state.theme = "night";
        document.documentElement.setAttribute("data-theme", "night");
      }}
      if (params.get("flipCards")) {{
        params.get("flipCards").split(",").forEach(function (idx) {{ state.fcFlipped[idx.trim()] = true; }});
      }}
      if (params.get("answerQuiz")) {{
        params.get("answerQuiz").split(",").forEach(function (idx) {{
          const qi = Number(idx.trim());
          if (PORTAL.quiz_parsed && PORTAL.quiz_parsed[qi]) state.quizPicked[qi] = PORTAL.quiz_parsed[qi].answer;
        }});
      }}
      if (params.get("demoTime")) {{
        window.__demoTime = params.get("demoTime");
      }}
    }} catch (e) {{}}
    initSpineAndDock();
    renderSpineNav();
    renderStage();
  </script>
</body>
</html>
"""


def build_portal(project_dir: Path, title: str, subtitle: str, domain_tag: str, notebook_id: str, canvas_preview_out: Path | None = None, theme_preset: str = 'auto') -> dict:
    assets = discover_assets(project_dir)

    mindmap_data = None
    if assets["mindmap"]:
        try:
            mindmap_data = json.loads(assets["mindmap"].read_text(encoding="utf-8"))
        except Exception:
            mindmap_data = None

    table_rows: list[list[str]] = []
    if assets["datatable"]:
        if assets["datatable"].suffix.lower() == ".xlsx":
            table_rows = parse_xlsx_stdlib(assets["datatable"])
        elif assets["datatable"].suffix.lower() == ".csv":
            with assets["datatable"].open("r", encoding="utf-8", errors="ignore") as fh:
                table_rows = [r for r in csv.reader(fh) if any(r)]

    rendered_reports = []
    for idx, rp in enumerate(assets["md_reports"][:6]):
        txt = rp.read_text(encoding="utf-8", errors="ignore")
        html_body, toc = markdown_to_html_with_toc(txt, f"rep{idx}")
        rendered_reports.append({
            "name": rp.stem,
            "display": clean_display_name(rp.stem)[:34],
            "rel": rel_path(rp, project_dir),
            "html": html_body,
            "toc": toc,
        })

    recipes_data = []
    if assets.get("recipes_json"):
        try:
            recipes_data = json.loads(assets["recipes_json"].read_text(encoding="utf-8"))
        except Exception:
            recipes_data = []

    preset = theme_preset
    if preset == "auto":
        joined = f"{title} {subtitle} {domain_tag}"
        if any(k in joined for k in ("减脂", "营养", "饮食", "食谱", "菜谱", "健康", "睡眠", "医学", "生物", "nutrition", "health")):
            preset = "emerald"
        elif any(k in joined for k in ("历史", "艺术", "经济", "金融", "投资", "心理", "文学", "humanities", "finance")):
            preset = "amber"
        else:
            preset = "cobalt"

    palettes = {
        "cobalt": ("#0F4C81", "rgba(15, 76, 129, 0.08)", "#68A8E8", "rgba(104, 168, 232, 0.12)"),
        "emerald": ("#1B6B4A", "rgba(27, 107, 74, 0.09)", "#4ADE80", "rgba(74, 222, 128, 0.13)"),
        "amber": ("#B45309", "rgba(180, 83, 9, 0.09)", "#FBBF24", "rgba(251, 191, 36, 0.13)"),
    }
    acc_day, acc_soft_day, acc_night, acc_soft_night = palettes.get(preset, palettes["cobalt"])
    ledger_label = "食材营养速查表" if preset == "emerald" and any(k in title for k in ("食", "脂", "营养")) else "核心数据对比速查表"

    flashcards_parsed = parse_flashcards_md(assets["flashcards_md"])
    quiz_parsed = parse_quiz_md(assets["quiz_md"])

    tutorials_list = [
        {"name": clean_display_name(p.stem)[:36], "rel": rel_path(p, project_dir)}
        for p in assets["html_tutorials"]
    ]
    sources_list = [
        {
            "name": p.name,
            "ext": p.suffix.upper().lstrip("."),
            "size_kb": round(p.stat().st_size / 1024, 1),
            "rel": rel_path(p, project_dir),
        }
        for p in assets["source_files"]
    ]

    local_payload = {
        "domain_tag": domain_tag,
        "accent_day": acc_day,
        "accent_soft_day": acc_soft_day,
        "accent_night": acc_night,
        "accent_soft_night": acc_soft_night,
        "ledger_label": ledger_label,
        "recipe_poster": rel_path(assets.get("recipe_poster"), project_dir),
        "recipes": recipes_data,
        "title": title,
        "subtitle": subtitle,
        "notebook_id": notebook_id,
        "total_modalities": (
            (1 if assets["infographic"] else 0) + (1 if mindmap_data else 0) + (1 if assets["comic"] else 0) +
            (1 if assets["audio"] else 0) + (1 if assets["video"] else 0) + (1 if assets["slides_pdf"] else 0) +
            (1 if tutorials_list else 0) + (1 if rendered_reports else 0) + (1 if len(table_rows) > 1 else 0) +
            (1 if (assets["flashcards_html"] or flashcards_parsed) else 0) + (1 if (assets["quiz_html"] or assets["quiz_md"]) else 0)
        ),
        "tutorial_count": len(tutorials_list),
        "visual_count": (1 if assets["infographic"] else 0) + (1 if mindmap_data else 0) + (1 if assets["comic"] else 0),
        "media_count": (1 if assets["video"] else 0) + (1 if assets["slides_pdf"] else 0),
        "gemini_url": f"https://gemini.google.com/notebook/{notebook_id}" if notebook_id else "",
        "studio_url": f"https://notebook.google.com/notebook/{notebook_id}" if notebook_id else "",
        "infographic": rel_path(assets["infographic"], project_dir),
        "comic": rel_path(assets["comic"], project_dir),
        "audio": rel_path(assets["audio"], project_dir),
        "video": rel_path(assets["video"], project_dir),
        "slides_pdf": rel_path(assets["slides_pdf"], project_dir),
        "slides_pptx": rel_path(assets["slides_pptx"], project_dir),
        "datatable_rel": rel_path(assets["datatable"], project_dir),
        "flashcards_html": rel_path(assets["flashcards_html"], project_dir),
        "flashcards_parsed": flashcards_parsed,
        "quiz_html": rel_path(assets["quiz_html"], project_dir),
        "quiz_parsed": quiz_parsed,
        "mindmap": mindmap_data,
        "table_rows": table_rows,
        "reports": rendered_reports,
        "tutorials": tutorials_list,
        "sources": sources_list,
    }

    out_index = project_dir / "index.html"
    out_index.write_text(generate_html_string(local_payload), encoding="utf-8")

    preview_path_str = None
    if canvas_preview_out is not None:
        preview_payload = dict(local_payload)
        # Embed infographic as data URI if <= 6MB so standalone preview renders zero broken images
        if assets["infographic"] and assets["infographic"].stat().st_size <= 6_500_000:
            mime = mimetypes.guess_type(assets["infographic"].name)[0] or "image/png"
            b64 = base64.b64encode(assets["infographic"].read_bytes()).decode("ascii")
            preview_payload["infographic"] = f"data:{mime};base64,{b64}"
        else:
            preview_payload["infographic"] = None
        # Strip relative local file references so `check_web_app.py --self-contained` passes cleanly
        preview_payload["comic"] = None
        preview_payload["audio"] = None
        preview_payload["video"] = None
        preview_payload["slides_pdf"] = None
        preview_payload["slides_pptx"] = None
        preview_payload["datatable_rel"] = None
        preview_payload["flashcards_html"] = None
        preview_payload["quiz_html"] = None
        preview_payload["tutorials"] = []
        preview_payload["reports"] = [
            {**r, "rel": None} for r in rendered_reports
        ]
        preview_payload["sources"] = [
            {**s, "rel": None} for s in sources_list
        ]
        canvas_preview_out.parent.mkdir(parents=True, exist_ok=True)
        canvas_preview_out.write_text(generate_html_string(preview_payload), encoding="utf-8")
        preview_path_str = str(canvas_preview_out)

    return {
        "status": "OK",
        "portal_path": str(out_index),
        "portal_size_bytes": out_index.stat().st_size,
        "canvas_preview_path": preview_path_str,
        "fused_counts": {
            "html_tutorials": len(tutorials_list),
            "markdown_reports": len(rendered_reports),
            "table_rows": len(table_rows),
            "mindmap_loaded": bool(mindmap_data),
            "infographic": bool(assets["infographic"]),
            "comic": bool(assets["comic"]),
            "audio": bool(assets["audio"]),
            "video": bool(assets["video"]),
            "slides_pdf": bool(assets["slides_pdf"]),
            "slides_pptx": bool(assets["slides_pptx"]),
            "flashcards": bool(assets["flashcards_html"] or flashcards_parsed),
            "flashcards_count": len(flashcards_parsed),
            "quiz": bool(assets["quiz_html"] or quiz_parsed),
            "quiz_count": len(quiz_parsed),
            "primary_sources": len(sources_list),
        },
    }


def main():
    parser = argparse.ArgumentParser(description="Compile an editorial-grade unified local HTML learning portal.")
    parser.add_argument("--project-dir", "--workspace", dest="project_dir", required=True, help="Root folder containing sources/ and studio_outputs/.")
    parser.add_argument("--title", required=True, help="Main monograph portal title.")
    parser.add_argument("--subtitle", default="由浅入深四阶全模态个人学习书桌", help="Portal subtitle.")
    parser.add_argument("--domain-tag", default="专属全模态私教课程", help="Short subject-domain label in spine.")
    parser.add_argument("--theme-preset", default="auto", choices=["auto", "cobalt", "emerald", "amber"], help="Editorial color theme preset.")
    parser.add_argument("--notebook-id", default="", help="Optional Gemini Notebook UUID.")
    parser.add_argument("--notebook-url", default="", help="Optional Gemini Notebook / NotebookLM URL.")
    parser.add_argument("--canvas-preview", default="", help="Optional path to emit a self-contained single-file preview HTML.")
    args = parser.parse_args()

    nb_id = args.notebook_id.strip()
    if not nb_id and args.notebook_url.strip():
        nb_id = args.notebook_url.strip().rstrip("/").split("/")[-1]

    pdir = Path(args.project_dir).expanduser().resolve()
    if not pdir.is_dir():
        print(json.dumps({"status": "ERROR", "error": f"Directory not found: {pdir}"}))
        sys.exit(1)

    preview_p = Path(args.canvas_preview).expanduser().resolve() if args.canvas_preview else None
    report = build_portal(pdir, args.title, args.subtitle, args.domain_tag, nb_id, preview_p, args.theme_preset)
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
