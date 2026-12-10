下面重新补齐 **AI-Academy V2.0 技术设计方案第十一至十五章**。

本次按照之前确定的架构进行重建，并将后来讨论的 Codex、Claude Code、Gemini CLI 多平台兼容、公共指令独立管理等设计纳入其中。这不是缺失章节的逐字恢复，而是整合已有设计后的更新版本，可以直接与第十六至二十八章衔接。

# **十一、V2.0 完整目录结构**

V2.0 的目录结构需要满足以下设计目标：

- 教学业务与 AI 平台解耦。
- 教学能力模块化、可复用。
- 各学科独立管理，共享公共教学能力。
- 教学资料与结构化学习状态分离。
- 支持历史追溯、状态校验和异常恢复。
- 支持未来升级为独立的 AI 教学应用。

## **11.1 完整项目目录**

AI-Academy/

项目根目录

README.md

项目介绍及使用指南

AGENTS.md

Codex 入口指令

CLAUDE.md

Claude Code 入口指令

GEMINI.md

Gemini CLI 入口指令

teacher-protocol.md

通用教师协议

CHANGELOG.md

系统版本变更记录

config/

全局配置

academy.yaml

learning-modes.yaml

policies/

教学规则

assessment-policy.md

grading-policy.md

knowledge-boundary.md

data-integrity.md

harness/

教学编排核心

instructions.md

router.md

context-policy.md

state-machine.yaml

guardrails.md

skills/

可复用教学能力

workflows/

教学工作流

schemas/

结构化数据规范

courses/

学科知识库

tools/

公共教学工具

scripts/

状态管理及校验程序

evaluations/

教学质量评估

tests/

程序自动化测试

templates/

教学文档模板

prompts/

常用任务提示词

adapters/

AI 平台适配器

docs/

系统设计与迁移文档

以上是 V2.0 的完整目标结构，并不意味着第一期必须实现所有目录中的功能。

下面分别展开核心目录。

## **11.2 config：全局配置**

```
config/
├── academy.yaml
└── learning-modes.yaml
```

| 文件                  | 职责                    |
| ------------------- | --------------------- |
| academy.yaml        | 系统版本、默认语言、文件规范、默认教学配置 |
| learning-modes.yaml | 不同教学模式的行为配置           |

配置负责描述系统参数，不承担具体教学逻辑。

## **11.3 policies：教学规则**

```
policies/
├── assessment-policy.md
├── grading-policy.md
├── knowledge-boundary.md
└── data-integrity.md
```

将通用教师协议中需要独立维护的规则进一步细化。

例如，评分规则由 `grading-policy.md` 统一定义，批改 Skill 引用该规则，而不是在每个 Skill 中重复定义。

## **11.4 harness：教学编排核心**

```
harness/
├── instructions.md
├── router.md
├── context-policy.md
├── state-machine.yaml
└── guardrails.md
```

这是整个 V2.0 最核心的目录之一。

| 文件                 | 职责          |
| ------------------ | ----------- |
| instructions.md    | 平台无关的公共运行指令 |
| router.md          | 教学意图识别及任务路由 |
| context-policy.md  | 上下文选择与加载策略  |
| state-machine.yaml | 教学状态及合法转换规则 |
| guardrails.md      | 教学执行约束与异常处理 |

V2.0 中，这些文件主要由现有 Agent 运行环境读取并执行，部分确定性规则通过 Python 程序校验。

因此，它属于一个轻量级、混合式的 Agent Harness，而不是已经完全程序化的独立 Agent 框架。

## **11.5 skills：教学能力模块**

```
skills/
├── initialize-course/
│   └── SKILL.md
├── resume-course/
│   └── SKILL.md
├── teach-lesson/
│   └── SKILL.md
├── answer-question/
│   └── SKILL.md
├── grade-assignment/
│   └── SKILL.md
├── remedial-teaching/
│   └── SKILL.md
├── generate-exam/
│   └── SKILL.md
├── grade-exam/
│   └── SKILL.md
├── review-course/
│   └── SKILL.md
├── update-progress/
│   └── SKILL.md
├── create-teaching-lab/
│   └── SKILL.md
└── export-course/
    └── SKILL.md
```

每个 Skill 都可以根据复杂度进一步扩展。

```
skills/grade-assignment/
├── SKILL.md
├── references/
│   ├── grading-method.md
│   └── error-classification.md
├── assets/
│   └── assessment-template.md
└── scripts/
    └── validate-score.py
```

其中 `references/`、`assets/`、`scripts/` 都是可选目录。

公共评分规则仍然由 `policies/` 管理，公共校验程序由根目录的 `scripts/` 管理，Skill 内部只保存自身专属资源，避免重复实现。

## **11.6 workflows：教学工作流**

```
workflows/
├── mastery-learning.md
├── casual-learning.md
└── project-based-learning.md
```

| 工作流                    | 教学方式  | 适用场景      |
| ---------------------- | ----- | --------- |
| mastery-learning       | 掌握式教学 | 设计、正式理论课程 |
| casual-learning        | 兴趣学习  | 宝可梦等娱乐知识  |
| project-based-learning | 项目实战  | 编程、视频制作等  |

工作流决定多个教学 Skills 如何组合，而 Skill 只负责完成一项具体任务。

未来增加新的教学模式时，不需要重新实现所有教学 Skills。

## **11.7 schemas：数据模型规范**

