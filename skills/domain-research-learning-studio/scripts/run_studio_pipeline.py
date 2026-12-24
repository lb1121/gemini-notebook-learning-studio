#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# ///
"""
Headless orchestrator for @Gemini Notebook / NotebookLM via `nlm` CLI:
1. create-notebook: Creates an isolated `[KB] <Title>` notebook and optional CLI alias.
2. ingest: Deduplicates and batch-uploads cleaned primary `.md`, `.pdf`, `.txt` sources.
3. trigger-all: Submits all 11 prompt-optimized Studio modalities in sequence.
4. poll-and-download: Polls completion and downloads all 11 modalities locally.
Outputs structured JSON to stdout.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path


def find_nlm() -> str:
    found = shutil.which("nlm")
    if found:
        return found
    cand = Path.home() / ".local" / "bin" / "nlm"
    if cand.is_file():
        return str(cand)
    raise FileNotFoundError("`nlm` CLI not found. Run `python3 scripts/bootstrap_deps.py --install` first.")


def run_nlm(nlm_bin: str, args: list[str], timeout: int = 240) -> tuple[int, str, str]:
    res = subprocess.run([nlm_bin] + args, capture_output=True, text=True, timeout=timeout, env=os.environ.copy())
    return res.returncode, res.stdout.strip(), res.stderr.strip()


def extract_notebook_id(raw: str) -> str | None:
    try:
        data = json.loads(raw)
        for key in ("notebook_id", "id"):
            if isinstance(data, dict) and data.get(key):
                return str(data[key])
    except Exception:
        pass
    m = re.search(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}", raw, re.I)
    return m.group(0) if m else None


def cmd_create_notebook(nlm_bin: str, args: argparse.Namespace) -> dict:
    title = args.title.strip()
    if not (title.startswith("[KB]") or title.startswith("[PROJ]") or title.startswith("[TMP-")):
        title = f"[KB] {title}"
    rc, out, err = run_nlm(nlm_bin, ["notebook", "create", title, "--json"], timeout=90)
    if rc != 0:
        rc, out, err = run_nlm(nlm_bin, ["notebook", "create", title], timeout=90)
    nb_id = extract_notebook_id(out) or extract_notebook_id(err)
    alias_set = False
    if nb_id and args.alias:
        arc, _, _ = run_nlm(nlm_bin, ["alias", "set", args.alias, nb_id], timeout=30)
        alias_set = arc == 0
    return {
        "status": "OK" if nb_id else "ERROR",
        "title": title,
        "notebook_id": nb_id,
        "alias": args.alias if alias_set else None,
        "gemini_web_url": f"https://gemini.google.com/notebook/{nb_id}" if nb_id else None,
        "studio_web_url": f"https://notebook.google.com/notebook/{nb_id}" if nb_id else None,
        "stderr": err[:300] if not nb_id else "",
    }


def cmd_ingest(nlm_bin: str, args: argparse.Namespace) -> dict:
    src_dir = Path(args.sources_dir).expanduser().resolve()
    files = sorted([
        p for p in src_dir.iterdir()
        if p.is_file() and p.suffix.lower() in {".md", ".pdf", ".txt"}
    ])
    _, existing_out, _ = run_nlm(nlm_bin, ["source", "list", args.notebook, "--json"], timeout=60)
    uploaded, skipped, failed = [], [], []
    for fp in files:
        if fp.stem in existing_out or fp.name in existing_out:
            skipped.append(fp.name)
            continue
        rc, out, err = run_nlm(
            nlm_bin,
            ["source", "add", args.notebook, "--file", str(fp), "--title", fp.name, "--wait", "--json"],
            timeout=360,
        )
        if rc == 0:
            uploaded.append(fp.name)
        else:
            failed.append({"file": fp.name, "error": (err or out)[:240]})
    return {
        "status": "OK" if not failed else "PARTIAL",
        "notebook_id": args.notebook,
        "uploaded_count": len(uploaded),
        "skipped_existing_count": len(skipped),
        "uploaded": uploaded,
        "skipped": skipped,
        "failed": failed,
    }


def _prompt_text(val, fallback: str = "") -> str:
    if isinstance(val, str):
        return val.strip()
    if isinstance(val, dict):
        for k in ("focus", "prompt", "description", "title", "text"):
            if val.get(k):
                return str(val[k]).strip()
    return fallback


def _prompt_opt(prompts: dict, key: str, field: str, default: str) -> str:
    val = prompts.get(key)
    if isinstance(val, dict) and val.get(field) is not None:
        return str(val[field])
    return str(prompts.get(f"{key}_{field}", default))


def cmd_trigger_all(nlm_bin: str, args: argparse.Namespace) -> dict:
    prompts = json.loads(Path(args.prompts_json).expanduser().read_text(encoding="utf-8"))
    nb = args.notebook
    lang = args.language

    mm_title = _prompt_opt(prompts, "mindmap", "title", prompts.get("mindmap_title", "核心知识体系脑图"))
    video_style = _prompt_opt(
        prompts,
        "video",
        "style_prompt",
        prompts.get("video_style", "Clean editorial infographic animation, warm paper background, high-contrast diagrams, zero visual clutter."),
    )

    jobs = [
        ("mindmap", ["create", "mindmap", nb, "--title", mm_title, "-y", "-j"]),
        ("site", ["create", "site", nb, "--language", lang, "--focus", _prompt_text(prompts.get("site")), "-y", "-j"]),
        ("infographic", ["create", "infographic", nb, "--orientation", _prompt_opt(prompts, "infographic", "orientation", "landscape"), "--detail", _prompt_opt(prompts, "infographic", "detail", "detailed"), "--style", _prompt_opt(prompts, "infographic", "style", "instructional"), "--language", lang, "--focus", _prompt_text(prompts.get("infographic")), "-y", "-j"]),
        ("slides", ["create", "slides", nb, "--format", _prompt_opt(prompts, "slides", "format", "detailed_deck"), "--length", _prompt_opt(prompts, "slides", "length", "default"), "--language", lang, "--focus", _prompt_text(prompts.get("slides")), "-y", "-j"]),
        ("report", ["create", "report", nb, "--format", _prompt_opt(prompts, "report", "format", "Create Your Own"), "--language", lang, "--prompt", _prompt_text(prompts.get("report")), "-y", "-j"]),
        ("comic", ["create", "comic", nb, "--style", _prompt_opt(prompts, "comic", "style", "default"), "--length", _prompt_opt(prompts, "comic", "length", "medium"), "--orientation", _prompt_opt(prompts, "comic", "orientation", "landscape"), "--language", lang, "--focus", _prompt_text(prompts.get("comic")), "-y", "-j"]),
        ("audio", ["create", "audio", nb, "--format", _prompt_opt(prompts, "audio", "format", "deep_dive"), "--length", _prompt_opt(prompts, "audio", "length", "default"), "--language", lang, "--focus", _prompt_text(prompts.get("audio")), "-y", "-j"]),
        ("video", ["create", "video", nb, "--format", _prompt_opt(prompts, "video", "format", "explainer"), "--style", _prompt_opt(prompts, "video", "style", "custom"), "--style-prompt", video_style, "--language", lang, "--focus", _prompt_text(prompts.get("video")), "-y", "-j"]),
        ("data_table", ["create", "data-table", nb, _prompt_text(prompts.get("data_table") or prompts.get("datatable")), "--language", lang, "-y", "-j"]),
        ("flashcards", ["create", "flashcards", nb, "--difficulty", _prompt_opt(prompts, "flashcards", "difficulty", "medium"), "--focus", _prompt_text(prompts.get("flashcards")), "-y", "-j"]),
        ("quiz", ["create", "quiz", nb, "--count", _prompt_opt(prompts, "quiz", "count", "10"), "--difficulty", _prompt_opt(prompts, "quiz", "difficulty", "3"), "--focus", _prompt_text(prompts.get("quiz")), "-y", "-j"]),
    ]

    submitted = []
    for feature, cmd_args in jobs:
        rc, out, err = run_nlm(nlm_bin, cmd_args, timeout=180)
        submitted.append({
            "feature": feature,
            "ok": rc == 0,
            "response": out[:260] if rc == 0 else (err or out)[:260],
        })
        time.sleep(1.5)

    ok_count = sum(1 for item in submitted if item["ok"])
    return {
        "status": "OK" if ok_count == len(jobs) else "PARTIAL",
        "notebook_id": nb,
        "submitted_ok": ok_count,
        "total_jobs": len(jobs),
        "jobs": submitted,
    }


def cmd_poll_and_download(nlm_bin: str, args: argparse.Namespace) -> dict:
    nb = args.notebook
    out_dir = Path(args.output_dir).expanduser().resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    deadline = time.time() + args.timeout
    latest_items = []

    while time.time() < deadline:
        rc, out, _ = run_nlm(nlm_bin, ["studio", "status", nb, "--full", "--json"], timeout=60)
        if rc == 0 and out:
            try:
                latest_items = json.loads(out)
            except Exception:
                latest_items = []
        pending = [x for x in latest_items if x.get("status") in {"queued", "running", "in_progress", "unknown"}]
        if latest_items and not pending:
            break
        time.sleep(20)

    downloads = [
        ("mindmap_json", ["download", "mind-map", nb, "-o", str(out_dir / "01_MindMap.json")]),
        ("infographic_png", ["download", "infographic", nb, "-o", str(out_dir / "02_Infographic.png"), "--no-progress"]),
        ("comic_pdf", ["download", "comic", nb, "-o", str(out_dir / "03_Comics.pdf"), "--no-progress"]),
        ("audio_m4a", ["download", "audio", nb, "-o", str(out_dir / "04_AudioOverview.m4a"), "--no-progress"]),
        ("video_mp4", ["download", "video", nb, "-o", str(out_dir / "05_VideoOverview.mp4"), "--no-progress"]),
        ("slides_pdf", ["download", "slide-deck", nb, "--format", "pdf", "-o", str(out_dir / "06_SlideDeck.pdf"), "--no-progress"]),
        ("slides_pptx", ["download", "slide-deck", nb, "--format", "pptx", "-o", str(out_dir / "06_SlideDeck.pptx"), "--no-progress"]),
        ("report_md", ["download", "report", nb, "-o", str(out_dir / "07_Report_Manual.md")]),
        ("site_html", ["download", "site", nb, "-o", str(out_dir / "08_Sites_Interactive_Tutorial.html")]),
        ("datatable_xlsx", ["download", "data-table", nb, "-o", str(out_dir / "09_DataTable_Matrix.xlsx")]),
        ("flashcards_html", ["download", "flashcards", nb, "--format", "html", "-o", str(out_dir / "10_Flashcards.html")]),
        ("flashcards_md", ["download", "flashcards", nb, "--format", "markdown", "-o", str(out_dir / "10_Flashcards.md")]),
        ("quiz_html", ["download", "quiz", nb, "--format", "html", "-o", str(out_dir / "11_Quiz.html")]),
        ("quiz_md", ["download", "quiz", nb, "--format", "markdown", "-o", str(out_dir / "11_Quiz.md")]),
    ]

    files_report = []
    for label, dl_args in downloads:
        target = Path(dl_args[dl_args.index("-o") + 1])
        rc, _, err = run_nlm(nlm_bin, dl_args, timeout=240)
        ok = target.is_file() and target.stat().st_size > 0
        files_report.append({
            "label": label,
            "filename": target.name,
            "ok": ok,
            "size_bytes": target.stat().st_size if ok else 0,
            "error": err[:200] if not ok else "",
        })

    manifest = {
        "notebook_id": nb,
        "gemini_web_url": f"https://gemini.google.com/notebook/{nb}",
        "studio_web_url": f"https://notebook.google.com/notebook/{nb}",
        "studio_items": [
            {
                "type": it.get("type"),
                "status": it.get("status"),
                "title": it.get("title"),
                "artifact_id": it.get("artifact_id"),
                "artifact_url": it.get("artifact_url"),
            }
            for it in latest_items
        ],
        "downloaded_files": files_report,
    }
    (out_dir / "studio_manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    ok_files = sum(1 for f in files_report if f["ok"])
    return {
        "status": "OK" if ok_files >= 11 else "PARTIAL",
        "downloaded_ok": ok_files,
        "total_targets": len(files_report),
        "manifest_path": str(out_dir / "studio_manifest.json"),
        "files": files_report,
    }


def main():
    parser = argparse.ArgumentParser(description="Orchestrate @Gemini Notebook / NotebookLM creation, ingestion, and all-11 Studio artifacts.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_create = sub.add_parser("create-notebook")
    p_create.add_argument("--title", required=True)
    p_create.add_argument("--alias", default="")

    p_ingest = sub.add_parser("ingest")
    p_ingest.add_argument("--notebook", required=True)
    p_ingest.add_argument("--sources-dir", required=True)

    p_trig = sub.add_parser("trigger-all")
    p_trig.add_argument("--notebook", required=True)
    p_trig.add_argument("--prompts-json", required=True)
    p_trig.add_argument("--language", default="zh-CN")

    p_dl = sub.add_parser("poll-and-download")
    p_dl.add_argument("--notebook", required=True)
    p_dl.add_argument("--output-dir", required=True)
    p_dl.add_argument("--timeout", type=int, default=900)

    args = parser.parse_args()
    nlm_bin = find_nlm()

    if args.cmd == "create-notebook":
        res = cmd_create_notebook(nlm_bin, args)
    elif args.cmd == "ingest":
        res = cmd_ingest(nlm_bin, args)
    elif args.cmd == "trigger-all":
        res = cmd_trigger_all(nlm_bin, args)
    else:
        res = cmd_poll_and_download(nlm_bin, args)

    print(json.dumps(res, ensure_ascii=False, indent=2))
    sys.exit(0 if res["status"] == "OK" else 1)


if __name__ == "__main__":
    main()
