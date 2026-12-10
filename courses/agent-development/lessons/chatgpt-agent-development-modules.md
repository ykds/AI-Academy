# Agent 开发模块、Harness 及 Hermes 问答

> 来源为 ChatGPT 会话「Agent开发学习模块」 · 会话 ID `6b0b8cae-49c4-83e8-9e4d-03a4a21fd503` · 2026-12-10 补录（北京时间）。
> 正文按发言顺序整理。原始消息文本可从每段下方下载。平台组件可能展平显示；动态代码保留在原文中。

## 学生 · 2026-11-29 10:23

[消息原文](../resources/chatgpt-export/c96c76fa-original.txt) · 消息 ID `c96c76fa-0f40-47a4-96a5-56a801df5943`

agent 开发要学习哪些内容，按模块列一下就行

---

## 老师 · 2026-11-29 10:23

[消息原文](../resources/chatgpt-export/38f5acef-original.txt) · 消息 ID `38f5acef-d908-42d1-af72-16b6412df9f2`

以下是一套完整的 **AI Agent（智能体）开发学习路线**，按照从基础入门到生产级应用开发的顺序划分模块。

## 第一阶段：基础知识

| 模块 | 学习内容 |
|---|---|
| 01. 开发基础 | Python、异步编程、HTTP、REST API、JSON、SSE |
| 02. 大语言模型（LLM） | Transformer、Token、上下文窗口、推理机制、模型参数 |
| 03. 模型 API | OpenAI API、Claude API、流式输出、结构化输出、本地模型调用 |
| 04. Prompt Engineering | System Prompt、Few-shot、任务拆解、提示词设计与优化 |
| 05. Agent 基础原理 | Agent 架构、生命周期、感知、决策、执行、反馈循环、Agent 与 Workflow 的区别 |

## 第二阶段：Agent 核心能力

| 模块 | 学习内容 |
|---|---|
| 06. Tool Calling | Function Calling、工具定义、参数校验、工具选择、工具执行 |
| 07. Context Engineering | 上下文管理、上下文压缩、动态上下文注入、Token 管理 |
| 08. Memory（记忆） | 短期记忆、长期记忆、情景记忆、语义记忆、记忆检索 |
| 09. RAG（检索增强生成） | Embedding、向量数据库、文档切分、混合检索、Rerank、Agentic RAG |
| 10. Planning（规划） | 任务分解、ReAct、Plan-and-Execute、动态规划、重新规划 |
| 11. Reflection（反思） | 自我检查、结果验证、错误纠正、迭代优化 |
| 12. Workflow（工作流） | 状态机、DAG、条件分支、并行执行、循环执行、Human-in-the-loop |

## 第三阶段：Agent 框架与生态

| 模块 | 学习内容 |
|---|---|
| 13. Agent 框架 | LangChain、LangGraph、OpenAI Agents SDK、Claude Agent SDK |
| 14. MCP 协议 | MCP 架构、Client、Server、Tools、Resources、Prompts、Transport |
| 15. Agent Skills | 技能定义、技能发现、按需加载、渐进式披露、技能复用 |
| 16. Multi-Agent（多智能体） | 角色分工、任务委派、Supervisor、Handoff、多智能体协作 |
| 17. A2A 协议 | Agent 发现、Agent 间通信、任务委托、跨系统协作 |
| 18. Agent Harness | Agent 执行循环、工具运行环境、权限管理、状态持久化、任务恢复 |

## 第四阶段：生产级工程化

| 模块 | 学习内容 |
|---|---|
| 19. 系统架构设计 | Agent 服务化、模块解耦、模型网关、工具网关、任务调度 |
| 20. 状态与任务管理 | Checkpoint、断点恢复、长任务执行、任务取消、幂等性 |
| 21. 可靠性设计 | 超时、重试、降级、模型切换、异常处理、执行限制 |
| 22. Agent 安全 | Prompt Injection、工具权限、沙箱隔离、敏感数据保护、人工审批 |
| 23. Agent Evaluation | 评估数据集、任务成功率、工具调用准确率、轨迹评估、自动化测试 |
| 24. 可观测性 | Logging、Tracing、Metrics、执行链路追踪、问题定位 |
| 25. 性能与成本优化 | Token 优化、模型路由、缓存、并发控制、延迟优化 |
| 26. 部署与运维 | Docker、Kubernetes、CI/CD、版本管理、监控告警 |