```
schemas/
├── course.schema.json
├── course-state.schema.json
├── knowledge-point.schema.json
├── mastery.schema.json
├── assignment.schema.json
├── assessment.schema.json
├── pending-tasks.schema.json
├── learning-event.schema.json
└── session.schema.json
```

JSON Schema 用于校验数据结构，例如必填字段、字段类型、枚举值和数值范围。

跨文件一致性、评分计算和晋级条件等业务规则，则由 Python 校验程序负责。

## **11.8 courses：学科知识库**

```
courses/
├── visual-design/
├── vocal-music/
├── pokemon/
├── agent-development/
├── ai-video/
└── ai-self-media/
```

每门学科使用统一的目录规范，但可以拥有不同的教学模式、教学资源和专属规则。

以视觉设计与审美课程为例：

```
courses/visual-design/
├── README.md
├── course.yaml
├── curriculum.yaml
├── curriculum.md
├── student-profile.md
├── teaching-policy.md
├── learning-progress.md
├── knowledge/
│   └── knowledge-points.json
├── state/
│   ├── course-state.json
│   ├── mastery.json
│   └── pending-tasks.json
├── lessons/
│   ├── 01-01/
│   └── 01-02/
├── assignments/
│   ├── 01-01/
│   └── 01-02/
├── submissions/
├── assessments/
├── sessions/
├── events/
│   └── learning-events.jsonl
├── resources/
├── assets/
│   ├── images/
│   ├── diagrams/
│   ├── audio/
│   └── video/
└── labs/
```

### **学科目录职责**

| 文件或目录                | 保存内容         |
| -------------------- | ------------ |
| course.yaml          | 学科配置及教学模式    |
| curriculum.yaml      | 结构化课程大纲      |
| curriculum.md        | 供学生阅读的课程大纲   |
| student-profile.md   | 学生基础、目标、学习偏好 |
| teaching-policy.md   | 学科专属教学规则     |
| learning-progress.md | 可阅读的学习进度报告   |
| knowledge/           | 知识点定义及依赖关系   |
| state/               | 当前学习状态       |
| lessons/             | 完整课堂教学内容     |
| assignments/         | 作业题目及评分标准    |
| submissions/         | 学生原始答案       |
| assessments/         | 历次批改及考核记录    |
| sessions/            | 每次学习会话记录     |
| events/              | 追加式教学事件日志    |
| resources/           | 参考资料、书籍、外部链接 |
| assets/              | 教学图片、图示、音视频  |
| labs/                | 学科专属交互式实验    |

其中 `curriculum.yaml` 是课程结构的权威来源，`curriculum.md` 是供学生阅读的版本；同样，结构化状态是学习进度的权威来源，`learning-progress.md` 是由状态生成的报告。

避免让两份文件分别维护同一份数据。

### **课堂记录组织方式**

例如，你正在学习的视觉层级课程：

```
lessons/
└── 01-02/
    ├── 01-02-01-visual-attention.md
    └── 01-02-02-visual-hierarchy.md

assignments/
└── 01-02/
    ├── 02-01.md
    ├── 02-02.md
    ├── 02-02-A.md
    └── 02-02-B.md

submissions/
├── 02-01-submission-001.md
├── 02-02-submission-001.md
└── 02-02-A-submission-001.md

assessments/
├── 02-01-assessment-001.json
├── 02-02-assessment-001.json
└── 02-02-A-assessment-001.json

labs/
├── visual-attention.html
└── visual-hierarchy.html
```

这样可以完整保留每次作业、提交和考核之间的对应关系。

即使补考通过，也不会覆盖第一次考试的成绩。

## **11.9 tools：公共教学工具**

```
tools/
├── visualization/
│   ├── charts/
│   ├── diagrams/
│   └── interactive/
├── calculators/
├── experiments/
└── shared-assets/
```

公共工具与学科专属实验需要分开。

例如，通用的柱状图组件、滑块组件可以放在 `tools/` 中复用；具体的视觉层级教学实验则保存在视觉设计课程的 `labs/` 中。

## **11.10 scripts：系统基础程序**

```
scripts/
├── validate_state.py
├── validate_assessment.py
├── check_advancement.py
├── update_state.py
├── export_progress.py
└── recover_state.py
```

| 脚本                     | 功能             |
| ---------------------- | -------------- |
| validate_state.py      | 检查学习状态是否合法     |
| validate_assessment.py | 检查评分及考核数据      |
| check_advancement.py   | 检查是否允许进入下一节    |
| update_state.py        | 统一状态更新入口       |
| export_progress.py     | 生成可阅读的进度报告     |
| recover_state.py       | 检查及恢复异常中断的状态更新 |

这些程序主要负责确定性逻辑，不负责替代 AI 教师进行专业知识判断。

## **11.11 evaluations 与 tests：质量保障**

```
evaluations/
├── test-cases/
│   ├── teaching/
│   ├── grading/
│   ├── routing/
│   ├── course-resumption/
│   └── cross-model/
├── rubrics/
└── reports/

tests/
├── test_state_validation.py
├── test_assessment.py
├── test_advancement.py
└── test_state_transition.py
```

两者的区别：

- `tests/` 验证程序逻辑是否正确。
- `evaluations/` 验证 AI 教师的教学行为是否符合预期。

例如，计算总分是否正确属于程序测试；老师是否能够识别学生真正的知识薄弱点，属于教学质量评估。

## **11.12 templates 与 prompts：公共模板**

```
templates/
├── curriculum-template.md
├── student-profile-template.md
├── lesson-template.md
├── assignment-template.md
├── assessment-template.md
├── learning-progress-template.md
├── session-template.md
└── teaching-lab-template.html

prompts/
├── initialize-course.md
├── resume-course.md
├── migrate-course.md
└── evaluate-teaching.md
```

