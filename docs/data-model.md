# 数据模型

课程由阶段、课、节和目标组成。知识点可有前置知识点，掌握证据来自课堂实践、学生答卷或考核。节课完成状态与知识点掌握状态分别维护。课程大纲现有 Markdown 是已确认路线；等确认逐节关系后再增补机器可读的完整知识图。

| 文件 | 权威范围 |
| --- | --- |
| `state/course-state.json` | 当前模式、断点、下一动作、当前考核 |
| `state/mastery.json` | 知识点档案及验证证据 |
| `state/pending-tasks.json` | 作业和前置任务的待办状态 |
| `events/learning-events.jsonl` | 有证据的学习事件，逐行保存 |
| `sessions/<id>.json` | 下一次实际结束学习时生成的会话记录 |
| `learning-state.md` | 状态管理器生成的可读视图 |
| `learning-progress.md` | 已有学习日志和历史断点 |

已知但未核实的字段以 `null`、`awaiting_confirmation` 或知识点的 `to_verify` 表达。事件包含稳定 ID、类型、时间及证据。考核包含题目得分、满分、是否作答、总分和教师对核心目标的判断。初始化事件是迁移记录，不能视作一次新的授课或考核。

## 写入方式

`python3 scripts/state_manager.py show visual-design` 读取当前快照。申请晋级可以先执行 `python3 scripts/state_manager.py check visual-design next --confirmed`。拒绝时返回状态码 2 及缺项。

`python3 scripts/state_manager.py apply visual-design /项目内/本次事件.json` 写入一次实际教学事件。待写 JSON 必填 `id`、`type`、`date`、`expected_revision`、`evidence`。其中 `evidence` 是课程内已存在的相对文件路径数组。除单个知识点验证外，还需 `next_action`。重复请求用同一个事件 ID 和原参数。

| 事件 | 其他输入 |
| --- | --- |
| ASSIGNMENT_CREATED | task_id、可选 required_items |
| ASSIGNMENT_SUBMITTED | task_id |
| ASSESSMENT_COMPLETED | task_id、score。迁移题目尚无确知的必答编号时补 confirmed_required_items |
| TASK_COMPLETED | task_id |
| SECTION_STARTED | section_id、lesson_id、lesson_title、student_confirmed。可带 stage_id 与已在大纲确认的 following_section |
| SECTION_TAUGHT、SECTION_COMPLETED | 共用字段 |
| KNOWLEDGE_VERIFIED | point_id、level |
| SESSION_ENDED | 可附 activities、unresolved_questions 两个数组 |

`score` 包含 `total`、`max_total`、`core_objectives_met` 及 `items`。其中每题含 `id`、`points`、`max_points`、`answered`。新评分分项累计满分为 100。学生答卷或考核证据先按课程惯例独立保存，再提交状态事件。

对外数据结构见 [JSON Schema](../schemas/README.md)。Python 从 [状态机](../harness/state-machine.yaml) 读取教学状态枚举及课节转换的来源约束。课程阶段编号、已确认路线和跨文件约束继续由当前课程档案与状态管理器维护。
