---
name: domain-research-learning-studio
description: End-to-end domain deep research, dedicated Gemini Notebook (NotebookLM) curation, synthesis report authoring, full 11-feature Studio learning suite generation via prompt-optimized subagents, and editorial-grade unified local HTML learning portal assembly. Trigger when the user wants to research a new topic or technical domain from scratch, curate primary sources into a new @Gemini Notebook, delegate subagents to generate all NotebookLM Studio teaching artifacts (Sites, Slide Deck, Audio Overview, Video Overview, Mind Map, Infographic, Comics, Reports, Data Table, Flashcards, Quiz), and fuse all downloaded outputs into one polished local interactive learning webpage. Do NOT use for quick single-fact web lookups, querying an existing notebook without generating a full learning suite, or standalone coding tasks unrelated to research and learning portals.
license: Apache-2.0
compatibility: Works across Google Gemini Desktop, Gemini CLI, Antigravity, Claude Code, and Codex with Python 3.10+ and notebooklm-mcp-cli (nlm).
metadata:
  lifecycle: workflow
  version: "1.1.0"
  dependencies: "frontend-design,deep-research-triangulator,prompt-optimizer,cinematic-video-prompt,notebooklm-knowledge-engine,nlm-cli"
---

# Domain Research Learning Studio

Transform any unfamiliar technical, business, or academic domain into a verified `@Gemini Notebook` knowledge base, dual-tier decision and evergreen reports, a complete 11-modality progressive teaching suite, and an editorial-grade unified local HTML learning portal styled with `frontend-design` best practices.

<!-- SLOW_UPDATE_START -->
## Core Invariants

1. **Primary-Source Isolation**: Always create a dedicated `[KB] <Domain Title>` notebook rather than polluting unrelated existing notebooks. Never ingest bare GitHub homepage URLs or shallow SEO listicles; download and clean official docs, Issues/PRs, specs, and primary research PDFs first.
2. **Pre-Delegation Prompt Optimization**: Never trigger `@Gemini Notebook` Studio features with generic one-line prompts. Always optimize each feature's prompt for the learner's background persona using the 4-stage progressive curriculum contract before execution.
3. **Editorial Anti-Slop Local Fusion (`frontend-design`)**: Always load/apply `frontend-design` when building or customizing the unified local HTML learning portal (`index.html`), fusing all 11 downloaded Studio modalities and reports into a subject-grounded, typography-led study desk free of generic SaaS card-grid clutter, and visually inspect the rendered page before delivery.
<!-- SLOW_UPDATE_END -->

## When to Use

- Researching a new domain, architecture, industry, or technology stack end-to-end and turning it into a permanent `@Gemini Notebook` plus structured reports.
- Generating a complete progressive self-study or team-onboarding curriculum across all 11 Gemini Notebook Studio modalities (`Mind Map`, `Infographic`, `Comics`, `Audio Overview`, `Video Overview`, `Slide Deck`, `Sites`, `Reports`, `Data Table`, `Flashcards`, `Quiz`).
- Downloading all cloud-generated NotebookLM / Gemini Notebook Studio assets locally and fusing them into one unified, aesthetically refined HTML learning portal (with optional Google Drive backup).

Do NOT use when:

- Answering a narrow factual lookup or single-library API question solvable in 1 to 2 web searches.
- Querying an existing `@Gemini Notebook` for a quick answer without building reports or multi-format teaching materials (use `notebooklm-knowledge-engine` instead).
- Performing general software engineering or refactoring unrelated to domain research and learning portals.

## Encapsulated Skill & Tool Dependencies

This skill orchestrates six foundational capabilities (and bundles the original `ecc:prompt-optimizer` plus companion definitions in `assets/companion_skills_bundle.json` so `scripts/bootstrap_deps.py --install` auto-installs any missing dependency offline):

