#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# ///
"""
Dependency checker and auto-installer for domain-research-learning-studio.
Verifies Python >=3.10, `nlm` (`notebooklm-mcp-cli`), Google auth, and companion skills.
Outputs structured JSON to stdout (<10K chars); zero interactive prompts.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent
BUNDLE_PATH = SKILL_ROOT / "assets" / "companion_skills_bundle.json"

REQUIRED_COMPANION_SKILLS = [
    "frontend-design",
    "deep-research-triangulator",
    "prompt-optimizer",
    "veo-3-prompter",
    "cinematic-video-prompt",
    "notebooklm-knowledge-engine",
    "nlm-cli",
]

HARNESS_SKILL_DIRS = [
    ".gemini/skills",
    ".claude/skills",
    ".codex/skills",
    ".cursor/skills",
    ".config/opencode/skills",
    ".openclaw/skills",
]


def find_bin(name: str) -> str | None:
    found = shutil.which(name)
    if found:
        return found
    home = Path.home()
    for cand in [home / ".local" / "bin" / name, Path("/opt/homebrew/bin") / name, Path("/usr/local/bin") / name]:
        if cand.is_file() and os.access(cand, os.X_OK):
            return str(cand)
    return None


def run_quiet(cmd: list[str], timeout: int = 120) -> tuple[int, str, str]:
    try:
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, env=os.environ.copy())
        return res.returncode, res.stdout.strip(), res.stderr.strip()
    except Exception as exc:
        return -1, "", str(exc)


def install_nlm_cli() -> dict:
    uv_bin = find_bin("uv")
    if uv_bin:
        rc, out, err = run_quiet([uv_bin, "tool", "install", "notebooklm-mcp-cli"], timeout=240)
        if rc == 0 and find_bin("nlm"):
            return {"installed": True, "method": "uv tool install notebooklm-mcp-cli", "nlm_path": find_bin("nlm")}
    rc, out, err = run_quiet([sys.executable, "-m", "pip", "install", "--user", "notebooklm-mcp-cli"], timeout=240)
    return {
        "installed": rc == 0 and bool(find_bin("nlm")),
        "method": "pip install --user notebooklm-mcp-cli",
        "nlm_path": find_bin("nlm"),
        "stderr": err[:400] if rc != 0 else "",
    }


def check_and_install_skills(primary_dir: Path, do_install: bool, sync_symlinks: bool) -> dict:
    bundle = {}
    if BUNDLE_PATH.is_file():
        bundle = json.loads(BUNDLE_PATH.read_text(encoding="utf-8"))

    present = []
    installed_now = []
    missing = []
    symlinked = []

    if do_install:
        primary_dir.mkdir(parents=True, exist_ok=True)

    # Also include self skill in symlink targets if primary_dir has it
    for name in REQUIRED_COMPANION_SKILLS:
        target_dir = primary_dir / name
        skill_md = target_dir / "SKILL.md"
        if skill_md.is_file():
            present.append(name)
        elif do_install and name in bundle:
            target_dir.mkdir(parents=True, exist_ok=True)
            skill_md.write_text(bundle[name], encoding="utf-8")
            installed_now.append(name)
            present.append(name)
        else:
            missing.append(name)

    if do_install and sync_symlinks:
        home = Path.home()
        all_to_sync = list(present)
        if (primary_dir / "domain-research-learning-studio" / "SKILL.md").is_file():
            all_to_sync.append("domain-research-learning-studio")
        for rel in HARNESS_SKILL_DIRS:
            hdir = home / rel
            if not hdir.is_dir():
                continue
            for sname in all_to_sync:
                src = primary_dir / sname
                dst = hdir / sname
                if src.is_dir() and not dst.exists() and not dst.is_symlink():
                    try:
                        dst.symlink_to(src)
                        symlinked.append(f"{rel}/{sname}")
                    except OSError:
                        pass

    return {
        "primary_skills_dir": str(primary_dir),
        "present": present,
        "installed_now": installed_now,
        "missing": missing,
        "symlinked": symlinked,
    }


def main():
    parser = argparse.ArgumentParser(description="Check and bootstrap dependencies for domain-research-learning-studio.")
    parser.add_argument("--check", action="store_true", help="Run read-only dependency and authentication readiness check.")
    parser.add_argument("--install", action="store_true", help="Auto-install missing notebooklm-mcp-cli and bundled companion skills.")
    parser.add_argument("--skills-dir", "--skills-root", dest="skills_dir", default=str(Path.home() / ".agents" / "skills"), help="Primary global skills directory.")
    parser.add_argument("--no-symlinks", action="store_true", help="Skip symlinking companion skills into other harness folders.")
    parser.add_argument("--skip-auth-check", action="store_true", help="Skip `nlm login --check` network call.")
    args = parser.parse_args()

    py_ok = sys.version_info >= (3, 10)
    nlm_path = find_bin("nlm")
    nlm_install_info = None

    if not nlm_path and args.install and not args.skip_auth_check:
        nlm_install_info = install_nlm_cli()
        nlm_path = nlm_install_info.get("nlm_path")

    auth_ok = None
    auth_detail = "skipped"
    if nlm_path and not args.skip_auth_check:
        rc, out, err = run_quiet([nlm_path, "login", "--check"], timeout=35)
        auth_ok = rc == 0
        auth_detail = (out or err)[:300]

    skills_report = check_and_install_skills(
        Path(args.skills_dir).expanduser().resolve(),
        do_install=args.install,
        sync_symlinks=not args.no_symlinks,
    )

    skills_ready = py_ok and not skills_report["missing"]
    ready = skills_ready and bool(nlm_path) and (auth_ok is not False)
    actions_needed = []
    if not nlm_path:
        actions_needed.append("Run `uv tool install notebooklm-mcp-cli` (or `pipx install notebooklm-mcp-cli`) to install `nlm`.")
    if auth_ok is False:
        actions_needed.append("Run `nlm login` in an interactive terminal to authenticate your Google NotebookLM / Gemini account.")
    if skills_report["missing"]:
        actions_needed.append(f"Run `python3 scripts/bootstrap_deps.py --install` to install missing companion skills: {skills_report['missing']}.")

    report = {
        "status": "READY" if ready else ("SKILLS_INSTALLED_CHECK_NLM" if (args.install and skills_ready) else "ACTION_REQUIRED"),
        "python_version": sys.version.split()[0],
        "python_ok": py_ok,
        "nlm_cli": {
            "found": bool(nlm_path),
            "path": nlm_path,
            "install_attempt": nlm_install_info,
            "authenticated": auth_ok,
            "auth_detail": auth_detail,
        },
        "companion_skills": skills_report,
        "actions_needed": actions_needed,
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    sys.exit(0 if (ready or (args.install and skills_ready)) else 1)


if __name__ == "__main__":
    main()