模板负责统一输出结构，提示词负责提供常用任务入口。

具体教学规则仍然由协议、Skill 和工作流维护。

## **11.13 adapters：平台适配**

```
adapters/
├── codex/
│   ├── README.md
│   ├── install.py
│   └── capabilities.yaml
├── claude-code/
│   ├── README.md
│   ├── install.py
│   └── capabilities.yaml
├── gemini-cli/
│   ├── README.md
│   ├── install.py
│   └── capabilities.yaml
└── generic/
    └── bootstrap-prompt.md
```

适配器负责解决不同 AI 平台的差异：

| 适配内容      | 说明                |
| --------- | ----------------- |
| 项目指令      | 如何加载公共指令          |
| Skills 发现 | 如何发现及使用共享 Skills  |
| 工具权限      | 文件读写、Shell 执行权限   |
| 教学展示      | 图片、SVG、HTML、音视频支持 |
| 安装配置      | 平台初始化及兼容性检查       |
| 降级策略      | 不支持某项能力时如何替代      |

不允许在三个适配器中分别维护三套教学业务逻辑。

## **11.14 docs：项目工程文档**

```
docs/
├── architecture.md
├── requirements.md
├── data-model.md
├── development-roadmap.md
├── migration-report.md
└── missing-materials.md
```

`docs/` 保存 AI-Academy 系统本身的工程文档，`courses/` 保存学生学习的知识。

两者必须分开，避免系统开发资料干扰正常教学。

# **十二、V2.0 核心文件设计**

V2.0 不是简单地增加更多 Markdown 文件，而是需要明确每个文件在整个教学系统中的职责。

核心文件可以划分为五类。

**入口指令**

AGENTS.md · CLAUDE.md · GEMINI.md

告诉不同 AI 如何进入教学系统

**公共运行规范**

instructions.md · router.md

告诉 AI 如何运行教学系统

**教学业务规范**

teacher-protocol.md · policies/ · workflows/

告诉 AI 如何开展教学

**教学能力定义**

skills/\*/SKILL.md

告诉 AI 如何执行具体教学任务

**数据与状态规范**

schemas/ · state/ · scripts/

管理教学数据及学习状态

## **12.1 平台入口文件**

根据我们后来讨论的多平台兼容方案，三个入口文件应该尽可能简洁。

### **AGENTS.md**

Codex 的项目入口。

```
# AI-Academy · Codex

## 公共指令

读取并遵循 harness/instructions.md。

## 平台适配

- 使用 Codex 文件工具读取及保存教学资料。
- 按需加载 skills/ 中的教学能力。
- 使用 Shell 执行教学状态管理及校验程序。
- 遵循当前工具权限及审批机制。
- 不支持内嵌交互实验时，生成本地 HTML 文件。
```

### **CLAUDE.md**

Claude Code 的项目入口。

```
# AI-Academy · Claude Code

## 公共指令

@./harness/instructions.md

## 平台适配

- 使用 Claude Code 文件工具管理教学资料。
- 按需加载共享教学 Skills。
- 使用 Bash 工具执行教学校验程序。
- 遵循当前工具权限及审批机制。
- 根据平台能力选择教学展示方式。
```

### **GEMINI.md**

Gemini CLI 的项目入口。

```
# AI-Academy · Gemini CLI

## 公共指令

@./harness/instructions.md

## 平台适配

- 使用 Gemini CLI 文件工具管理教学资料。
- 按需加载共享教学 Skills。
- 使用 Shell 工具执行教学校验程序。
- 遵循当前工具权限及审批机制。
- 不支持内嵌交互实验时，生成本地 HTML 文件。
```

这里采用的是我们最新讨论的方案：不再让 Gemini 和 Claude 引用 Codex 的 `AGENTS.md`，而是让三个平台共同引用独立的公共指令。

具体导入语法及 Skills 发现机制需要在实际安装版本中验证。

## **12.2 harness/instructions.md**

这是整个教学系统真正的公共入口规范。

主要包含以下内容：

| 模块        | 职责               |
| --------- | ---------------- |
| 项目定位      | 定义 AI 教师及教学管理者角色 |
| 会话初始化     | 确定学科、加载必要资料      |
| 任务路由      | 根据学生意图选择教学任务     |
| Skills 调用 | 规范教学能力的使用方式      |
| 工作流执行     | 根据教学模式执行流程       |
| 上下文管理     | 控制资料加载范围         |
| 状态管理      | 规范学习状态读写         |
| 教学质量      | 执行教学质量检查         |
| 数据持久化     | 保存课堂、作业及考核记录     |
| 安全边界      | 限制文件操作及数据修改      |
| 开发模式      | 区分正常学习与系统开发      |

之前输出的完整 16 条 `AGENTS.md` 公共指令，可以迁移至该文件，并删除其中与具体平台绑定的内容。

## **12.3 teacher-protocol.md**

通用教师协议是整个 AI-Academy 的教学基础。

它应该保持相对稳定，不应该随着底层 Agent 架构升级而频繁修改。

主要包含：

- 教师角色与教育目标。
- 系统化、循序渐进的教学原则。
- 课程规划与入学摸底规范。
- 正式课堂教学结构。
- 案例、实践与可视化教学规范。
- 作业布置、批改与考核原则。
- 针对性补充教学。
- 知识边界管理。
- 教学表达风格。
- 学习档案管理。

