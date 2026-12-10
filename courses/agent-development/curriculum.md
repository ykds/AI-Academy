> 来源：`~/project/agent/SYLLABUS.md`。本机 V2 教案原文。下列项目目录名指向 `~/project/agent`。

# Agent 开发实战教案（V2 完整生产版 · 分级路线）

> **技术栈**：Python + DeepSeek（OpenAI 兼容接口）  
> **设计原则**：按 **L1 入门 → L2 进阶 → L3 架构 → L4 生产 → L5 选修** 循序渐进，前置不堆砌高阶概念；每章标注对应的 **01~32 知识模块** 与 **学完掌握的能力**，保证学完即能对标生产级全栈能力。

---

## 目录结构规划

```text
agent/
├── SYLLABUS.md            # 本教案（V2 分级完整版）
├── PROGRESS.md            # 学习进度与个人档案（每章结束后自动更新）
├── L1_foundations/        # L1 入门：纯 Python 手搓最小可用 Agent
├── L2_core_capabilities/  # L2 进阶：记忆、RAG 与可控编排
├── L3_architecture/       # L3 架构：Skills、MCP、多智能体与框架
├── L4_production/         # L4 生产：Harness 沙箱、服务化、降本、评测与 A2A
└── L5_electives/          # L5 选修：垂直领域专题（按需解锁）
```

---

## L1 入门级：跑通最小可用 Agent（零框架，建立核心手感）

### 第 1 章：环境搭建、流式输出与结构化输出
- **目录**：`L1_foundations/ch01_llm_client/`
- **对应知识模块**：`01. 开发基础`（Python/JSON/HTTP）、`02. 大语言模型`（Token/上下文窗口/模型参数）、`03. 模型 API`（OpenAI 兼容 API/流式输出/结构化输出）、`04. Prompt Engineering`（System Prompt/Few-shot）
- **核心内容**：Python 虚拟环境与 DeepSeek API 配置、温度/Token/窗口参数实战、Streaming 流式打字机输出、Pydantic + Structured Outputs 强制 JSON 输出、System Prompt 与 Few-shot 写法
- **学完你能掌握什么**：独立封装可切换多厂商的通用 LLM 调用层；让模型稳定输出后端程序可直接解析的严格 JSON，不再被“模型乱回复格式”卡住
- **实战产出**：通用 `LLMClient` + 严格 JSON 校验的非结构化工单提取工具

### 第 2 章：Tool Calling（函数调用）实战
- **目录**：`L1_foundations/ch02_tool_calling/`
- **对应知识模块**：`06. Tool Calling`（Function Calling/工具定义/参数校验/工具选择/工具执行）
- **核心内容**：Tool JSON Schema 定义、Pydantic 参数校验、`ToolRegistry` 注册表设计、工具执行与**报错信息回传给模型自修复**
- **学完你能掌握什么**：打破大模型“只能聊天不能干活”的局限，掌握让模型安全、准确调用外部 HTTP API、读写本地文件、执行系统命令的标准工程写法
- **实战产出**：可扩展 `ToolRegistry` 框架 + 3 个真实工具（文件读写、Shell 执行、HTTP 请求）

### 第 3 章：手写 ReAct 循环引擎（L1 里程碑）
- **目录**：`L1_foundations/ch03_react_agent/`
- **对应知识模块**：`05. Agent 基础原理`（架构/生命周期/感知-决策-执行-反馈循环）、`10. Planning`（ReAct）、`21. 可靠性设计`（基础防死循环与超时）、`项目一：从零手写 Agent`
- **核心内容**：Agent 完整生命周期、`Thought -> Action -> Observation` 自主循环、多轮工具组合调用、`max_steps` 步数限制与单步超时兜底
- **学完你能掌握什么**：不依赖任何黑盒框架，彻底看透所有 Agent 框架的底层执行循环；能亲手写出一个能自主查文件、分析并完成复合任务的 Agent
- **实战产出（项目一）**：纯手写本地文件与终端助手 Agent

