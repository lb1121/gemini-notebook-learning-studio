<div align="center">

# Gemini Notebook Learning Studio

**借助 Google Gemini Notebook (NotebookLM) 10 倍速吃透任意陌生领域**  
*一句学习指令 → 一手文献深研建库 → 11 项 Studio 全模态教学产物 → 本地零依赖一站式交互研读台*

[![Version](https://img.shields.io/badge/version-v1.0.0-0f766e?style=flat-square)](CHANGELOG.md)
[![License](https://img.shields.io/badge/license-Apache--2.0-1d4ed8?style=flat-square)](LICENSE)
[![Engine](https://img.shields.io/badge/powered_by-Gemini_Notebook_%2F_NotebookLM-b45309?style=flat-square)](https://notebooklm.google.com/)
[![Runtime](https://img.shields.io/badge/python-3.10%2B_纯标准库-374151?style=flat-square)](skills/domain-research-learning-studio/scripts/build_learning_portal.py)
[![Agent Skills](https://img.shields.io/badge/format-Agent_Skills_Spec-4f46e5?style=flat-square)](https://github.com/anthropics/skills)

**[English](README.md) · [简体中文](README.zh-CN.md)**

<br/>

<img src="docs/assets/demo-portal.gif" alt="Gemini Notebook Learning Studio 交互研读台动态演示" width="100%"/>

</div>

---

## ⚡ Quick Start（30 秒极速安装）

### 方式一：复制提示词交给 AI Agent 一键安装 *(最推荐)*

直接复制下面这段提示词，发给 **Google Gemini 桌面端、Claude Code、Codex CLI、Antigravity、Cursor、OpenCode 或 OpenClaw**：

```text
请帮我安装开源技能仓库 https://github.com/lb1121/gemini-notebook-learning-studio ：
1. 将 https://github.com/lb1121/gemini-notebook-learning-studio 克隆到临时目录并执行 `./install.sh`（或直接运行 `npx skills add lb1121/gemini-notebook-learning-studio`）。
2. 运行 `python3 ~/.agents/skills/domain-research-learning-studio/scripts/bootstrap_deps.py --install` 自动补齐配套提示词优化技能并同步到本地各 Agent 技能目录。
3. 执行 `nlm login --check` 检查我的 Gemini Notebook 登录状态；若尚未登录，请提示我在终端执行一次 `nlm login`。
```

### 方式二：终端命令行一键安装

```bash
# 使用 Agent Skills 生态 CLI
npx skills add lb1121/gemini-notebook-learning-studio

# 或克隆仓库执行通用安装脚本（自动识别并软链至 Gemini / Claude / Codex / Cursor / OpenCode / OpenClaw）
git clone https://github.com/lb1121/gemini-notebook-learning-studio.git
cd gemini-notebook-learning-studio && ./install.sh
```

### 方式三：GUI `.zip` 离线导入（Gemini 桌面版 / 网页版技能管理器）

前往 [**Releases 页面**](https://github.com/lb1121/gemini-notebook-learning-studio/releases/tag/v1.0.0) 下载 **`domain-research-learning-studio-v1.0.0.zip`** 与 **`frontend-design-v1.0.0.zip`**，在技能管理界面直接上传导入即可。

---

## ✨ 核心亮点：把碎片化检索升级为「四阶闭环研读台」

传统的 AI 调研往往生成一篇上万字的 Markdown 长文——收藏即吃灰；而 Google **Gemini Notebook (NotebookLM)** 拥有极强的多模态知识内化能力（双人播客、讲解视频、信息图、漫画、思维导图、闪卡、测验），但手动逐一编写提示词并在十几个标签页之间来回切换极易打断心流。

**`domain-research-learning-studio`** 将完整的领域攻坚压缩为一次自动化工程流水线：

1. **多源一手文献深研 + 独立 `[KB]` 建库**：自动采集标准文档、核心论文、官方架构手册与实战排障经验，提炼系统综述并统一沉淀到专属 Gemini Notebook，零污染既有知识库。
2. **提示词精调 + 子 Agent 并行生成全部 11 项 Studio 教学模态**：联动内置的 `prompt-optimizer`、`veo-3-prompter` 与 `cinematic-video-prompt` 针对你的技术背景定制教学提示词，后台并行调度生成全部 11 类产物。
3. **本地零服务端一站式交互研读台 (`index.html`)**：将所有产物导出至本地，结合 `frontend-design` 编排美学编译为单页离线可交互的 **Editorial Study Desk**（底部常驻播客播放器、可缩放 SVG 知识脑图、高清灯箱画廊、`70ch` 深度阅读排版、实时过滤选型矩阵、3D 翻转闪卡与即时判分测验）。

| 研读阶段 | 认知目标 | 本地融合的 Gemini Notebook Studio 产物 |
| :--- | :--- | :--- |
| **01 · 全局心智建立** | 15 分钟建立新领域的全局坐标系与直觉 | **Audio Overview 双人播客**（常驻底栏）· **Video Overview 讲解视频** · **Slide Deck 课件** · **Sites 交互讲义** |
| **02 · 视觉架构拆解** | 用图形化方式穿透系统边界、数据流与取舍 | **Infographic 全景信息图** · **Comics 痛点叙事漫画** · **Mind Map 交互式树状脑图** |
| **03 · 深度精读与选型** | 掌握底层机制、工程边界与生产级对比指标 | **Reports 体系化技术专著**（粘性目录）· **Data Table 实时搜索对比表**（CSV 原生解析） |
| **04 · 主动检索自测** | 用费曼式主动回忆与错题解析完成知识闭环 | **Flashcards 3D 翻转闪卡** · **Quiz 即时解析测验** + 顶部四阶掌握度进度条 |

---

## 🔐 登录与环境配置说明

本仓库**不包含任何硬编码账号、密钥或个人配置**。首次运行完整流水线前，请在本机完成以下一次性登录配置：

### 1. 安装 `notebooklm-mcp-cli` (`nlm`)

除在 Google Gemini 内直接调用 `@Gemini Notebook` 扩展外，本地全量构建与资产导出依赖开源 CLI 工具 `nlm`（建议 `v0.21.0+`）：

```bash
uv tool install notebooklm-mcp-cli
# 或使用 pipx: pipx install notebooklm-mcp-cli
```

### 2. 登录 Google 账号授权 (`nlm login`)

在本地终端执行一次浏览器登录授权，以便脚本创建 Notebook、触发 Studio 生成并下载本地教学资产：

```bash
nlm login
nlm login --check
```

> **隐私安全说明**：登录会话凭证仅由 `nlm` 保存在你本机操作系统用户目录下（如 `~/.notebooklm-mcp-cli/` 或系统钥匙串），本技能所有脚本均为本地离线标准库代码，绝不采集或外传任何账号信息。

### 3. 网络代理配置（按需可选）

若你的开发环境访问 Google 服务需要通过本地 HTTP/HTTPS 代理，请在运行前于终端环境变量中配置你自己的代理端口：

```bash
export HTTPS_PROXY="http://127.0.0.1:<你的代理端口>"
export HTTP_PROXY="http://127.0.0.1:<你的代理端口>"
```

### 4. 多 Agent 技能目录自动挂载说明

执行 `./install.sh` 或 `bootstrap_deps.py --install` 后，技能主文件统一安装在 `~/.agents/skills/`，并自动为本机已安装的 Agent 创建软链接：

- **统一安装源 (SSOT)**：`~/.agents/skills/`
- **自动识别挂载目录**：`~/.gemini/skills/`、`~/.claude/skills/`、`~/.codex/skills/`、`~/.cursor/skills/`、`~/.config/opencode/skills/`、`~/.openclaw/skills/`

---

## 🚀 使用示例（支持学习任意技术与学科领域）

安装完成后，直接用自然语言向你的 Agent 下达任意领域的学习任务：

```text
请使用 domain-research-learning-studio 带我从零系统吃透「云原生 eBPF 内核可编程与零侵入可观测性」：搜集一手权威资料新建专属 Gemini Notebook，委派子 Agent 生成全部 11 项 Studio 教学产物，并在 ./ebpf-learning-studio 下生成融合全部本地资源的交互式研读网页。
```

更多跨领域提示词示例：
- *「用 `domain-research-learning-studio` 调研 **Rust 异步运行时底层原理（Tokio 调度器、Pin/Waker 与 io_uring）**，面向有后端经验的工程师生成全套 Gemini Notebook 11 项教学资料与本地融合研读台。」*
- *「用 `domain-research-learning-studio` 系统梳理 **现代量化市场微观结构与限价订单簿（LOB）建模**，新建专属 NotebookLM 知识库并导出整合成一套本地 HTML 交互学习门户。」*

也可以在终端直接调用纯 Python 标准库工具链：

```bash
# 自检本地 nlm CLI、登录态与配套技能依赖
python3 skills/domain-research-learning-studio/scripts/bootstrap_deps.py --check

# 将已导出的 NotebookLM Studio 资产目录一键编译为交互式 HTML 研读台
python3 skills/domain-research-learning-studio/scripts/build_learning_portal.py \
  --workspace ./my-topic-studio \
  --title "云原生 eBPF 内核可编程与零侵入可观测研读台" \
  --subtitle "从 Verifier 安全校验到生产级零侵入追踪" \
  --notebook-url "https://notebooklm.google.com/notebook/<your-notebook-id>"
```

---

## 🗂️ 仓库目录结构

```text
gemini-notebook-learning-studio/
├── README.md                                        # 英文主页文档
├── README.zh-CN.md                                  # 简体中文主页文档
├── install.sh                                       # 跨 Agent 一键安装脚本
├── VERSION                                          # 语义化版本号 (1.0.0)
├── CHANGELOG.md                                     # 版本演进与发布记录
├── LICENSE                                          # Apache-2.0 开源协议
├── docs/assets/
│   ├── demo-portal.gif                              # 5 帧高分交互研读台动态演示 GIF
│   └── hero-study-desk.png                          # 研读台首页高清预览图
└── skills/
    ├── domain-research-learning-studio/             # 核心领域深研与全模态研读台技能
    │   ├── SKILL.md
    │   ├── assets/companion_skills_bundle.json      # 离线自举配套提示词技能包
    │   ├── evals/evals.json                         # 触发与流水线回归评测集
    │   ├── references/
    │   │   ├── dependency-and-harness-guide.md      # 登录鉴权、双通道调用与容错指南
    │   │   └── subagent-studio-prompts.md           # 11 项 Studio 教学产物精调提示词模板
    │   └── scripts/
    │       ├── bootstrap_deps.py                    # 依赖巡检与配套技能自动安装器
    │       ├── run_studio_pipeline.py               # 11 项 Studio 产物并行生成与导出器
    │       └── build_learning_portal.py             # 零第三方依赖 HTML/CSS/JS 研读台编译器
    └── frontend-design/                             # 轻量级人文排版与反 AI 模板感前端设计技能
        └── SKILL.md
```

---

## 🙏 致谢与引用上游仓库声明

本项目基于开源 AI Agent Skills 生态构建，特此向以下引用的上游工具与技能仓库致谢：

| 组件 / 引用技能 | 原始上游仓库地址 | 在本工作流中的职责 |
| :--- | :--- | :--- |
| **`notebooklm-mcp-cli` (`nlm`)** | [jacob-bd/gemini-notebook-mcp-cli](https://github.com/jacob-bd/gemini-notebook-mcp-cli) | Gemini Notebook / NotebookLM 建库、11 项 Studio 产物触发与本地导出核心 CLI / MCP 引擎 |
| **`frontend-design` & Agent Skills 规范** | [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/frontend-design) | 轻量级前端视觉美学指导、字体层级规范与通用 `SKILL.md` 目录标准 |
| **`prompt-optimizer`** | [getsentry/skills](https://github.com/getsentry/skills/tree/main/skills/prompt-optimizer) | 针对 Reports、Sites、Slide Deck、Flashcards 与 Quiz 的结构化教学提示词精调 |
| **`veo-3-prompter`** | [pexoai/pexo-skills](https://github.com/pexoai/pexo-skills) | Video Overview 讲解视频的镜头节奏与分镜提示词编排 |
| **`cinematic-video-prompt`** | [Rylaispirit/cinematic-video-prompt-skill](https://github.com/Rylaispirit/cinematic-video-prompt-skill) | Infographic 信息图、Comics 漫画与视频画面的构图、光影与视觉语言控制 |

---

## 📦 版本维护与开源协议

- **当前版本**：[`v1.0.0`](CHANGELOG.md)（严格遵循 [Semantic Versioning 2.0.0](https://semver.org/lang/zh-CN/) 语义化版本规范）
- **开源协议**：基于 [Apache License 2.0](LICENSE) 许可发布。
