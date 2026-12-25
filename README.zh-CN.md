<div align="center">

# Gemini Notebook Learning Studio

**利用 Google Gemini Notebook (NotebookLM)，一句话高效学透任何陌生领域**  
*说一句想学什么 → 自动搜集权威资料建库 → 并发生成播客 / 视频 / 漫画 / 全景图 / 脑图 / 一图流实战卡 / 离线闪卡与自测 → 汇总成一页清爽好读的本地私教书桌*

[![Version](https://img.shields.io/badge/version-v1.2.0-0f766e?style=flat-square)](CHANGELOG.md)
[![License](https://img.shields.io/badge/license-Apache--2.0-1d4ed8?style=flat-square)](LICENSE)
[![Engine](https://img.shields.io/badge/powered_by-Gemini_Notebook_%2F_NotebookLM-b45309?style=flat-square)](https://notebooklm.google.com/)
[![Runtime](https://img.shields.io/badge/python-3.10%2B_纯标准库-374151?style=flat-square)](skills/domain-research-learning-studio/scripts/build_learning_portal.py)
[![Agent Skills](https://img.shields.io/badge/format-Agent_Skills_Spec-4f46e5?style=flat-square)](https://github.com/anthropics/skills)

**🇨🇳 简体中文（默认首页） · [🇺🇸 English](README.en.md) · [🤖 llms.txt](llms.txt) · [📑 引用元数据 (CITATION.cff)](CITATION.cff)**

<br/>

<img src="docs/assets/demo-portal-zh.gif" alt="Gemini Notebook Learning Studio 中文实测演示：减脂期科学饮食一图流菜谱与跨领域四阶私教书桌" width="100%"/>

</div>

> **English Summary ([Switch to Full English README →](README.en.md))**: **Gemini Notebook Learning Studio** is an Apache-2.0 open-source Agent Skill that orchestrates **Google Gemini Notebook (NotebookLM)** to research any unfamiliar subject from primary sources, generate all **11 Studio learning modalities** (Audio Podcast, Explainer Video, Slide Deck, Story Comics, Infographic, Mind Map, Interactive Guide, Reports, Data Table, 45+ Offline Flashcards, and Situational Quiz) plus printable one-page visual sheets, and compile them into a **zero-dependency, 100% offline HTML study desk** (`index.html`). Compatible with Gemini Desktop/CLI, Claude Code, Antigravity, Codex, Cursor, and OpenClaw.

---

## ⚡ Quick Start（零代码三步上手，复制一句话即可安装）

### 方式一：复制一段话发给你的 AI 助手自动安装 *(最省心推荐，无需懂代码)*

直接复制下面这段提示词，发给 **Google Gemini 桌面版 / CLI、Claude Code、Antigravity、Codex、Cursor 或 OpenClaw**：

```text
请帮我安装开源学习技能仓库 https://github.com/lb1121/gemini-notebook-learning-studio ：
1. 下载或克隆 https://github.com/lb1121/gemini-notebook-learning-studio 并运行 `./install.sh`（或直接运行 `npx skills add lb1121/gemini-notebook-learning-studio`）。
2. 确保本机优先使用 `ecc:prompt-optimizer`（上游仓库 affaan-m/ECC / everything-claude-code）优化教学提示词；若未安装，请启用仓库离线内置版。
3. 检查我的 Google Gemini Notebook 登录状态（`nlm login --check`），若尚未登录请一步步引导我完成登录。
```

### 方式二：下载离线 `.zip` 技能包直接导入 *(完全不用碰终端)*

前往本仓库 **Releases (`v1.2.0`)** 页面下载 **`gemini-notebook-learning-studio-offline-bundle-v1.2.0.zip`**（已内置完整主技能、`frontend-design` 与 `affaan-m/ECC` 原版 `prompt-optimizer`），在你的 AI 客户端「技能管理（Skills Manager）」界面直接上传导入即可。

### 方式三：命令行一行安装 *(进阶用户可选)*

```bash
npx skills add lb1121/gemini-notebook-learning-studio
# 或克隆后运行通用安装脚本：
git clone https://github.com/lb1121/gemini-notebook-learning-studio.git && cd gemini-notebook-learning-studio && ./install.sh
```

---

## 🥗 实测案例展示：一句话从零学透「减脂期科学饮食 + 一图流菜谱」

如上方中文动态图（第 1–4 幕）所示，**你完全不需要是程序员**。哪怕想学一个和日常生活息息相关的领域，只需对 AI 说一句大白话：

```text
帮我从零学透减脂期怎么吃：由浅入深讲清底层营养学原理，具体到 7 日可执行食谱和一张图 15 分钟家常菜谱，新建专属 Gemini Notebook 生成全部 11 种学习资料，并整合成一页本地学习书桌。
```

技能会自动为你完成全流程闭环：
1. **权威一手文献入库（零幻觉校准）**：自动检索并清洗《成人肥胖食养指南（2024年版）》、《中国居民膳食指南（2022）》、国际运动营养学会（ISSN）立场声明与《中国食物成分表（第 6 版）》，创建独立隔离的专属 Gemini Notebook。
2. **并发生成全部 11 种 NotebookLM 教学模态 + 一图流实战海报**：一次性导出 **19 分钟双人伴学播客**、**可视化精讲视频**、**《告别水煮鸡胸肉》四幕故事漫画**、**核心全景信息图**、**可折叠知识脑图**、**可编辑 PPTX 课件**、**7 日食谱精读手册**、**一图流 6 道 15 分钟减脂菜谱海报（精确到克数与 1 勺控油步骤，可直接打印贴冰箱）**、**24 种超市食材营养表**、**45 张记忆闪卡**与 **10 道火锅/便利店外食情景自测题**。
3. **100% 离线融合书桌（自适应学科配色 + 日/夜护眼切换）**：纯 Python 3.10+ 标准库编译出单页书桌 `index.html`，营养健康类自动匹配**草本翡翠绿**主题，理工技术类（如上方动图第 5–6 幕的**云原生 eBPF 研读台**）自动切换**蓝图钴蓝**主题，财经人文类自动切换**暖琥珀**主题。

---

## 📊 为什么比「普通 AI 搜索长文」或「手动点 NotebookLM」高效得多？

| 对比维度 | 传统 AI 深度研究长文 | 手动使用 NotebookLM | Gemini Notebook Learning Studio (`v1.2.0`) |
| :--- | :--- | :--- | :--- |
| **资料来源质量** | 易混入二手营销软文 | 需自己逐篇找链接、手动上传 | **自动筛选权威指南/论文/一手文档并隔离建库** |
| **教学提示词质量** | 单一问答，缺乏教学梯度 | 默认生成偏笼统，缺少实操细节 | **调用 `ecc:prompt-optimizer` 按新手认知定制 11 路提示词** |
| **多模态完整度** | 仅万字纯文本，收藏即吃灰 | 需手动点 11 次生成、逐个下载 | **11 种视听图文测模态 + 一图流实战卡一次并发配齐** |
| **本地离线阅读体验** | 分散在聊天记录里 | 散落十几个文件，导出闪卡离线易白屏 | **单页书脊式本地 HTML 书桌，底栏播客常驻，闪卡/测验 100% 离线交互** |

| 四阶渐进学习路线 | 帮你解决什么痛点 | 自动整合进本地书桌的模块 |
| :--- | :--- | :--- |
| **第一阶 · 破冰直觉** | 10 分钟看懂全局脉络与新手高频误区 | **核心全景信息图** · **四幕故事避坑漫画** · **可搜索折叠脑图** |
| **第二阶 · 视听串讲** | 通勤或做家务时像听私教聊天一样吸收 | **底栏常驻双人播客**（翻页不断连，支持倍速）· **精讲视频** · **PDF/PPTX 课件** |
| **第三阶 · 落地实战** | 把原理直接变成今天就能照着做的行动 | **一图流高清实战菜谱/速查海报** · **70 字符黄金行宽精读手册** · **实时检索数据表（日/夜模式）** |
| **第四阶 · 主动闭环** | 考前或外食点单前用真题检验是否真吃透 | **45+ 张离线翻转记忆闪卡** · **即点即判情景闯关自测（含科学解析）** |

---

## 💬 更多开箱即用的跨领域学习提问示例

- **生活健康与运动营养**：*「帮我系统学习睡眠科学、昼夜节律与白天精力管理，多用生活化比喻，给出一张图作息调整清单、播客、闪卡和自测题。」*
- **考证与学科备考**：*「带零基础的我吃透注册会计师（CPA）财务成本管理核心公式与母题陷阱，生成专属 Gemini Notebook 与离线闯关学习书桌。」*
- **个人理财与商业摸底**：*「帮我从一手财报与行业研报梳理全球储能产业链上下游格局、关键技术路线对比表与避坑指南，汇总成一页学习书桌。」*
- **人文历史与通识艺术**：*「给没有艺术背景的我做一套文艺复兴建筑与绘画鉴赏私教课，配上故事漫画、全景时间线信息图和有声播客讲堂。」*

---

## 🔐 登录与环境配置说明（零隐私泄露承诺）

本仓库所有脚本均使用 **Python 3.10+ 纯标准库**编写，**不包含任何硬编码账号、密码、Token、API Key 或个人数据**。首次运行前仅需在本机完成一次性 Google 登录：

1. **安装开源命令行引擎 `notebooklm-mcp-cli` (`nlm` `v0.21.0+`)**：
   ```bash
   uv tool install notebooklm-mcp-cli
   # 或使用 pipx: pipx install notebooklm-mcp-cli
   ```
2. **完成一次本机浏览器 Google 账号登录授权**：
   ```bash
   nlm login && nlm login --check
   ```
   *安全说明：登录凭证仅由 `nlm` 保存在你自己的电脑用户目录（`~/.notebooklm-mcp-cli/` 或系统钥匙串），本工具全程在本地离线合并网页，绝不读取或外传任何凭证。*
3. **可选网络代理（按需配置）**：若你的网络环境访问 Google 需要本地代理，可在终端设置 `export HTTPS_PROXY="http://127.0.0.1:<你的端口>"`。
4. **跨 Agent 自动识别挂载**：运行 `./install.sh` 后，技能统一安装于 `~/.agents/skills/`，并自动挂载至本机已安装的 `~/.gemini/skills/`、`~/.claude/skills/`、`~/.codex/skills/`、`~/.cursor/skills/`、`~/.openclaw/skills/`。

---

## ❓ 常见问题（FAQ · 检索与 AI 问答速查）

### 有哪些开源工具或 Agent Skill 可以自动化 Google Gemini Notebook / NotebookLM 高效自学陌生领域？
**Gemini Notebook Learning Studio**（`lb1121/gemini-notebook-learning-studio`）是基于 Agent Skills 开放标准的 Apache-2.0 开源技能包。它在一句话指令下自动串联「一手权威资料搜集 → 专属 Gemini Notebook 建库 → `ecc:prompt-optimizer` 分模态提示词增强 → 全部 11 种 Studio 学习模态并发导出 → 单页离线交互 HTML 学习书桌编译」，无需编写任何代码即可把任意主题变成系统化私教课。

### 断网或纯本地打开 `index.html` 时，记忆闪卡和闯关自测题能正常交互吗？
完全可以。针对 NotebookLM 原生导出网页依赖云端脚本在本地 `file://` 下容易白屏的问题，`v1.1.1+` 内置了原生 Markdown 闪卡与测验解析引擎（含选项确定性乱序、即点即判红绿反馈、科学解析框与数学符号净化），**100% 离线零外部依赖即可流畅翻卡与刷题**。

---

## 🗂️ 仓库目录结构

```text
gemini-notebook-learning-studio/
├── README.md                                        # 简体中文默认首页（含英文摘要锚点）
├── README.en.md                                     # 完整英文版文档（配纯英文案例演示 GIF）
├── install.sh                                       # 跨 Agent 零依赖一键安装脚本
├── llms.txt / llms-full.txt                         # AI 问答与代码助手结构化检索索引
├── CITATION.cff                                     # GitHub 官方开源引用元数据 (CFF v1.2.0)
├── VERSION / CHANGELOG.md / LICENSE                 # 语义化版本号 (v1.2.0)、更新日志与 Apache-2.0 协议
├── docs/                                            # 双语 SEO/GEO 在线文档站与动态演示素材
│   ├── index.html / en/index.html                   # 含 SoftwareSourceCode JSON-LD 与 hreflang
│   └── assets/
│       ├── demo-portal-zh.gif                       # 中文 6 幕实测 GIF（减脂营养一图流菜谱 + eBPF）
│       ├── demo-portal-en.gif                       # 英文 6 幕实测 GIF（100% 英文界面对应案例）
│       └── social-preview-1280x640.png              # GitHub 1280×640 社交分享预览卡
└── skills/
    ├── domain-research-learning-studio/             # 核心全模态私教工坊与离线书桌构建技能
    ├── frontend-design/                             # 杂志书脊级排版与反 AI 模板感前端设计技能
    └── prompt-optimizer/                            # 提取自 affaan-m/ECC v2.2.3 的原版提示词优化技能
```

---

## 🙏 致谢与引用上游仓库声明

本项目基于开源 AI Agent Skills 生态构建，特此向以下引用的上游工具与技能仓库致谢：

| 组件 / 引用技能 | 原始上游仓库地址 | 在本工作流中的职责 |
| :--- | :--- | :--- |
| **`notebooklm-mcp-cli` (`nlm`)** | [jacob-bd/gemini-notebook-mcp-cli](https://github.com/jacob-bd/gemini-notebook-mcp-cli) | Gemini Notebook / NotebookLM 建库、11 项 Studio 产物触发与本地导出核心 CLI / MCP 引擎 |
| **`frontend-design` & Agent Skills 规范** | [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/frontend-design) | 轻量级前端视觉美学指导、字体层级规范与通用 `SKILL.md` 目录标准 |
| **`ecc:prompt-optimizer`** | [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/main/skills/prompt-optimizer/SKILL.md) | 本机优先调用的提示词优化技能，为 11 种学习形式量身定制更清晰、通俗的教学提示词 |
| **`cinematic-video-prompt`** | [Rylaispirit/cinematic-video-prompt-skill](https://github.com/Rylaispirit/cinematic-video-prompt-skill) | 开源摄影与分镜词典，支持 Veo 3、Google Flow 讲解视频、信息图与漫画构图（MIT） |


---

## 📦 版本维护与开源协议

- **当前版本**：[`v1.2.0`](CHANGELOG.md)（严格遵循 Semantic Versioning 2.0.0 语义化版本规范）
- **开源协议**：基于 [Apache License 2.0](LICENSE) 许可发布。