- **`frontend-design`**: Lightweight editorial UI design skill enforcing subject-grounded color tokens, expressive typography (`<75ch` reading measure), book-spine spatial hierarchy, anti-AI-slop restraint, and visual render verification for the final unified HTML portal.
- **`nlm-cli` (`notebooklm-mcp-cli`)**: Headless CLI for creating `@Gemini Notebook` workspaces, batch-ingesting local files, triggering all 11 Studio generators, polling status, and downloading local artifacts.
- **`deep-research-triangulator`**: Hypothesis-driven 3-tier primary evidence sweep and steelman adversarial verification.
- **`ecc:prompt-optimizer` (`prompt-optimizer`)**: Original upstream **`ecc:prompt-optimizer`** from [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/main/skills/prompt-optimizer/SKILL.md) (bundled verbatim in `skills/prompt-optimizer/SKILL.md` and `assets/companion_skills_bundle.json` for zero-bloat direct loading).
- **`cinematic-video-prompt`**: Visual framing, color palette, lighting, and motion-graphics style-prompt engineering for `Video Overview` (supports Veo 3, Google Flow, Kling, Sora, Runway, Midjourney).
- **`notebooklm-knowledge-engine`**: Source naming conventions (`[YYYY-MM | Source Type]`) and de-AI-ified dual-host teaching script grounding.

## End-to-End Workflow

### Step 0: Dependency Preflight & Auto-Bootstrap

Run the bundled bootstrapper first to verify Python 3.10+, `nlm` (`notebooklm-mcp-cli`), Google authentication, and all 7 companion skills (including `frontend-design`). Pass `--install` whenever any CLI tool or companion skill is missing:

```bash
python3 scripts/bootstrap_deps.py --install
```

Read [references/dependency-and-harness-guide.md](references/dependency-and-harness-guide.md) if `nlm login --check` reports expired cookies, if a local HTTP proxy is required, or if running inside a sandboxed macOS Desktop harness.

### Step 1: Parallel Subagent Domain Triangulation & Primary Corpus Curation

1. **Lock Learner Persona & Decision Scope**: Identify the user's background (for example, backend programmer, product manager, researcher) and concrete constraints (deployment environment, licensing, hardware, compliance redlines).
2. **Delegate Parallel Research Subagents**: Split the domain into 2 to 4 orthogonal tracks (for example: Track A Core Platforms & Frameworks, Track B Underlying Algorithms & Benchmarks, Track C Production Pitfalls & Case Studies). Launch parallel subagents (`invoke_subagent` in Gemini Desktop or parallel subagent tasks in CLI harnesses) using the 3-tier research prompt template in [references/subagent-studio-prompts.md](references/subagent-studio-prompts.md).
3. **Materialize Cleaned Primary Files**: Save curated Markdown bundles (official GitHub READMEs, architecture docs, API references, verified Issue/PR post-mortems) and primary PDFs into `<project_dir>/sources/` using scannable prefixes like `01_<Topic>_Official_Docs.md` and `Paper_01_<Title>.pdf`.

### Step 2: Dual-Tier Report Synthesis & `@Gemini Notebook` Ingestion

1. **Author Three Grounding Documents in `<project_dir>/sources/`**:
   - `00_Executive_Synthesis_and_Decision_Report.md`: Actionable architecture verdict, comparison matrices, and decision thresholds **with ephemeral minor patch version numbers stripped out** for long-term readability.
   - `00_Versioned_Primary_Reference_Baseline.md`: Full verbatim audit baseline preserving exact version numbers, benchmark scores, paper IDs, and GitHub Issue numbers for citation traceability.
   - `12_Persona_Mapped_Teaching_Script.md`: A de-AI-ified teaching guide translating every unfamiliar domain concept into analogies anchored in the user's existing profession.
2. **Create Dedicated `@Gemini Notebook` & Ingest All Sources**:
   - Check existing notebooks first so you never overwrite an active workspace.
   - Create a new notebook titled `[KB] <Domain Title>` via `@Gemini Notebook` tools or `scripts/run_studio_pipeline.py create-notebook`, bind a memorable CLI alias, and batch-upload `<project_dir>/sources/` with `--wait`:

```bash
python3 scripts/run_studio_pipeline.py create-notebook \
  --title "[KB] <Domain Title>" \
  --alias <short-slug>

python3 scripts/run_studio_pipeline.py ingest \
  --notebook <notebook_id> \
  --sources-dir <project_dir>/sources
```

### Step 3: Subagent Prompt Engineering for All 11 Studio Modalities

Delegate a **Curriculum & Prompt Optimization Subagent** reading [references/subagent-studio-prompts.md](references/subagent-studio-prompts.md) to produce `<project_dir>/studio_prompts.json` aligned to a **4-Stage Progressive Learning Path**:

1. **Stage 1 - Global Intuition & Mental Mapping**: `mindmap`, `infographic` (`landscape`, `detailed`, `instructional`), and `comic` (`default`, `medium`, `landscape`).
2. **Stage 2 - Audio-Visual System Deep Dive**: `audio` (`deep_dive`, `long`), `video` (`explainer`, `custom` + English cinematography `--style-prompt`), and `slides` (`detailed_deck`, exported as PDF + PPTX).
3. **Stage 3 - Hands-On Interactive Tutorial & Structured Reference**: `site` (interactive HTML tutorial built by Gemini Notebook `Sites`), `report` (`Create Your Own` textbook manual), and `data_table` (`.xlsx` comparison matrix).
4. **Stage 4 - Active Recall & Troubleshooting Verification**: `flashcards` (`medium`) and `quiz` (`12` questions, difficulty `4`).

Trigger all 11 Studio jobs in the background, poll until `11/11` reach `completed`, and download every artifact locally into `<project_dir>/studio_outputs/`:

```bash
python3 scripts/run_studio_pipeline.py trigger-all \
  --notebook <notebook_id> \
  --prompts-json <project_dir>/studio_prompts.json \
  --language zh-CN

python3 scripts/run_studio_pipeline.py poll-and-download \
  --notebook <notebook_id> \
  --output-dir <project_dir>/studio_outputs \
  --timeout 900
```

### Step 4: Assemble & Visually Audit the Unified Local Learning Portal (`frontend-design`)

1. **Load & Apply `frontend-design`**: Invoke `lookup_skills(["user:frontend-design"])` (or read `~/.agents/skills/frontend-design/SKILL.md`) to set a subject-appropriate palette and typographic voice (the bundled `scripts/build_learning_portal.py` implements an editorial technical monograph & study-desk layout with `Alabaster Paper` `#FAF8F5` / `Blueprint Cobalt` `#0F4C81` light mode + `Obsidian Desk` `#101318` night mode, serif display headers, `72ch` monograph reading measure with auto-generated chapter outline, persistent book-spine navigation, and a custom docked audio-lecture console).
2. **Compile the Unified Local Portal (`<project_dir>/index.html`)**:

```bash
python3 scripts/build_learning_portal.py \
  --project-dir <project_dir> \
  --notebook-id <notebook_id> \
  --domain-tag "<Domain Discipline Label>" \
  --title "<Domain Learning Studio Title>" \
  --subtitle "<Persona-Tailored Progressive Monograph & Multimedia Study Desk>"
```

3. **Visual Screenshot Critique ("Give the Agent Eyes")**: Render `<project_dir>/index.html` in a headless browser or `google:load_file(render_images=true)` to inspect typography, contrast, alignment, and empty/overflow states across desktop width before presenting it (and optionally syncing to Google Drive).

## Gotchas

- **Gemini Web View vs. Full NotebookLM Studio View**: `https://gemini.google.com/notebook/<id>` opens Gemini Web's simplified source-and-chat view, which hides the 11-item Studio panel. Always give the user **both** the Gemini chat-mount link and the full Studio link `https://notebook.google.com/notebook/<id>`.
- **Never Run Interactive `nlm chat start`**: Interactive REPL commands hang automated agents. Always use `nlm notebook query` or `scripts/run_studio_pipeline.py`.
- **Avoid Generic AI Slop Chrome**: Do not revert the portal into purple-gradient SaaS boxes, fake `01/02/03` numbering on non-sequential tabs, or `ALL-CAPS` eyebrow clutter; follow `frontend-design` restraint.

<!-- SLOW_UPDATE_END -->
## Verification Checklist

- [ ] `bootstrap_deps.py` reports `nlm` authenticated and all 7 companion skills (including `frontend-design`) present.
- [ ] Dedicated `[KB] <Domain>` notebook exists with cleaned primary sources and persona-mapped teaching script ingested.
- [ ] All 11 Studio artifacts report `status: completed` and non-zero local files exist in `<project_dir>/studio_outputs/`.
- [ ] `<project_dir>/index.html` passes visual render inspection and fuses reports, interactive JSON mind map, infographic zoom, persistent docked podcast player, video lecture, slides, comic, sites tutorial, searchable XLSX data table, flashcards, and quiz.