## 第五阶段：进阶应用开发

| 模块 | 学习内容 |
|---|---|
| 27. Coding Agent | 代码理解、文件操作、终端执行、代码修改、自动测试 |
| 28. Browser Agent | 浏览器控制、网页理解、自动化操作 |
| 29. Computer Use Agent | 屏幕识别、鼠标键盘控制、桌面自动化 |
| 30. Deep Research Agent | 自主搜索、多源信息检索、信息验证、研究报告生成 |
| 31. 多模态 Agent | 图像、语音、视频理解与工具协作 |
| 32. 自主 Agent | 长周期任务、动态决策、持续执行、事件驱动 |

## 第六阶段：综合项目实战

| 项目 | 训练目标 |
|---|---|
| 项目一：从零手写 Agent | 不依赖框架，理解 Agent 核心执行机制 |
| 项目二：企业知识库 Agent | RAG、记忆、工具调用 |
| 项目三：智能运维 Agent | MCP、工具执行、权限控制、人工审批 |
| 项目四：多智能体协作系统 | 任务规划、分工、协作、结果汇总 |
| 项目五：通用 Agent 开发平台 | 技能管理、模型管理、工具管理、执行引擎、工程化部署 |

**建议学习主线：**



这套路线以**专业 Agent 开发工程师**为培养目标，而不是简单的 AI 应用使用者。

建议先掌握原生模型 API，并且不依赖任何 Agent 框架，独立实现一个具备工具调用能力的 Agent，再开始学习 LangGraph 等框架。框架会不断变化，但 Agent 的核心设计原理和工程能力才是长期有价值的知识。

---

## 学生 · 2026-11-29 10:59

[消息原文](../resources/chatgpt-export/2333e8a4-original.txt) · 消息 ID `2333e8a4-e7b9-4a47-a52d-cece23a62f79`

harness 是属于哪一块

---

## 老师 · 2026-11-29 10:59

[消息原文](../resources/chatgpt-export/21d2426e-original.txt) · 消息 ID `21d2426e-18a3-46fa-af5b-cba636c37a96`

**Agent Harness 属于 Agent 核心运行架构与工程化层。** 在上一份学习路线中，它位于第三阶段的模块 18，但实际上它贯穿第二、第三、第四阶段。

它不是单一功能，也不是某个特定框架，而是围绕 LLM 构建的一整套智能体运行机制。

## 1. Harness 在 Agent 架构中的位置

**应用层（Application）**
**LLM 模型**
**外部环境**


## 2. Harness Engineering 需要学习哪些内容

| 子模块 | 学习内容 |
|---|---|
| Agent Loop | 执行循环、终止条件、反馈机制 |
| Context Engineering | 上下文构建、压缩、裁剪、动态注入 |
| Memory Engineering | 记忆存储、检索、更新 |
| Tool Engineering | 工具注册、发现、选择、执行 |
| Skill Engineering | 技能组织、按需加载、复用 |
| Planning | 任务拆解、动态规划、重新规划 |
| Orchestration | 流程编排、子 Agent 调度 |
| Runtime | 执行环境、生命周期、资源管理 |
| State Management | 状态持久化、Checkpoint、断点恢复 |
| Security | 沙箱、权限、人工审批 |
| Reliability | 重试、容错、异常恢复 |
| Evaluation | 结果验证、执行轨迹评估 |
| Observability | 日志、Tracing、成本监控 |

## 3. 几个概念之间的关系

