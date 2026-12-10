> 来源：`~/project/agent/PROGRESS.md`。本机原进度档案的历史快照。其开头的 GitHub 同步约定属于原项目，当前知识库在本地维护。两处笔记链接改为档案内相对路径。

# Agent 开发学习进度档案

> **自动维护规则**：
> 1. **中途离开（用户说“保存进度”）**：更新「当前断点」→ `git add/commit/push` 同步至 GitHub。
> 2. **恢复学习（用户说“继续学习”）**：`git pull` → 读取「当前断点」→ 直接从断点续学，绝不重复已学内容。
> 3. **章节结束**：更新进度与薄弱点 → 将本章全部疑问按主题提炼归档至 [NOTES.md](../lessons/local-notes-source.md) → 同步 GitHub。

---

## 0. 当前断点（Resume Checkpoint）

- **当前位置**：`L2 进阶级 · 第 5 章：生产级 Agentic RAG`（第一阶段已验证，进入 Embedding 与向量检索）
- **章内微进度**：
  - [x] ① 第一阶段代码与虚构制度已创建（`rag_index.py`、`rag_agent.py`、`demo_rag_agent.py`、`knowledge/`）
  - [x] ② 导师验证：9 个离线测试通过；真实 DeepSeek 验证改写后引用回答、证据不足三轮拒答
  - [x] ③ 学习者已运行纯检索及完整 Demo：截图确认首轮无候选、改写后第二轮回答并引用 `travel.md:0`
  - [x] ③a 已区分 `question` 和 `query`。学习者运行宠物政策问题，三轮均召回了候选但证据不足，最终返回 `insufficient_evidence`
  - [x] ④a 导师验证固定教学向量的余弦检索。原问题 BM25 无候选，余弦排序中 `travel.md:0` 得分 0.800、排第一
  - [ ] ④b 模型生成 Embedding、混合检索与 Rerank 后续阶段
  - [ ] ⑤ 整章通关任务已完成
  - [ ] ⑥ 本章疑问已归档至 `NOTES.md`
- **待归档疑问暂存（本章中途提问）**：切分重叠可减少规则与条件被割裂。BM25 无共同词项时可能漏掉同义表达。检索词可以改写，评估与回答保留原始问题。召回候选后仍须判断证据是否足够。
- **下次恢复第一步**：讲解 `demo_vector_search.py` 中的候选排名与证据之间的区别，再进入 BM25 和向量召回的排名融合。当前向量为手工教学输入。

---

## 1. 学习者档案与环境配置

- **远程仓库**：`git@github.com:ykds/agent.git`（Git 身份使用仓库级 `--local` 配置）
- **编程语言**：Python（`uv` + `.venv`；换电脑后执行 `uv sync` 还原环境）
- **模型 API**：DeepSeek（OpenAI 兼容接口；换电脑后需本地复制 `.env.example` 为 `.env` 并填入 Key）
- **开始日期**：2026-11-29
- **最近更新**：2026-12-06

---

## 2. 分级进度追踪（V2 完整生产版）

### L1 入门级：跑通最小可用 Agent（已全部通关 ✅）
- [x] 第 1 章：环境搭建、流式输出与结构化输出
- [x] 第 2 章：Tool Calling（函数调用）实战
- [x] 第 3 章：手写 ReAct 循环引擎（含 L1 里程碑项目）

### L2 进阶级：记忆、知识库与可控编排
- [x] 第 4 章：Context Engineering 与记忆系统
- [ ] 第 5 章：生产级 Agentic RAG ← **下一章**
- [ ] 第 6 章：确定性 Workflow 模式
- [ ] 第 7 章：Planning 与 Reflection（含 L2 里程碑项目）

### L3 架构级：技能体系、协议生态与多智能体
- [ ] 第 8 章：Agent Skills（按需加载与渐进式披露）
- [ ] 第 9 章：MCP 协议实战
- [ ] 第 10 章：Multi-Agent 多智能体协作
- [ ] 第 11 章：主流框架落地（LangGraph & SDK 对比，含 L3 里程碑项目）

### L4 生产级：执行基座、服务化、安全与评测
- [ ] 第 12 章：Agent Harness（执行基座与安全沙箱）
- [ ] 第 13 章：服务化、可靠性与成本优化（SSE / 降级 / 路由 / 缓存）
- [ ] 第 14 章：可观测性、自动化评测与安全护栏
- [ ] 第 15 章：A2A 协议与跨系统协作（含毕业项目）

### L5 选修专题（按需解锁）
- [ ] 专题 A：Browser Agent
- [ ] 专题 B：Deep Research Agent
- [ ] 专题 C：多模态 & Computer Use Agent
- [ ] 专题 D：通用 Agent 平台架构

---

## 3. 掌握情况与薄弱点记录

| 章节 / 主题 | 状态 | 备注 / 待加强点 |
| :--- | :--- | :--- |
| 第 1 章：LLMClient、流式与结构化输出 | 已掌握 | 独立完成 DeepSeek 配置与 `SupportTicket` 扩展验证；理解 3 种调用模式及 Schema 驱动提取。 |
| 第 2 章：Tool Calling 函数调用实战 | 已掌握 | 独立完成 `write_note` 工具注册与验证；直观理解固定两轮调用局限及 Shell 安全绕过问题。 |
| 第 3 章：手写 ReAct 循环引擎 | 已掌握 | 成功跑通 4 步复合任务与 5 步代码行数统计任务，完成 L1 里程碑；观察到并发工具调用与多步 Token 膨胀现象。 |
| 第 4 章：Context Engineering 与记忆系统 | 已掌握基础 | 理解历史预算与完整输入的区别、归档不删除、会话与用户记忆作用域及 semantic/episodic 分类；用随机 session_id 验证跨会话检索。全请求硬预算、向量检索与生产可靠性尚未实现。 |

---

## 4. 学习日志

### 2026-12-03
- **完成内容**：跑通第 4 章 Demo，观察滚动摘要与长期记忆入库；完成上下文预算、历史归档、session_id/user_id 与两类记忆的阅读题。
- **通关证据**：用户将场景 B 改为随机会话 ID、保留 user_id；运行截图显示新会话读到偏好与 ReAct 经历（回答请求 prompt=164、completion=91、total=255）。复用已有 SQLite，未验证空库首跑。
- **归档**：本章知识点已合并写入 `NOTES.md` 第 4 章。
- **第 5 章启动**：已创建第一阶段 BM25 + DeepSeek 证据评估/改写/引用回答闭环；复用第 1 章 LLMClient，无新增依赖。9 个离线测试通过，真实 API 验证了第二轮改写成功和三轮证据不足拒答；具体范围与结果见 `L2_core_capabilities/ch05_agentic_rag/README.md`。
- **当前断点**：等待学习者亲手运行第 5 章纯检索模式；向量索引、混合检索与独立 Rerank 尚未实现。

### 2026-11-29
- **完成内容**：
  1. 确定技术栈为 **Python + DeepSeek**，制定 V2 分级完整生产版教案（映射 01~32 模块）。
  2. 完成整个 **L1 入门级（第 1~3 章）**：流式/结构化输出 → Tool Calling → 零框架 ReAct 引擎与复合任务通关。
  3. 搭建跨设备 Git 同步体系（`AGENTS.md` + 精确断点快照），归档第 1~3 章笔记至 [NOTES.md](../lessons/local-notes-source.md) 并推送至 GitHub。
- **当前断点**：准备进入 **L2 进阶级 · 第 4 章：Context Engineering 与记忆系统**。
