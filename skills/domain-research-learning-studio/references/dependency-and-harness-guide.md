# Dependency, Auth & Multi-Harness Integration Guide

## Table of Contents

- [1. Encapsulated Dependency Stack & Automatic Installation](#1-encapsulated-dependency-stack--automatic-installation)
- [2. Google Gemini Desktop vs. CLI Harnesses Execution Guide](#2-google-gemini-desktop-vs-cli-harnesses-execution-guide)
- [3. Network Proxy & macOS Sandbox Execution Notes](#3-network-proxy--macos-sandbox-execution-notes)
- [4. Dual Web URLs (`gemini.google.com` vs. `notebook.google.com`) & Optional Drive Sync](#4-dual-web-urls-geminigooglecom-vs-notebookgooglecom--optional-drive-sync)

## 1. Encapsulated Dependency Stack & Automatic Installation

`domain-research-learning-studio` encapsulates the complete toolchain required to turn raw research into a multi-modal Gemini Notebook course and unified local web portal:

1. **`notebooklm-mcp-cli` (`nlm` CLI)**:
   - Installed automatically by `python3 scripts/bootstrap_deps.py --install` via `uv tool install notebooklm-mcp-cli` (preferred) or `python3 -m pip install --user notebooklm-mcp-cli`.
   - Authenticate once in a terminal via `nlm login`, then verify anytime via `nlm login --check`.
2. **Companion Skills (`ecc:prompt-optimizer` + Bundled Fallbacks in `assets/companion_skills_bundle.json`)**:
   - **Recommended**: Prefer **`ecc:prompt-optimizer`** from [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/main/skills/prompt-optimizer/SKILL.md) (`npx skills add affaan-m/everything-claude-code --skill prompt-optimizer`) whenever available locally.
   - Contains self-contained fallback `SKILL.md` definitions for `deep-research-triangulator`, `prompt-optimizer`, `veo-3-prompter`, `cinematic-video-prompt`, and `nlm-cli`.
   - When `python3 scripts/bootstrap_deps.py --install` runs on a local machine, any missing companion skill is automatically installed into `~/.agents/skills/<skill-name>/` and symlinked into detected agent directories (`~/.gemini/skills/`, `~/.claude/skills/`, `~/.codex/skills/`, `~/.cursor/skills/`, `~/.config/opencode/skills/`, `~/.openclaw/skills/`).
3. **Zero Third-Party Python Runtime Lock-In**:
   - All three bundled scripts (`bootstrap_deps.py`, `run_studio_pipeline.py`, `build_learning_portal.py`) rely strictly on the Python 3.10+ standard library (including built-in `zipfile` + `xml.etree.ElementTree` `.xlsx` parsing and Markdown/JSON rendering), so `build_learning_portal.py` works offline even in locked-down environments without `pip`.

## 2. Google Gemini Desktop vs. CLI Harnesses Execution Guide

- **Google Gemini Desktop (with Local Folder / Shell Access)**:
  - Use `google:search` and `google:browse` inside parallel `invoke_subagent` calls for primary-source triangulation.
  - Run `scripts/bootstrap_deps.py`, `scripts/run_studio_pipeline.py`, and `scripts/build_learning_portal.py` on the local machine so `nlm` uses the user's authenticated Google profile and writes all downloaded Studio artifacts directly to the local archive folder.
  - Preview the unified portal or interactive tutorial in Gemini Canvas via `google:show_file` when helpful, while keeping the full multi-asset local portal at `<project_dir>/index.html`.
- **Gemini CLI / Antigravity / Claude Code / Codex**:
  - Run `python3 scripts/bootstrap_deps.py --install` directly in bash.
  - Delegate parallel research subagents using the harness's native subagent tool, execute `run_studio_pipeline.py`, and finish with `build_learning_portal.py`.
- **Cloud-Only Sandbox Fallback (No Local `nlm` CLI Available)**:
  - If the user is on a pure web/mobile session without local shell access, use `@Gemini Notebook` built-in tools (if exposed) or generate the cleaned source bundle, `studio_prompts.json`, and self-contained interactive HTML Learning Portal in the cloud workspace and export them as a `.zip` + Google Drive folder.

## 3. Network Proxy & macOS Sandbox Execution Notes

- **Proxy Variables**: In regions requiring an HTTP/SOCKS proxy to reach Google NotebookLM, export `HTTPS_PROXY` / `HTTP_PROXY` (or use the user's existing `nlm` wrapper) before invoking `run_studio_pipeline.py`.
- **macOS Keychain & Zero-Popup Bridges**: On macOS environments where sandboxed commands block Keychain cookie decryption, ensure `HOME` is explicitly set to the authenticated user's home directory so `nlm` can read its stored session profile.

## 4. Dual Web URLs (`gemini.google.com` vs. `notebook.google.com`) & Optional Drive Sync

Google exposes two web views over the exact same notebook ID (`<notebook_id>`):

- **Gemini Web Chat Mount View** (`https://gemini.google.com/notebook/<notebook_id>`): Shows ingested sources for `@` grounding inside Gemini chats, but hides the right-hand 11-feature Studio panel.
- **Full NotebookLM Studio View** (`https://notebook.google.com/notebook/<notebook_id>`): Displays all 11 cloud-generated Studio artifacts (`Sites`, `Video Overview`, `Audio Overview`, `Slide Deck`, `Comics`, `Infographic`, `Mind Map`, `Reports`, `Data Table`, `Flashcards`, `Quiz`) interactively online.

Always present **both** links alongside the local `<project_dir>/index.html` unified portal path. When the user requests Google Drive archiving, organize cloud files into three clean subfolders: `01_Reports`, `02_Interactive_HTML_Portal_and_Sites`, and `03_Notebook_Studio_Artifacts_and_Prompts`.