---

## L2 进阶级：记忆、知识库与可控编排（解决真实业务问题）

### 第 4 章：Context Engineering 与记忆系统
- **目录**：`L2_core_capabilities/ch04_context_memory/`
- **对应知识模块**：`02. 大语言模型`（上下文窗口限制）、`07. Context Engineering`（上下文管理/压缩/动态注入/Token 管理）、`08. Memory`（短期记忆/长期记忆/情景记忆/语义记忆/记忆检索）
- **核心内容**：Token 精确计算与预算控制、滑动窗口与历史摘要压缩、动态上下文注入、Session 短期持久化（SQLite）+ 长期记忆（情景/语义事实抽取与检索）
- **学完你能掌握什么**：解决多轮对话“聊长了就忘、Token 费用爆炸”的痛点，具备设计跨会话记住用户偏好与历史事实的记忆架构能力
- **实战产出**：带自动压缩与长短期持久化记忆的对话模块

### 第 5 章：生产级 Agentic RAG
- **目录**：`L2_core_capabilities/ch05_agentic_rag/`
- **对应知识模块**：`09. RAG`（Embedding/向量数据库/文档切分/混合检索/Rerank/Agentic RAG）
- **核心内容**：文档切分策略、Embedding 向量库、混合检索（BM25 + 向量）、Rerank 重排、**Agent 自主改写 Query 与检索相关性评估闭环**
- **学完你能掌握什么**：解决传统 RAG“查不到、答非所问”的线上顽疾，能搭建具备“检索 → 评估 → 改写重试”自纠错能力的企业级知识库检索系统
- **实战产出**：本地企业文档 Agentic RAG 问答系统

### 第 6 章：确定性 Workflow 模式
- **目录**：`L2_core_capabilities/ch06_workflows/`
- **对应知识模块**：`01. 开发基础`（异步编程）、`04. Prompt Engineering`（任务拆解）、`05. Agent 基础原理`（Agent 与 Workflow 的区别）、`12. Workflow`（DAG/条件分支/并行执行/循环执行）
- **核心内容**：清晰划分“何时用确定性 Workflow、何时用自主 Agent”；手写 Anthropic 推荐的 3 种高频范式——Routing（意图路由）、Prompt Chaining（链式流水线）、Parallelization（`asyncio` 并发与聚合）
- **学完你能掌握什么**：避免“什么都塞给一个 Agent”导致的不可控和慢响应，能用低成本、高确定性的编排模式落地 80% 的企业业务场景
- **实战产出**：3 套可直接复用于生产业务的 Workflow 模板代码

### 第 7 章：Planning 与 Reflection（规划与自纠错 · L2 里程碑）
- **目录**：`L2_core_capabilities/ch07_plan_reflect/`
- **对应知识模块**：`10. Planning`（任务分解/Plan-and-Execute/动态规划/重新规划）、`11. Reflection`（自我检查/结果验证/错误纠正/迭代优化）、`项目二：企业知识库 Agent`
- **核心内容**：Planner 任务清单拆解、Executor 逐步执行、Reflector 结果校验与反思、失败触发 Replanner 动态重规划
- **学完你能掌握什么**：让 Agent 具备处理多步骤复杂任务的能力（如“先查文档 → 再查订单 → 校验异常 → 生成处理方案”），并在中途失败时自动修正方案
- **实战产出（项目二）**：企业知识库问答与自动工单处理 Agent（融合 RAG + 记忆 + 工具 + 规划）

---

## L3 架构级：技能体系、协议生态与多智能体（现代 Agent 架构）

