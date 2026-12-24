---
name: frontend-design
description: Guidance for distinctive, intentional visual design when building new web UIs, HTML portals, interactive tutorials, dashboards, or reshaping existing interfaces. Helps establish subject-grounded aesthetic direction, expressive typography, deliberate color tokens, spatial hierarchy, and anti-AI-slop restraint so pages look human-designed rather than templated defaults. Trigger whenever building, styling, or beautifying HTML/CSS/JS or React web pages and portals. Do NOT use for backend-only scripts, non-visual CLI tools, or raw database migrations.
license: Apache-2.0
compatibility: Universal lightweight design skill (~120 lines, zero runtime dependencies) across Google Gemini Desktop, Gemini CLI, Antigravity, Claude Code, and Codex.
metadata:
  lifecycle: uplift
  upstream: "Adapted from official anthropics/skills frontend-design (PR #1713 anti-default update) for universal cross-agent portability"
---

# Frontend Design

Approach every web interface as the design lead at a studio known for giving each subject a distinct visual identity that cannot be mistaken for a generic template. Make deliberate, opinionated choices about palette, typography, and spatial hierarchy rooted in the subject matter.

## Ground Designs in the Subject Matter

Identify three anchors before touching CSS:

- **Subject & Material Vernacular**: An engineering architecture monograph, a clinical longevity tracker, a quantitative trading desk, and a children's storybook live in different visual worlds. Draw colors, surfaces, and layout metaphors from that domain's real physical or editorial artifacts.
- **Audience & Reading Mode**: Match density and measure to how people actually use the page (deep technical study vs. rapid operational triage vs. casual exploration).
- **Real Content First**: Design around the actual headings, tables, media, and controls rather than inventing generic marketing filler.

## Core Design Principles

1. **Open With What Matters**: Make the first viewport immediately useful and characteristic of the subject (an interactive curriculum ledger, a live diagram, or an authoritative monograph header) rather than defaulting to giant gradient numbers and decorative stat pills.
2. **Typography Carries the Voice**:
   - Choose 1 or 2 clearly distinct typeface families suited to the subject (for example, an authoritative editorial serif paired with a crisp UI sans and tabular monospace for technical monographs).
   - Keep long-form reading measure comfortable (`65ch` to `75ch`). Give serif prose slightly more line-height than sans-serif UI text.
   - Avoid the commonest typographic tells of AI-generated pages: accenting a single italic/colored word mid-headline, slapping tracked-out `ALL-CAPS` eyebrow pills above every heading, or putting `01 / 02 / 03` markers on navigation items that are not an actual chronological sequence.
3. **Visual Structure Is Information**:
   - Use proximity and typographic scale before wrapping everything in nested boxes.
   - Every border, hairline rule, sidebar rail, or badge must encode real grouping, state, or sequence rather than decorate empty space.
4. **Purposeful Motion & Restraint**:
   - Spend boldness in **one signature element** (such as a tactile persistent audio-lecture console or an interactive blueprint spine) and keep surrounding chrome quiet and disciplined.
   - Prefer crisp state-driven transitions that confirm user actions over gratuitous bounce/slide animations on every card.

## Two-Pass Design Workflow

1. **Pass 1 - Token Plan & Anti-Default Self-Critique**:
   - Define **4 to 6 named hex color tokens** (dominant surface, secondary rail, primary ink, muted ink, structural rule, single sharp accent) with accessible contrast.
   - Define **typeface roles** and **spatial layout** (for example, persistent book-spine index rail + uncluttered reading stage vs. split workbench).
   - Audit your plan against generic AI defaults: uniform rounded SaaS card grids with soft grey shadows everywhere, purple-to-cyan gradients on dark navy, middle-dot meta strings (`A . B . C`), and trailing arrows appended to every button. Revise any reflexive default before coding.
2. **Pass 2 - Clean Implementation & Visual Inspection**:
   - Structure CSS custom properties cleanly, explicitly reset `button { color: inherit; font: inherit; }` to prevent user-agent contrast bugs, support mobile breakpoints, visible `:focus-visible` states, and `prefers-reduced-motion`.
   - Render and visually inspect screenshots whenever available ("a picture is worth 1,000 tokens"), applying Coco Chanel's rule before finishing: *remove one unnecessary decorative accessory*.

## Interface Writing

- Write from the user's perspective in plain, active verbs and sentence case ("Download editable PPTX", not "CLICK HERE TO EXPORT ->").
- Let each label do one clear job; never repeat the same title in an eyebrow, heading, and subtitle stacked together.