**教师协议定义教学理念，Harness 定义执行机制。**

例如：

| 教师协议        | Harness 执行机制               |
| ----------- | -------------------------- |
| 不允许未掌握知识就晋级 | 状态机及晋级校验脚本                 |
| 根据学生薄弱点补习   | 调用 remedial-teaching Skill |
| 不重复已经掌握的知识  | 加载 mastery.json            |
| 保留历史学习记录    | 追加式记录及数据完整性校验              |
| 根据学科调整教学方式  | 根据课程配置选择 Workflow          |

## **12.4 config/academy.yaml**

系统全局配置示例：

```
academy:
  name: AI-Academy
  version: "2.0"
  language: zh-CN

defaults:
  learning_mode: mastery
  passing_score: 80
  require_core_objectives: true
  auto_advance: false

storage:
  encoding: UTF-8
  document_format: markdown
  state_format: json
  event_format: jsonl
  filename_language: en

context:
  load_all_courses: false
  load_relevant_history_only: true

persistence:
  save_lessons: true
  save_assignments: true
  save_submissions: true
  save_assessments: true
  preserve_history: true

visualization:
  preferred_formats:
    - markdown
    - svg
    - html

security:
  allow_project_read: true
  allow_project_write: true
  allow_external_write: false
  allow_remote_upload: false
  allow_history_deletion: false
```

注意，YAML 中的权限声明属于应用规则，并不等同于操作系统或 Agent 沙箱提供的真实权限控制。

## **12.5 config/learning-modes.yaml**

将教学模式配置化。

```
modes:
  mastery:
    name: 掌握式学习
    workflow: workflows/mastery-learning.md
    assignment_required: true
    assessment_required: true
    grading_enabled: true
    advancement_gate: true
    remedial_enabled: true
    reveal_answer_before_submission: false

  casual:
    name: 兴趣学习
    workflow: workflows/casual-learning.md
    assignment_required: false
    assessment_required: false
    grading_enabled: false
    advancement_gate: false
    remedial_enabled: false
    reveal_answer_before_submission: true

  project_based:
    name: 项目实战学习
    workflow: workflows/project-based-learning.md
    assignment_required: true
    assessment_required: true
    grading_enabled: configurable
    advancement_gate: configurable
    assessment_type: project_outcome
```

不同学科通过自己的 `course.yaml` 选择教学模式。

例如：

```
course:
  id: visual-design
  name: 视觉设计与审美
  learning_mode: mastery

assessment:
  passing_score: 80
  require_core_objectives: true
```

宝可梦课程则使用：

```
course:
  id: pokemon
  name: 宝可梦核心机制与对战策略
  learning_mode: casual

assessment:
  enabled: false
```

这样就不需要在每次进入宝可梦课程时，重新告诉 AI 不要布置作业和考试。

## **12.6 SKILL.md 标准结构**

建议所有教学 Skill 遵循统一的结构规范。

以作业批改 Skill 为例：

---

# 作业批改 Skill

## 1. 触发条件

学生提交作业，或明确要求批改已经提交的作业。

## 2. 前置条件

- 当前课程存在有效学习档案。
- 存在对应的作业及评分标准。
- 学生已经提交答案。
- 当前教学状态允许进行考核。

## 3. 输入

- 当前课程配置。
- 当前学习状态。
- 作业原文。
- 学生原始答案。
- 评分标准。
- 对应学习目标及知识点。

## 4. 执行流程

1. 确认作业编号及学生答案的对应关系。
2. 读取既定评分标准。
3. 检查答案完整性。
4. 逐题分析学生答案。
5. 按评分维度进行评分。
6. 区分知识错误、表达问题、题意误读及未作答。
7. 提供参考答案及必要的补充讲解。
8. 识别已掌握及尚未掌握的知识点。
9. 执行评分数据校验。
10. 判断是否满足晋级条件。
11. 通过统一状态管理入口保存结果。
12. 告知学生下一步学习任务。

## 5. 质量要求

- 不得擅自修改评分标准。
- 不得遗漏学生已经回答的内容。
- 不得将合理的开放性答案判为错误。
- 不得仅凭总分判断核心知识已经掌握。
- 不得提供没有依据的评分。
- 不得覆盖历史考核记录。

## 6. 输出

- 总体评价。
- 逐题批改。
- 各维度得分及总分。
- 参考答案。
- 错误原因分析。
- 知识掌握情况。
- 晋级判断。
- 下一步学习任务。

## 7. 结束条件

考核记录和学习状态保存成功，或者明确报告保存失败。

不得自动开始下一节课程。

Skill 应当具有明确的输入、输出、前置条件和结束条件，而不只是一段描述 AI 应该如何表现的提示词。

## **12.7 核心文件之间的依赖关系**

整个设计的核心是职责单一、公共规则共享、教学能力复用。

# **十三、V2.0 完整运行机制**

这一章主要解决一个问题：当你向 AI 老师发送一条消息时，整个系统内部究竟发生了什么？

## **13.1 整体执行流程**

**User Input**

学生通过自然语言提出学习需求

**Platform Adapter**

Codex / Claude Code / Gemini CLI

**Teaching Router**

识别学科、意图及当前任务

**Context Manager**

按需加载课程资料与学习状态

**Workflow & Preconditions**

检查当前任务是否允许执行

**Skill Execution**

执行授课、答疑、批改等教学任务

**Guardrails & Validation**

检查输出及确定性业务规则

**State Manager**

保存教学记录及必要的状态变更

