# 教学调度器

教学命令也可作为普通聊天文字提交。课程别名 `vocal-music` 对应仓库中的 `music-vocals`。

| 输入 | 路由 |
| --- | --- |
| `/learn <course>`、`/resume` | 恢复课程 |
| `/new-course` | 初始化课程 |
| `/next` | 先执行状态校验，再决定授课或补练 |
| `/review` | 复习 |
| `/assignment` | 读取当前作业与要求 |
| `/submit` | 归档已提交答案，适用时进入批改 |
| `/exam` | 核对课程模式、考核入口及前置材料 |
| `/progress`、`/mastery` | 读取当前 JSON 状态或掌握记录 |
| `/curriculum` | 阅读当前大纲 |
| `/end` | 保存本次有证据的学习事件和会话报告 |
| `/export` | 导出目标课程 |
| 概念问题或理解困难 | 课堂答疑或针对性补习 |

自然语言与命令使用同一套规则。正式课程的下一节先运行 `state_manager.py check COURSE next --confirmed`。参数只在学生明确同意进入下一节时传入。具体入口见[工作流索引](../workflows/README.md)和[上下文策略](context-policy.md)。

## 加载执行能力

按[共享 Skills 索引](../skills/README.md)加载对应的 `SKILL.md`。第一期的八个核心 Skills 均有独立入口。尚无独立 Skill 的阶段考核、考核批改、教学实验和导出使用[同名工作流](../workflows/README.md)。正式写入前按[约束与异常处理](guardrails.md)核对，普通答疑没有进度变化时可直接回答。

课程名 `ai-video` 和 `ai-self-media` 分别兼容现有目录 `ai-video-production` 和 `ai-content-creation`。既有状态记录及资源链接继续使用本地目录名称。
