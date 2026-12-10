---
name: teach-lesson
description: 用于确认开课或进入下一节后的系统讲解。
---

# 正式授课

依据 [任务步骤](../../workflows/teach-lesson.md) 执行。按 [教学调度](../../harness/router.md) 及 [上下文策略](../../harness/context-policy.md) 读取当前任务资料。需要改变断点时，经 [统一状态入口](../../docs/data-model.md) 写入并关联课程证据。

## 前置条件与输入

当前学科、课号、学习目标和学生起点明确。按该课状态核对先修、旧考核、掌握证据与薄弱点。推进下一节前，先按[考核与晋级规则](../../policies/assessment-policy.md)核对状态。

## 执行与结束

确定本节目标和边界，简短复习必要前置知识。用具体案例或现象引入，解释原理，配正反例或可观察的实践。指出常见误区。收束时按学科模式提供作业及评分标准，或直接案例解析，并以[课堂模板](../../templates/lesson.md)保存教学证据。涉及新作业时用[作业模板](../../templates/assignment.md)。更新当前状态后等待学生反馈。