### 第 8 章：Agent Skills（技能按需加载与渐进式披露）
- **目录**：`L3_architecture/ch08_skills/`
- **对应知识模块**：`15. Agent Skills`（技能定义/技能发现/按需加载/渐进式披露/技能复用）、`07. Context Engineering`（动态上下文注入）
- **核心内容**：`SKILL.md` 技能元数据与指令规范、技能自动发现、**渐进式披露（Progressive Disclosure）**机制（平时只暴露摘要，命中任务才动态加载完整指令与脚本）
- **学完你能掌握什么**：掌握 Claude Code 等现代顶级 Agent 的核心上下文工程架构，解决“工具和业务规则上百条时直接撑爆提示词、准确率暴跌”的难题
- **实战产出**：支持热插拔本地 `SKILL.md` 的动态技能加载引擎

### 第 9 章：MCP（Model Context Protocol）实战
- **目录**：`L3_architecture/ch09_mcp/`
- **对应知识模块**：`14. MCP 协议`（MCP 架构/Client/Server/Tools/Resources/Prompts/Transport）
- **核心内容**：MCP Client/Server 协议架构、Stdio 本地传输与 SSE/Streamable HTTP 远程传输、Tools / Resources / Prompts 三大原语开发
- **学完你能掌握什么**：把工具层与 Agent 代码彻底解耦，既能手写标准化 MCP Server 暴露公司内部系统能力，也能直接复用开源社区海量现成 MCP 工具
- **实战产出**：自定义 MCP Server + 自建 Agent 作为 MCP Client 完成调用

### 第 10 章：Multi-Agent 多智能体协作
- **目录**：`L3_architecture/ch10_multi_agent/`
- **对应知识模块**：`16. Multi-Agent`（角色分工/任务委派/Supervisor/Handoff/多智能体协作）、`项目四：多智能体协作系统`
- **核心内容**：子 Agent 上下文隔离原则、Supervisor（总控调度）架构、Handoff（角色交接）架构、并行委派与结果汇总
- **学完你能掌握什么**：懂得何时以及如何拆分多角色协作，避免单 Agent 既写代码又做审查导致的角色混乱与上下文污染
- **实战产出（项目四）**：调研员 + 编码员 + 审查员三角色多智能体协作系统

### 第 11 章：主流框架落地（LangGraph & SDK 对比 · L3 里程碑）
- **目录**：`L3_architecture/ch11_frameworks/`
- **对应知识模块**：`12. Workflow`（状态机/Human-in-the-loop）、`13. Agent 框架`（LangGraph/OpenAI Agents SDK/Claude Agent SDK）、`20. 状态任务管理`（Checkpoint/断点恢复）
- **核心内容**：LangGraph `StateGraph` 状态机与条件边、`Checkpointer` 持久化断点续传、**Human-in-the-loop（高危操作暂停等待人工审批再继续）**；横向对比主流框架选型策略
- **学完你能掌握什么**：从“手写玩具”平滑过渡到工业级框架，能根据团队业务快速做框架选型，并实现可暂停、可人工介入审批的生产工作流
- **实战产出**：带断点续传与人工审批节点的 LangGraph 状态机 Agent

---

## L4 生产级：执行基座、服务化、安全与评测（真正可上线）

### 第 12 章：Agent Harness（执行基座与安全沙箱）
- **目录**：`L4_production/ch12_harness/`
- **对应知识模块**：`18. Agent Harness`（执行循环/工具运行环境/权限管理/状态持久化/任务恢复）、`20. 状态任务管理`（长任务执行/任务取消/幂等性）、`22. Agent 安全`（工具权限/沙箱隔离/人工审批）
- **核心内容**：工具运行环境抽象、子进程/Docker 沙箱隔离执行、工具权限分级（只读放行 / 写入确认 / 高危拦截）、长任务状态恢复、取消信号处理与工具调用幂等性
- **学完你能掌握什么**：构建真正敢放上线的执行底座，防止 Agent 误删生产文件、越权执行危险命令，或长任务中途崩溃后无法安全重试
- **实战产出**：带权限策略与沙箱隔离的 Agent Harness 执行基座