| 概念 | 主要解决的问题 |
|---|---|
| Prompt Engineering | 如何让模型正确理解任务 |
| Context Engineering | 如何让模型获得正确的信息 |
| Harness Engineering | 如何让模型可靠地完成任务 |
| Agent Framework | 如何利用现成组件快速构建 Agent |
| Agent Application | 如何利用 Agent 解决实际业务问题 |

例如 Claude Code、Codex 这类 Coding Agent，其能力不仅取决于底层模型，还取决于模型之外的 Harness 设计。

## 4. 学习路线调整建议

如果你的目标是深入掌握 Agent 开发，我建议将 **Harness Engineering 单独划分为一个核心学习阶段**，而不是放在框架与生态下面。

调整后的学习顺序：

1. 编程与 LLM 基础
2. Prompt Engineering
3. Context Engineering
4. Agent 核心原理
5. **Harness Engineering**
6. Agent Framework
7. MCP、Skills、A2A
8. Multi-Agent
9. 生产级工程化
10. 综合项目实战

先学习如何自己设计和实现 Harness，再学习如何使用现成框架。

**Harness Engineering 是 Agent 开发的核心知识体系之一，而不是一个可有可无的进阶知识点。**

---

## 学生 · 2026-11-29 11:00

[消息原文](../resources/chatgpt-export/ad0dcf6c-original.txt) · 消息 ID `ad0dcf6c-32c3-4107-90d1-330e75357e50`

你刚才列出一学习内容，是不包含 harness 的核心内容吗

---

## 老师 · 2026-11-29 11:00

[消息原文](../resources/chatgpt-export/59c30249-original.txt) · 消息 ID `59c30249-3f2d-49e8-a378-344ffd611cec`

**包含，而且已经覆盖了 Harness 的大部分核心内容。** 只是我刚才的学习路线在模块归类上不够严谨，将 Harness 单独列为模块 18，同时又将它的组成部分分散到了其他模块中。

具体对应关系如下：

| Harness 核心内容 | 原学习路线对应模块 |
|---|---|
| Agent Loop（执行循环） | 05. Agent 基础原理 |
| Tool Engineering（工具工程） | 06. Tool Calling |
| Context Engineering（上下文工程） | 07. Context Engineering |
| Memory（记忆管理） | 08. Memory |
| 知识检索 | 09. RAG |
| Planning（任务规划） | 10. Planning |
| Reflection（反思机制） | 11. Reflection |
| Orchestration（流程编排） | 12. Workflow |
| 外部工具接入 | 14. MCP |
| Skill Engineering（技能工程） | 15. Agent Skills |
| 子 Agent 调度与协作 | 16. Multi-Agent |
| Runtime（运行时） | 18. Agent Harness |
| 状态持久化与任务恢复 | 20. 状态与任务管理 |
| 容错与异常处理 | 21. 可靠性设计 |
| 沙箱与权限管理 | 22. Agent 安全 |
| Evaluation（评估） | 23. Agent Evaluation |
| Observability（可观测性） | 24. 可观测性 |
| 性能与成本控制 | 25. 性能与成本优化 |

## 原学习路线还需要补充什么？

主要是以下几个没有充分展开的内容：

- **环境工程（Environment Engineering）**：文件系统、终端、工作空间、环境反馈。
- **任务约束（Guardrails）**：行为约束、执行边界、循环终止条件。
- **反馈闭环（Feedback Loop）**：自动测试、结果验证、失败修正。
- **上下文生命周期**：上下文隔离、上下文污染、长任务上下文管理。
- **长期任务执行**：跨会话执行、进度记录、任务交接。
- **Harness 整体设计**：如何将各个独立模块整合成完整的智能体运行系统。

## 更合理的知识体系划分

**{item.t}**


这里的划分是为了方便学习，各模块并非完全独立。例如 Context Engineering 本身也是 Harness Engineering 的重要组成部分，但值得单独深入学习。