**Teaching Response**

向学生展示教学结果及下一步任务

对于普通答疑等不涉及状态变化的任务，可以跳过正式状态写入。

## **13.2 教学任务路由**

Router 不仅需要识别学生说了什么，还需要结合学生目前处于什么学习状态。

例如，同样一句「开始下一节」，在不同状态下可能产生不同的结果。

| 学生输入    | 当前状态    | 路由结果                       |
| ------- | ------- | -------------------------- |
| 开始下一节   | 上一节已通过  | teach-lesson               |
| 开始下一节   | 等待作业    | 提示完成作业                     |
| 开始下一节   | 核心知识未通过 | remedial-teaching 或提示待完成补习 |
| 开始下一节   | 兴趣学习模式  | teach-lesson               |
| 这个概念没理解 | 学习中     | answer-question            |
| 这是我的答案  | 等待作业    | grade-assignment           |
| 继续学习    | 存在历史记录  | resume-course              |
| 我想学习摄影  | 学科不存在   | initialize-course          |

路由结果不仅包含 Skill 名称，还可以包含执行任务需要的参数。

```
{
  "intent": "submit_assignment",
  "course_id": "visual-design",
  "section_id": "01-02-02",
  "assignment_id": "02-02-B",
  "selected_skill": "grade-assignment",
  "workflow": "mastery-learning",
  "state_update_required": true
}
```

V2.0 初期可以由 AI 根据 `router.md` 生成这样的逻辑判断，不一定需要独立的意图识别服务。

## **13.3 上下文动态加载**

普通 AI 对话的一个问题是，随着聊天记录越来越长，历史内容不断占用上下文。

V2.0 应该按照任务类型动态加载必要资料。

### **不同任务的上下文加载范围**

正式授课

作业批改

课堂答疑

恢复课程

知识复习

当前任务需要优先加载的资料

通用教师协议

当前课程大纲

学生档案

当前学习状态

知识掌握档案

相关前置知识

不默认加载其他学科资料及全部历史对话；实际加载范围根据任务复杂度调整。

这种方式属于基于任务和文件结构的上下文工程。

现阶段没有必要引入向量数据库或者复杂的 RAG 系统。课程编号、知识点编号、状态文件和明确的文件路径已经可以解决大部分资料定位问题。

## **13.4 掌握式学习工作流**

以视觉设计课程为例：

这个工作流最重要的特点是：**学生的实际掌握情况决定学习进度，而不是对话次数决定学习进度。**

## **13.5 兴趣学习工作流**

宝可梦课程采用另一套工作流。

核心知识讲解

游戏案例与策略分析

直接提供案例答案及解析

自由提问与讨论

学生确认后开始下一节

不安排强制考试、评分、作业及晋级门槛，但保留课程体系和知识深度。

同一个 `teach-lesson` Skill，可以在不同工作流下产生不同的教学行为。

## **13.6 实际运行案例**

以你目前的视觉设计课程为例。

基于已有学习记录的运行示例

## **视觉设计与审美**

**第一阶段 · 第二课 · 第二节**

认识视觉层级

首次考核

# **63**

补充考核

# **72**

晋级标准

# **80**

当前状态

**等待补充作业**

待完成任务

**02-02-B**

下一节

**影响视觉注意力的因素**

假设你现在打开 Codex 或 Gemini CLI，输入不同的教学指令，系统应当产生不同的行为。

### **教学 Router 交互模拟**

学生输入

开始下一节

继续学习

查看当前作业

这是我的作业答案

我没理解信息层级

识别意图

**开始新章节**

执行能力

resume-course / 晋级检查

暂不允许开始新课

当前视觉层级章节尚未通过考核，请先完成02-02-B补充练习。

这是运行逻辑模拟，不会修改实际学习状态。

## **13.7 状态驱动的教学机制**

V2.0 不再依赖 AI 从历史聊天中推测学生学到了哪里，而是读取明确的状态文件。

```
{
  "schema_version": "2.0",
  "course_id": "visual-design",
  "learning_mode": "mastery",
  "current_stage": "01",
  "current_lesson": "01-02",
  "current_section": "01-02-02",
  "status": "awaiting_remedial_submission",
  "assessment": {
    "passing_score": 80,
    "latest_score": 72,
    "core_objectives_met": false,
    "passed": false
  },
  "pending_assignment": "02-02-B",
  "next_section": "01-02-03",
  "next_action": "submit_assignment",
  "advancement_allowed": false
}
```

以上是根据已有设计课程记录拟定的迁移状态，不是已经写入本地的文件。

### **状态机设计**

这是简化的业务状态图，正式状态枚举还需要包含等待补充作业等子状态，并与 JSON Schema 保持一致。

## **13.8 AI 判断与程序判断的边界**

V2.0 不应该让 AI 负责所有事情，也不应该试图使用程序替代教师的专业判断。

| 任务        | AI 负责 | 程序负责 |
| --------- | ----- | ---- |
| 理解学生问题    | ✓     |      |
| 讲解知识原理    | ✓     |      |
| 设计教学案例    | ✓     |      |
| 判断答案是否合理  | ✓     |      |
| 分析知识薄弱点   | ✓     |      |
| 计算评分总和    |       | ✓    |
| 校验数据结构    |       | ✓    |
| 检查晋级条件    |       | ✓    |
| 检查状态转换    |       | ✓    |
| 保存及恢复状态   |       | ✓    |
| 生成结构化考核内容 | ✓     |      |
| 校验考核内容结构  |       | ✓    |

