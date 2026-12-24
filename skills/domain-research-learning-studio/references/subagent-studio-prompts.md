# Subagent Delegation & All-11 Gemini Notebook Studio Prompt Blueprints

## Table of Contents

- [1. Parallel Research Subagent Prompt Template (3-Tier Triangulation)](#1-parallel-research-subagent-prompt-template-3-tier-triangulation)
- [2. Curriculum & Prompt-Optimization Subagent Delegation Prompt](#2-curriculum--prompt-optimization-subagent-delegation-prompt)
- [3. Prompt-Optimized Blueprints for All 11 Studio Modalities (`studio_prompts.json`)](#3-prompt-optimized-blueprints-for-all-11-studio-modalities-studio_promptsjson)
- [4. Video Overview Visual Style Matrix (Veo 3 & Cinematic Principles)](#4-video-overview-visual-style-matrix-veo-3--cinematic-principles)

## 1. Parallel Research Subagent Prompt Template (3-Tier Triangulation)

When decomposing a domain into 2 to 4 parallel subagents (`invoke_subagent` or CLI subagents), assign each subagent a disjoint scope and pass this contract:

```markdown
Role: Primary-Source Domain Research & Adversarial Verification Specialist
Assigned Sub-Domain: <SUB_DOMAIN_NAME_AND_ENTITIES>
Target User Constraints: <DEPLOYMENT_ENV / HARDWARE / LICENSE / COMPLIANCE_REDLINES>

Execute a 3-tier primary evidence investigation (following deep-research-triangulator rules):
1. Formulate 2-3 falsifiable technical/business hypotheses upfront.
2. Sweep primary sources first: official GitHub repositories (architecture docs, API references, LICENSE files, and open/closed Issues/PRs revealing real bugs), primary arXiv/benchmark papers, and official vendor documentation. Discount shallow SEO comparison blogs.
3. Run at least one disconfirming search per top candidate ("<entity>" limitation OR bug OR memory leak OR license change OR migration away).
4. Return:
   - Structured comparison matrix across shared engineering/decision dimensions.
   - Exact verified URLs for raw documentation files and primary PDFs suitable for downloading and cleaning into our Gemini Notebook corpus.
   - Top 3 non-obvious production gotchas backed by exact Issue/paper citations.
```

## 2. Curriculum & Prompt-Optimization Subagent Delegation Prompt

Once primary sources and the synthesis report are ready, delegate a subagent (or dedicated optimization pass) to generate `<project_dir>/studio_prompts.json`:

```markdown
Role: Instructional Architect & Prompt-Optimizer Specialist
Learner Persona: <LEARNER_BACKGROUND, e.g., Backend Developer familiar with SQL/AST/Caches, new to Domain X>
Target Domain & Core Decisions: <DOMAIN_SUMMARY_AND_KEY_TRADEOFFS>
Target Language: <BCP-47_CODE, e.g., zh-CN or en>

Apply prompt-optimizer, veo-3-prompter, and cinematic-video-prompt rules to generate a JSON object (`studio_prompts.json`) containing dedicated prompts for all 11 Gemini Notebook Studio features (`mindmap_title`, `site`, `infographic`, `slides`, `report`, `comic`, `audio`, `video`, `video_style`, `data_table`, `flashcards`, `quiz`).

Mandatory Quality Rules:
1. Progressive 4-Stage Pedagogy: Sequence prompts from L1 visual intuition (Mind Map, Infographic, Comic) -> L2 audio-visual system deep dive (Audio, Video, Slides) -> L3 hands-on tutorial & lookup (Site, Report, Data Table) -> L4 active recall (Flashcards, Quiz).
2. Mental-Model Anchoring: Every modality must map unfamiliar domain mechanisms onto concrete concepts the learner already uses daily.
3. Durability Guard: Instruct generators to omit ephemeral minor software patch numbers and focus on enduring mechanisms, trade-offs, licensing boundaries, and actionable tuning patterns.
4. Video Style Separation: Write `video` content focus in the target language, and write `video_style` in crisp English motion-design / cinematography terms (high-contrast diagrams, cohesive hex-grade color mood, zero visual clutter).
```

## 3. Prompt-Optimized Blueprints for All 11 Studio Modalities (`studio_prompts.json`)

Use and adapt the JSON schema below (`scripts/run_studio_pipeline.py trigger-all` reads these exact keys):

```json
{
  "mindmap_title": "<Learner Persona>视角的<Domain>全栈知识体系与选型全景脑图",
  "site": "目标受众：<Learner Persona>（熟悉<Known Mental Models>，希望由浅入深掌握<Domain>工程核心细节）。任务：设计一套结构化、由浅入深、交互感强的《<Domain>全栈实战教程》单页教学网站（去掉琐碎软件小版本号）。必须遵循自顶向下的五层模块：1.【全局架构鸟瞰与心智映射】将全链路核心模块映射为受众熟知的工程概念；2.【核心机制深潜】按数据流逐层拆解底层原理、常见翻车痛点与标准解法；3.【主流开源/行业方案选型速查】对比开源协议、硬件成本、优劣势与适用场景；4.【主力工具深度调优与扩展实战】给出关键配置、API/管道集成与架构边界；5.【场景路由决策沙盒与通关自测】。",
  "infographic": "面向<Learner Persona>设计一张高清横向架构教学信息图：《<Domain>全景架构与选型路线图》。采用自上而下多段式数据流设计，清晰标注：1.每一层的心智类比；2.底层核心处理机制；3.代表性开源/主流组件选型；4.何时该用与何时坚决不该用的红线边界；5.多系统协同集成拓扑（不写琐碎小版本号）。",
  "slides": "面向<Learner Persona>制作一套12页由浅入深、重实战落地、去晦涩黑话的内训讲义《从零吃透<Domain>：架构原理、主流选型与工程实战》（去掉琐碎版本号）。章节递进：第1-2页顶层架构总览与心智模型映射；第3-6页核心子系统底层原理与防坑设计；第7-8页主流框架/模型选型矩阵与禁用红线；第9-10页核心平台深度调优与扩展配方；第11-12页完整生产落地路线图。",
  "report": "面向<Learner Persona>撰写一份体系化、由浅入深的《<Domain>工程化实战深度教程手册》（去掉琐碎小版本号）。每一章统一采用【心智类比 -> 核心痛点 -> 底层机制 -> 主流方案选型表 -> 实战调优与扩展实操】五段式结构，完整覆盖从顶层架构图、各子模块关键技术细节到行业最佳实践与避坑铁律。",
  "comic": "创作一部面向<Learner Persona>的四幕技术闯关教学漫画《<Domain>排雷通关记》。第一幕：新手采用直觉暴力做法导致典型线上翻车；第二幕：架构师引入核心结构化机制化解数据/精度危机；第三幕：揭露盲目滥用高阶复杂方案的代价并划定理性分流红线；第四幕：亮出各司其职的黄金协同架构完美闭环。",
  "audio": "打造一期专为<Learner Persona>量身定制的双人深度对谈播客《给实战派的<Domain>通关课》。角色设定：一位实战经验丰富的资深架构师带着一位一线工程师，全程用直白生动的行业类比把整套技术栈由浅入深聊透，不念枯燥数学公式与琐碎版本号。依次聊透：1.新手最容易踩的直觉误区；2.核心链路上下半场的底层机制；3.主流开源方案与模型的性价比取舍；4.高阶方案祛魅与禁用边界；5.最终落地架构定论。",
  "video": "面向<Learner Persona>制作一部结构清晰、由浅入深的可视化讲解视频《一张蓝图看懂<Domain>全栈架构与实战选型》（不展示琐碎版本号）。按一条真实数据或请求在系统中的完整生命周期，逐步动态拆解各核心模块的工作原理、开源选型位置与路由分流边界。",
  "video_style": "Clean modern dark-slate and blueprint-white engineering architecture animation, high-contrast vector system diagrams, glowing cyan and amber dataflow pipelines, crisp technical labels, clean flat infographic motion graphics, steady smooth transitions, zero visual clutter.",
  "data_table": "面向<Learner Persona>整理一份<Domain>全栈核心组件与开源模型选型速查总表（去掉琐碎版本号），覆盖全链路各技术层级。列包含：所属技术层级、组件/模型名称、开源或商用协议、算力与部署门槛、核心优势与客观短板、集成扩展方式、推荐适用场景。",
  "flashcards": "围绕<Learner Persona>必须掌握的<Domain>核心概念、选型边界、运维代价与高频排障要点生成记忆闪卡。",
  "quiz": "针对<Learner Persona>设计12道贴近真实生产排障与架构选型权衡的进阶情景测验题，覆盖各核心模块的机制辨析与禁用红线。"
}
```

## 4. Video Overview Visual Style Matrix (Veo 3 & Cinematic Principles)

Pick the English `--style-prompt` matching the domain tone:

| Domain Category | Recommended `--style-prompt` (English) |
| :--- | :--- |
| **Software / AI / Systems Engineering** | `Clean modern dark-slate (#0B1120) and blueprint-white software architecture animation, high-contrast vector system diagrams, glowing cyan and amber dataflow pipelines, crisp labels, flat infographic motion graphics, zero clutter.` |
| **Macro Finance / Market Strategy** | `Editorial financial briefing aesthetic, warm parchment (#F4F1EA) and deep navy ink (#111827) charts, crisp gold and crimson trend callouts, FT-inspired clean vector data storytelling, smooth restrained pan, zero visual noise.` |
| **Biomedicine / Science / Hardware** | `Precision scientific illustration motion graphics, clean ivory background with cobalt blue and emerald anatomical or schematic callouts, clear layered cross-sections, calm instructional pacing, zero clutter.` |