### 第 13 章：服务化、可靠性与成本优化
- **目录**：`L4_production/ch13_serving_cost/`
- **对应知识模块**：`01. 开发基础`（REST API/SSE/异步）、`03. 模型 API`（本地/备用模型调用）、`19. 系统架构设计`（服务化/模块解耦/模型网关/工具网关/任务调度）、`21. 可靠性设计`（超时/重试/降级/模型切换/异常处理/执行限制）、`25. 性能与成本优化`（Token 优化/模型路由/缓存/并发控制/延迟优化）
- **核心内容**：FastAPI + **SSE 流式接口服务化**、异步并发限流、超时/指数退避重试/主备模型自动降级切换、**大小模型路由（简单任务小模型、复杂任务大模型）+ Prompt Caching 降本**
- **学完你能掌握什么**：把本地脚本变成高可用、低延迟、成本可控的后端微服务，扛住线上并发与上游大模型 API 抖动
- **实战产出**：支持流式推送、自动降级与模型路由的 Agent HTTP API 服务

### 第 14 章：可观测性、自动化评测与安全护栏
- **目录**：`L4_production/ch14_eval_observability/`
- **对应知识模块**：`22. Agent 安全`（Prompt Injection/敏感数据保护）、`23. Agent Evaluation`（评估数据集/任务成功率/工具调用准确率/轨迹评估/自动化测试）、`24. 可观测性`（Logging/Tracing/Metrics/执行链路追踪/问题定位）
- **核心内容**：Langfuse 全链路 Tracing（记录每步输入输出/耗时/Token/费用）、构建评测集与自动化回归测试（任务成功率、工具调用准确率、轨迹评估、LLM-as-a-Judge）、Prompt 注入检测与 PII 敏感数据脱敏
- **学完你能掌握什么**：告别“靠肉眼试几次就上线”的盲人摸象，做到每次改 Prompt 或换模型都能用数据量化好坏，线上出 Bug 能秒级回溯完整调用链路
- **实战产出**：自动化评测脚本 + Tracing 监控接入 + 安全护栏中间件

### 第 15 章：A2A 协议与端到端毕业实战（L4 里程碑）
- **目录**：`L4_production/ch15_a2a_capstone/`
- **对应知识模块**：`17. A2A 协议`（Agent 发现/Agent 间通信/任务委托/跨系统协作）、`26. 部署与运维`（Docker 容器化/基础 CI 与监控告警）、`27. Coding Agent`、`项目三：智能运维 Agent`
- **核心内容**：A2A 协议（Agent Card 发现、任务委托、与 MCP 的架构互补）、Dockerfile 容器化打包与环境变量/健康检查规范
- **学完你能掌握什么**：打通跨系统多 Agent 互联标准，并独立交付一个包含前端流式交互/API、沙箱、评测集、容器化部署的完整生产级 Agent 产品
- **毕业项目（二选一）**：
  - **项目 A（27. Coding Agent）**：生产级终端编程助手（代码检索 + 精准修改 + 沙箱跑单测 + 报错自修复 + 评测集）
  - **项目 B（项目三：智能运维 Agent）**：企业运维/客服 Agent（Agentic RAG + MCP 运维工具 + 高危操作人工审批 + SSE 服务化 + Docker 部署）

---

## L5 选修专题（主线完成后按兴趣解锁）

- **专题 A：`28. Browser Agent`** — Playwright 浏览器控制、DOM 理解与网页自动化操作（学完可做自动填表、竞品巡检、网页 RPA）
- **专题 B：`30. Deep Research Agent` & `32. 自主 Agent`** — 多源自主搜索、信息交叉验证、长周期事件驱动执行与深度研究报告生成
- **专题 C：`29. Computer Use Agent` & `31. 多模态 Agent`** — 接入视觉/语音模型（如 Gemini / Claude / Qwen-VL），实现屏幕识别、鼠标键盘控制与多模态工具协作
- **专题 D：`19. 系统架构设计`进阶 & `项目五：通用 Agent 开发平台`** — 多租户模型网关、工具网关、技能市场、统一执行引擎与 K8s 工程化部署架构
