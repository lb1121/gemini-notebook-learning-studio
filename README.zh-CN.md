<div align="center">

# Gemini Notebook Learning Studio

**把任何陌生领域，变成你的专属全模态私教课程**  
*说一句想学什么 → 自动搜集靠谱资料建库 → 生成播客 / 视频 / 课件 / 漫画 / 脑图 / 闪卡 / 测验 → 汇总成一页清爽好读的本地学习书桌*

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

## ⚡ Quick Start（三步上手，无需编程基础）

### 方式一：复制一段话发给你的 AI 助手自动安装 *(最省心推荐)*

直接复制下面这段话，发给 **Google Gemini 桌面版、Claude、Antigravity、Codex、Cursor 或 OpenClaw**：

```text
请帮我安装开源学习技能仓库 https://github.com/lb1121/gemini-notebook-learning-studio ：
1. 下载或克隆 https://github.com/lb1121/gemini-notebook-learning-studio 并运行 `./install.sh`（或直接运行 `npx skills add lb1121/gemini-notebook-learning-studio`）。
2. 确保本机优先使用 `ecc:prompt-optimizer`（上游仓库 affaan-m/ECC / everything-claude-code）来优化教学提示词；若未安装，请提示我或启用内置基础版。
3. 检查我的 Google Gemini Notebook 登录状态（`nlm login --check`），如果还没登录，请引导我完成一次登录。
```

### 方式二：下载 `.zip` 直接在界面里导入 *(完全不用碰命令行)*

前往 [**Releases 页面**](https://github.com/lb1121/gemini-notebook-learning-studio/releases/tag/v1.0.0) 下载 **`domain-research-learning-studio-v1.0.0.zip`** 和 **`frontend-design-v1.0.0.zip`**，然后在你的 AI 应用「技能管理（Skills Manager）」里直接上传即可。

### 方式三：一行命令安装 *(进阶用户可选)*

```bash
# 通过 skills 工具一键安装
npx skills add lb1121/gemini-notebook-learning-studio

# 或克隆仓库后运行通用安装脚本
git clone https://github.com/lb1121/gemini-notebook-learning-studio.git
cd gemini-notebook-learning-studio && ./install.sh
```

---

## 🎓 适合谁使用？

**你完全不需要是程序员。** 这个工具就是为每一个想把新知识快速「学明白、记住、用起来」的人准备的：

- **学生与考证党**：把厚重的教材、论文或考纲自动整理成播客串讲、知识脑图、记忆闪卡与自测练习题。
- **跨界职场人与求职者**：准备面试、转行或接手新项目时，快速吃透陌生行业的规则、术语、案例与关键对比。
- **研究人员、作家与内容创作者**：把可靠的原始资料归档到专属笔记本里，借助信息图、漫画和音频激发新角度。
- **充满好奇心的终身学习者**：不管是心理学、历史、睡眠健康、理财基础、艺术鉴赏还是前沿科技，不再淹没在几十个收藏夹标签页里。

---

## ✨ 它是怎么帮你高效学习一切领域的？

以前让 AI 做调研，往往只换回一篇动辄上万字的长文——收藏完就再也没有打开过。而 Google **Gemini Notebook (NotebookLM)** 本身能做双人播客、讲解视频、课件、漫画和测验，这个技能把繁琐的「找资料 → 写提示词 → 逐个点生成 → 到处下载」全流程串了起来：

1. **搜集靠谱的一手资料，独立建库**：自动筛选权威报告、官方文档、经典论文与实战经验，放进专门新建的 Gemini Notebook，不和你原来的笔记混在一起。
2. **用更懂你的语言生成全部 11 种学习形式**：本机优先借助 **`ecc:prompt-optimizer`** 优化提示词，按照你的背景和水平量身定制比喻与讲解节奏。
3. **汇总成一页清爽好读的本地学习书桌**：把所有内容保存到你的电脑里，并排版成一个打开就能用的单页网页（`index.html`），支持日间纸质模式与夜间深色护眼模式。

| 学习步骤 | 帮你解决什么问题 | 自动整合进书桌的学习形式 |
| :--- | :--- | :--- |
| **第一步 · 听懂全貌** | 15 分钟先建立对陌生领域的整体直觉 | **双人播客**（翻页时底栏持续播放）· **讲解视频** · **演示课件** · **交互讲义** |
| **第二步 · 看懂脉络** | 一眼看清概念之间的关系和常见误区 | **全景信息图** · **趣味叙事漫画** · **可展开收起的思维导图** |
| **第三步 · 读透重点** | 带着目录静心细读，随时检索对比细节 | **结构化深度报告**（带侧边目录）· **可搜索的对比速查表** |
| **第四步 · 测出真掌握** | 用主动回忆和即时解析把知识真正记住 | **翻页记忆闪卡** · **带解析的闯关自测题** |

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

## 💬 装好之后，直接这样说就能开始学

- *「用 `domain-research-learning-studio` 带我从零了解**行为经济学与日常决策思维**，新建专属 Gemini Notebook，生成全部 11 种学习资料并整理成一页本地学习书桌。」*
- *「用 `domain-research-learning-studio` 帮我系统学习**睡眠科学、昼夜节律和精力管理**，多用普通人能听懂的生活例子，配上播客、闪卡和自测题。」*
- *「用 `domain-research-learning-studio` 给零基础的我做一份**文艺复兴艺术与建筑史**的全模态学习手册。」*
- *「用 `domain-research-learning-studio` 梳理**个人长期投资常识与宏观指标入门**，把权威资料汇总到一个干净的笔记本里。」*

也可以在终端直接调用纯 Python 标准库工具链：

```bash
# 自检本地 nlm CLI、登录态与配套技能依赖
python3 skills/domain-research-learning-studio/scripts/bootstrap_deps.py --check

# 将已导出的 NotebookLM Studio 资产目录一键编译为交互式 HTML 研读台
python3 skills/domain-research-learning-studio/scripts/build_learning_portal.py \
  --workspace ./my-topic-studio \
  --title "行为经济学与日常决策思维学习书桌" \
  --subtitle "从常见认知偏差到更清醒的日常判断" \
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
| **`ecc:prompt-optimizer`** | [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/main/skills/prompt-optimizer/SKILL.md) | 本机优先调用的提示词优化技能，为 11 种学习形式量身定制更清晰、通俗的教学提示词 |
| **`veo-3-prompter`** | [pexoai/pexo-skills](https://github.com/pexoai/pexo-skills) | Video Overview 讲解视频的镜头节奏与分镜提示词编排 |
| **`cinematic-video-prompt`** | [Rylaispirit/cinematic-video-prompt-skill](https://github.com/Rylaispirit/cinematic-video-prompt-skill) | Infographic 信息图、Comics 漫画与视频画面的构图、光影与视觉语言控制 |

---

## 📦 版本维护与开源协议

- **当前版本**：[`v1.0.0`](CHANGELOG.md)（严格遵循 [Semantic Versioning 2.0.0](https://semver.org/lang/zh-CN/) 语义化版本规范）
- **开源协议**：基于 [Apache License 2.0](LICENSE) 许可发布。