**所以，不需要推翻原来的学习内容，而是需要重新组织知识体系。** 将 Harness Engineering 作为 Agent 开发的核心主线，而不是与 Tool Calling、Planning 等知识点并列的普通模块。

---

## 学生 · 2026-11-29 11:01

[消息原文](../resources/chatgpt-export/cf5b8b60-original.txt) · 消息 ID `cf5b8b60-65f4-4c2b-b23a-689e5dd2e91e`

hermes 是什么

---

## 老师 · 2026-11-29 11:01

[消息原文](../resources/chatgpt-export/3a5d5bc4-original.txt) · 消息 ID `3a5d5bc4-ed4d-4e13-8c12-ff9f51ab8293`

结合我们刚才讨论的 Agent 开发和 Harness Engineering，你说的应该是 **Hermes Agent**。

Hermes Agent 是由 Nous Research 开发的、采用 MIT 开源协议的通用自主智能体，同时也是一套完整的 **Agent Harness 实现**。它支持长期记忆、自主技能学习、工具调用、任务调度和多智能体协作，并且可以独立部署。

## 一、Hermes 的架构

下面是便于学习理解的简化概念架构，并非官方源码结构图。

**用户交互层**
**LLM 模型层**
**执行环境层**


Hermes 不绑定某一个大语言模型，可以根据需要切换模型服务商。

## 二、Hermes 的核心功能

| 模块 | 功能 |
|---|---|
| Agent Loop | 自主执行多步骤任务 |
| Context | 管理和压缩上下文 |
| Memory | 跨会话记忆与历史检索 |
| Skills | 自动创建、更新和复用技能 |
| Tool Calling | 调用外部工具 |
| MCP | 扩展外部工具与服务 |
| Subagent | 子智能体委派与并行执行 |
| Scheduler | 定时任务、自动化任务 |
| Gateway | 接入不同消息平台 |
| Sandbox | 提供不同的任务执行环境 |
| Learning Loop | 从历史任务中积累经验 |



## 三、Hermes 最有特色的地方：自我学习

普通 Agent 通常依赖开发者预先设计的工具、指令和技能，而 Hermes 可以在完成任务后，将部分经验沉淀为可复用的技能。



需要注意，这里的自我学习主要是指记忆、技能和执行经验的积累，**并不是自动训练或修改底层大模型的权重。**

## 四、Hermes 与其他 Agent 技术的区别

| 名称 | 定位 |
|---|---|
| GPT、Claude | 大语言模型 |
| Hermes Models | Nous Research 的大语言模型系列 |
| LangChain | LLM 应用开发框架 |
| LangGraph | 有状态的 Agent 编排框架 |
| MCP | 工具与上下文接入协议 |
| Skills | 可复用的智能体技能规范 |
| Harness Engineering | 智能体运行系统的设计与工程方法 |
| Hermes Agent | 完整的开源 Agent Harness 及智能体应用 |
| Claude Code | 面向软件开发的智能体 |
| Codex | 面向软件开发的智能体 |

## 五、Hermes 应该放在学习路线的哪里？

我建议将 Hermes 纳入 **Harness Engineering 源码分析与实战** 模块。

学习顺序可以是：

1. Agent 基础原理
2. 从零手写 Agent Loop
3. Tool Calling
4. Context Engineering
5. Memory Engineering
6. Skill Engineering
7. Planning 与 Workflow
8. Harness Engineering
9. **Hermes Agent 源码分析**
10. 独立设计并实现自己的 Agent Harness

Hermes 非常适合作为学习 Agent 开发的参考项目，因为你可以通过一个完整的开源项目，了解之前学习的各个知识模块是如何整合到实际系统中的。

## 六、官方资源

- [GitHub 开源源码](https://github.com/NousResearch/hermes-agent)
- [官方开发文档](https://hermes-agent.nousresearch.com/docs)
- [Nous Research 官网](https://nousresearch.com/)

**Harness Engineering 是你需要掌握的技术体系，Hermes Agent 则是可以用来研究这套技术体系的实际开源项目。**

---