例如，AI 判断学生是否真正理解了信息层级，程序根据 AI 提供的考核结果、核心知识状态及晋级规则判断是否允许更新进度。

下面模拟程序负责的部分。

### **晋级校验器模拟**

考核总分

# **72**

0

80

100

核心知识通过验证

必要考核任务已经完成

总分达到80分

不满足

核心知识掌握

不满足

考核任务完整

满足

## **禁止正常晋级**

必须先完成剩余考核或针对性补习。恢复当前课程示例

这种混合式设计可以减少 AI 忽略教学规则、算错成绩或者错误更新进度的问题。

但需要明确：只有正式状态变更确实经过校验程序时，这些规则才能得到程序级保障。Markdown 指令本身并不能强制 Agent 不绕过脚本。

# **十四、V2.0 与 V1.0 的迁移方案**

由于你已经在 ChatGPT 中积累了多个学科的教学内容，因此 V2.0 不应该从空白课程开始建设。

迁移需要同时解决两个问题：

**历史教学资料迁移，以及教学系统能力升级。**

## **14.1 迁移总体流程**

1. **历史资料收集**

   获取已有教师协议、课程大纲、课堂记录、作业、学生答案及考核记录。
2. **资料完整性检查**

   区分原始内容、历史摘要、重建内容及缺失内容。
3. **课程资料结构化**

   按照学科、阶段、课程、章节及任务编号进行归档。
4. **学习状态重建**

   根据真实学习记录建立结构化状态及知识掌握档案。
5. **教学系统升级**

   将公共教师协议拆分为 Skills、Workflow、Router 和相关规则。
6. **跨平台适配**

   配置 Codex、Claude Code、Gemini CLI 的项目入口。
7. **迁移验证**

   检查历史记录、课程状态、教学模式及课程恢复能力。

## **14.2 V1.0 到 V2.0 文件映射**

| V1.0 文件              | V2.0 对应文件                       | 迁移方式      |
| -------------------- | ------------------------------- | --------- |
| AGENTS.md            | harness/instructions.md         | 提取公共指令    |
| CLAUDE.md            | CLAUDE.md                       | 简化为平台入口   |
| teacher-protocol.md  | teacher-protocol.md             | 保留教学原则    |
| curriculum.md        | curriculum.yaml + curriculum.md | 结构化课程路线   |
| student-profile.md   | student-profile.md              | 保留原始档案    |
| learning-progress.md | state/ + learning-progress.md   | 提取结构化状态   |
| assessments.md       | assessments/                    | 拆分独立考核记录  |
| lessons/             | lessons/                        | 保留完整课堂内容  |
| assignments/         | assignments/ + submissions/     | 分离题目和学生答案 |
| assets/              | assets/                         | 保留教学资源    |
| labs/                | labs/                           | 保留交互实验    |
| prompts/             | prompts/ + skills/              | 提取可复用教学能力 |

迁移时不能直接删除旧版资料。应先建立新结构、完成数据校验，再由用户确认是否归档旧版本。

## **14.3 历史学科迁移范围**

**视觉设计与审美**

掌握式教学

保留正式课程、历次考核、知识薄弱点及待完成作业。

**音乐与声乐**

理论与实践教学

保留学生声乐基础、学习目标、课程路线及实践记录。

**宝可梦**

兴趣学习

保留系统化课程，取消考试、评分和晋级门槛。

**Agent 开发**

待确认教学模式

迁移已有知识模块、Harness 等讨论内容。

**AI 视频制作**

建议采用项目实战

迁移工具、提示词、素材生成及剪辑实践资料。

**AI 自媒体**

待确认教学模式

保留个人探索、需求挖掘、需求机会评分等学习资料。

对于尚未正式建立完整课程的学习方向，只迁移已经存在的资料，不擅自编造完整课程大纲或学习进度。

## **14.4 学习状态迁移**

V1.0 的学习进度主要以自然语言保存。

例如：

V1.0 · 自然语言学习档案

当前学习视觉设计第一阶段第二课第二节。首次作业63分，补充作业72分，尚未通过考核。需要完成02-02-B补充练习。

V2.0 · 结构化学习档案

current_section

01-02-02

status

awaiting_remedial_submission

latest_score

72

passed

false

pending_assignment

02-02-B

advancement_allowed

false

结构化数据可以让不同模型更加准确地恢复学习进度。

## **14.5 知识掌握档案迁移**

不能只迁移章节完成情况，还需要迁移已经掌握和尚未掌握的知识。

以视觉设计课程为例：

### **知识掌握档案示例**

依据已有考核记录进行定性归纳，不虚构掌握百分比。

个人审美偏好与设计质量

已通过验证

设计目的与视觉感受

已通过验证

视觉证据与感受的关系

已通过验证

视觉注意力

已通过验证

视觉焦点

已通过验证

视觉层级识别

基本掌握

信息层级规划

基本掌握

信息层级与视觉层级的关系

需要巩固

根据受众调整信息优先级

需要巩固

影响视觉注意力的因素

尚未正式学习

每个知识点的掌握状态应该关联对应的考核证据。

未来即使你更换 AI 模型，新的老师也可以了解为什么某个知识点被标记为需要巩固，而不是只看到一个没有依据的掌握度数值。

## **14.6 可视化教学资源迁移**

ChatGPT 中的部分交互式教学组件，不能直接原样迁移到本地 Markdown。

需要根据资源类型采用不同策略。

