# AI-Academy V2.0 技术设计

| 层 | 项目中的实现 |
| --- | --- |
| 交互 | [Codex](../AGENTS.md)、[Claude Code](../CLAUDE.md)、[通用入口](../adapters/generic/bootstrap-prompt.md) |
| 编排 | [任务调度](../harness/router.md)、[上下文策略](../harness/context-policy.md)、[工作流](../workflows/README.md) |
| 教学能力 | [Skills 索引](../skills/README.md)，按任务读取单一入口 |
| 基础设施 | [状态入口](../scripts/state_manager.py)、[教学质量评估](../evaluations/README.md) |
| 持久化 | 课程 Markdown、状态 JSON、原始附件、事件 JSONL |

状态写入先在课程锁中校验，再保存事务描述，逐个原子替换文件，最后清除事务描述。读取也通过同一入口先恢复未完成事务。相同事件 ID 重试可识别已提交操作。教学代理走统一入口，用户手工编辑文件和普通编辑器仍能绕过本地应用约束。

正式成绩与学生原答继续保存在课程档案中。新考核、提交与事件需要关联原始证据。当前状态不会替代原始历史，也不为未取回的历史创建考核、答卷或日期。