| 原始资源    | 本地保存方式                  |
| ------- | ----------------------- |
| 普通文字课堂  | Markdown                |
| 表格      | Markdown Table          |
| 教学流程图   | Mermaid 或 SVG           |
| 静态教学示意图 | SVG / PNG               |
| AI 生成图片 | 原始图片文件                  |
| 交互式滑块实验 | HTML + CSS + JavaScript |
| 教学计算器   | HTML / Python           |
| 音频教学资源  | 原始音频文件                  |
| 视频教学资源  | 原始视频或有效资源链接             |

如果无法获取原始图片或交互组件，可以根据能够确认的教学内容重新制作，但必须标记为重建资源。

不能把重新生成的图片当作原始课堂图片。

## **14.7 历史资料完整性管理**

建议为迁移资料记录来源状态。

| 来源状态          | 含义         |
| ------------- | ---------- |
| original      | 获取到了完整原始内容 |
| partial       | 仅获取部分原始内容  |
| reconstructed | 根据可靠记录重新整理 |
| summary       | 只有历史摘要     |
| missing       | 无法获取相关资料   |

例如：

```
source:
  platform: chatgpt
  course_id: visual-design
  section_id: "01-02-02"
  content_status: reconstructed
  original_available: false
  verification_required: true
```

所有无法完整迁移的内容统一记录到：

```
docs/missing-materials.md
```

后续获得原始资料时，再进行补充。

## **14.8 迁移验收**

### **迁移验收清单**

0/10

所有可获取的正式课程已经归档

原始课程编号得到保留

历史成绩与原始记录一致

学生原始答案未被覆盖

不同学科的教学模式得到保留

待完成作业能够正确恢复

知识掌握状态具有考核依据

可视化资源的重建情况已标记

缺失资料已经形成清单

三个 AI 平台能够恢复同一份学习状态

&#x20;复制迁移验收清单

# **十五、V2.0 分阶段实施方案**

虽然 V2.0 的完整架构已经比较复杂，但没有必要一次性完成所有功能。

建议将 V2.0 划分为四个迭代版本，逐步建立教学能力。

## **15.1 版本演进路线**

1.

## **V2.1 · 模块化教学 Agent**

Skills + Router + Workflow

解决教学能力模块化、任务路由、不同教学模式及多平台接入问题。

1.

## **V2.2 · 状态驱动教学 Agent**

State + Schema + Guardrails

解决学习进度持久化、知识掌握追踪、晋级控制及数据一致性问题。

1.

## **V2.3 · 可评估教学 Agent**

Context Engineering + Evaluation

解决教学质量评估、上下文优化及跨模型教学一致性问题。

1.

## **V2.4 · 教学工具生态**

Visualization + Tools + Automation

解决可视化教学、交互实验复用、学科工具及学习辅助能力问题。

## **15.2 V2.1：模块化教学 Agent**

**目标：让 AI-Academy 从一套教学提示词升级为可复用的教学能力系统。**

主要实施内容：

| 模块        | 实施内容                    |
| --------- | ----------------------- |
| 历史资料      | 迁移已有课程和学习记录             |
| 公共指令      | harness/instructions.md |
| 教师协议      | 保留并整理原有教学协议             |
| Skills    | 实现核心教学能力                |
| Router    | 自然语言教学任务路由              |
| Workflow  | 掌握式、兴趣学习工作流             |
| Templates | 统一教学文档模板                |
| Adapter   | 三个平台基础入口                |

第一期优先实现八个核心 Skills。

**课程初始化**

initialize-course

**恢复学习**

resume-course

**正式授课**

teach-lesson

**课堂答疑**

answer-question

**作业批改**

grade-assignment

**补充教学**

remedial-teaching

**知识复习**

review-course

**进度更新**

update-progress

阶段完成标准：学生能够通过自然语言进行完整教学流程，AI 能够根据不同课程选择正确的教学模式。

## **15.3 V2.2：状态驱动教学 Agent**

**目标：让教学流程具备可靠的状态管理和确定性规则校验。**

| 模块            | 实施内容     |
| ------------- | -------- |
| Course State  | 当前学习状态   |
| Mastery       | 知识掌握档案   |
| Pending Tasks | 待完成教学任务  |
| State Machine | 教学状态转换   |
| JSON Schema   | 数据结构校验   |
| State Manager | 统一状态更新入口 |
| Guardrails    | 评分及晋级校验  |
| Events        | 教学事件日志   |
| Recovery      | 状态异常恢复   |

V2.2 完成之后，AI 教师不应该再依赖历史对话记忆来恢复课程。

即使创建一个全新的会话，也应该能够根据本地状态恢复学习。

### **核心测试场景**

| 场景            | 预期结果       |
| ------------- | ---------- |
| 考核72分         | 禁止晋级       |
| 考核90分但核心知识未掌握 | 禁止晋级       |
| 考核85分且核心知识通过  | 允许晋级       |
| 存在未完成的必要作业    | 不允许直接跳过    |
| 兴趣学习课程没有考试成绩  | 可以正常继续学习   |
| 评分总和与总分不一致    | 拒绝保存错误考核结果 |
| 状态文件损坏        | 报告异常并尝试恢复  |
| 重复提交同一次状态更新   | 不产生重复考核记录  |

## **15.4 V2.3：可评估教学 Agent**

**目标：让教学质量能够被持续检查和改进。**

主要包括上下文工程、教学行为评估和跨模型测试。

建议建立以下教学质量评价维度：

### **教学质量评价模型**

建议初始权重，后续需要通过实际教学测试进行调整。

知识准确性

25%

原理讲解深度

20%

教学流程规范

15%

考核与反馈质量

15%

案例与实践质量

10%

个性化教学

10%

表达与呈现

5%

跨模型测试则使用相同的课程资料、学生答案、评分标准及学习状态，分别交给 Codex、Claude Code 和 Gemini CLI 执行。

比较三个模型是否能够：

- 正确恢复相同的课程进度。
- 遵循相同的教学模式。
- 识别相同的核心知识错误。
- 按照既定标准进行评分。
- 遵守相同的晋级约束。
- 正确保存学习记录。

不要求不同模型的教学表达和评分完全一致，但关键教学规则及状态转换必须一致。

## **15.5 V2.4：教学工具生态**

**目标：提升实际学习体验，而不仅仅是提高系统运行可靠性。**

**视觉设计实验室**

色彩、构图、视觉注意力、视觉层级

**音乐实验室**

虚拟钢琴、节拍器、音程及节奏练习

**宝可梦工具库**

属性克制表、能力值及对战计算器

**AI 自媒体工具库**

需求机会评分、数据分析、商业模式验证

除此之外，还可以增加 Agent 架构模拟器、AI 视频制作流程工具、知识复习计划和学习报告生成工具。

这些功能按照实际课程需要逐步建设，不应该为了完善工具库而提前开发大量用不到的功能。

## **15.6 模块开发依赖关系**

不建议先开发独立界面、向量数据库或复杂的 Agent 框架，再回头建设教学业务。

应该优先保证教学系统本身能够正常运行。

## **15.7 第一期实施范围与优先级**

考虑到你当前的主要需求是将已有课程迁移到本地，并能够继续正常学习，我建议第一次建设时直接实现 **V2.1 + V2.2 的核心能力**，同时预留 V2.3 和 V2.4 的扩展结构。

| 功能               | 优先级 | 第一期     |
| ---------------- | --- | ------- |
| 历史课程资料迁移         | P0  | 实现      |
| 通用教师协议           | P0  | 实现      |
| 公共运行指令           | P0  | 实现      |
| 八个核心 Skills      | P0  | 实现      |
| 教学 Router        | P0  | 实现      |
| 掌握式工作流           | P0  | 实现      |
| 兴趣学习工作流          | P0  | 实现      |
| 结构化学习状态          | P0  | 实现      |
| 知识掌握档案           | P0  | 实现      |
| 统一状态更新入口         | P0  | 实现      |
| 评分及晋级校验          | P0  | 实现      |
| 基础事件日志           | P0  | 实现      |
| Codex 适配         | P0  | 实现      |
| Claude Code 适配   | P0  | 实现      |
| Gemini CLI 适配    | P0  | 实现      |
| 基础自动化测试          | P0  | 实现      |
| 基础教学行为测试集        | P0  | 实现      |
| 项目实战工作流          | P1  | 按需实现    |
| 平台自动安装脚本         | P1  | 后续完善    |
| 高级上下文优化          | P1  | 后续完善    |
| 自动化教学质量评估        | P1  | 后续完善    |
| 完整跨模型评估体系        | P1  | 后续完善    |
| 公共可视化组件库         | P1  | 按需建设    |
| 向量数据库与 RAG       | P2  | 暂不引入    |
| 独立教学应用           | P2  | V3.0 考虑 |
| 自研 Agent Runtime | P2  | V3.0 考虑 |

## **15.8 第一期项目完成标准**

第一期完成后，你应该能够进行以下完整的学习操作。

1. 打开本地 `~/project/AI-Academy` 项目。
2. 使用 Codex、Claude Code 或 Gemini CLI 进入视觉设计课程。
3. 自动恢复到当前视觉层级章节及待完成作业。
4. 正常提交作业、接受批改及针对性补习。
5. 通过程序校验后进入下一节。
6. 自动保存课堂资料、考核记录及学习状态。
7. 关闭当前会话，更换 AI 模型后继续学习。
8. 切换到宝可梦课程，自动采用无考核的兴趣学习模式。
9. 创建新的学科，复用整个教学系统。

只有这些实际教学场景都经过验证，才能认为第一期建设完成，而不是仅仅创建了完整的目录和文件。

# **第十一至十五章总结**

| 章节         | 解决的核心问题         |
| ---------- | --------------- |
| 十一、完整目录结构  | 系统由哪些模块、目录和文件组成 |
| 十二、核心文件设计  | 每个核心文件承担什么职责    |
| 十三、完整运行机制  | 学生输入如何转化为教学任务   |
| 十四、迁移方案    | 如何保留已有教学资料和学习进度 |
| 十五、分阶段实施方案 | 如何逐步建设并验证整个系统   |

至此，V2.0 的设计已经形成了一个比较完整的闭环。

持续教学、持续验证、持续积累、持续个性化

后面的第十六至二十八章，则进一步展开分层架构、领域模型、知识依赖、事件记录、统一状态写入、跨模型适配、系统测试和技术栈等工程实现细节。

**最终建议：直接按照 V2.0 架构建设本地 AI-Academy，但第一期只实现 V2.1 和 V2.2 的核心功能。**

这样既能满足你当前继续学习的需求，又能将 AI-Academy 作为未来学习 Agent 开发、Skills、Context Engineering 和 Agent Harness 的长期实践项目。

本次补写属于更新后的技术设计稿。目录、配置、状态模型及平台适配均尚未实际部署和测试；其中新增的文件命名、数据结构和实施优先级属于建议设计，正式开发时需要统一确认。
