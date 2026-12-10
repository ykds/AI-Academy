# AI Academy V2.0｜个人 AI 教学知识库

在本项目中告诉 AI「继续学习视觉设计」或指定其他课程。AI 先读 [通用教师协议](teacher-protocol.md)，再按 [V2.0 教学调度](workflows/README.md) 从该课已有断点接续。[Codex 入口](AGENTS.md) · [Claude Code 入口](CLAUDE.md) · [Gemini CLI 入口](GEMINI.md)

| 课程 | 大纲 | 进度 | 当前状态 |
| --- | --- | --- | --- |
| 视觉设计与审美 | [大纲](courses/visual-design/curriculum.md) | [学习进度](courses/visual-design/learning-progress.md) | [续课断点](courses/visual-design/learning-state.md) |
| 音乐与流行声乐 | [大纲](courses/music-vocals/curriculum.md) | [学习进度](courses/music-vocals/learning-progress.md) | [续课断点](courses/music-vocals/learning-state.md) |
| 宝可梦 | [大纲](courses/pokemon/curriculum.md) | [学习进度](courses/pokemon/learning-progress.md) | [续课断点](courses/pokemon/learning-state.md) |
| Agent 开发 | [大纲](courses/agent-development/curriculum.md) | [学习进度](courses/agent-development/learning-progress.md) | [续课断点](courses/agent-development/learning-state.md) |
| AI 视频制作 | [大纲](courses/ai-video-production/curriculum.md) | [学习进度](courses/ai-video-production/learning-progress.md) | [续课断点](courses/ai-video-production/learning-state.md) |
| AI 自媒体 | [大纲](courses/ai-content-creation/curriculum.md) | [学习进度](courses/ai-content-creation/learning-progress.md) | [续课断点](courses/ai-content-creation/learning-state.md) |

[迁移报告](migration-report.md) · [待补充清单](missing-materials.md) · [来源索引](source-index.md)

## 日常维护

- 课程当前断点以 `state/course-state.json` 为准，`learning-state.md` 为可读视图。历史记录继续保存在 `learning-progress.md`。教学变化经[统一入口](docs/data-model.md)写入。
- 进入 [调度器](harness/router.md) 或查看[第一期 Skills](skills/README.md)。正式考核和兴趣学习各有独立工作流。实现范围见[产品需求](docs/prd.md)及[实施计划](docs/implementation-plan.md)。
- 教学工作流按任务读取。重要任务结束后执行[质量校验](workflows/quality-check.md)。
- 在项目根目录运行 `python3 scripts/check_learning_state.py`，可检查课程状态文件的字段、状态值和本地证据链接。

- 新课按原编号保存到 `lessons/`。补考、答案与批改保留历次记录，使用独立文件或注明日期。
- 每次实际授课、提交或批改后更新 `learning-progress.md` 的断点和证据。评分模式再更新 `assessments.md`。
- 新课程使用 [课程模板](templates/course.md)、[课堂模板](templates/lesson.md)、[作业模板](templates/assignment.md)、[考核模板](templates/assessment.md)、[学习档案模板](templates/student-profile.md) 和 [进度模板](templates/learning-progress.md)。
- 跨 AI 时传入通用协议、目标课程的学生档案、大纲、进度、结构化状态及断点涉及的原文，再选用 [初始化课程](prompts/initialize-course.md)、[恢复课程](prompts/resume-course.md)、[更新进度](prompts/update-progress.md) 或 [跨 AI 迁移](prompts/migrate-between-ais.md)。
- Obsidian 可将本目录打开为库，VS Code 可打开整个文件夹。文档和本地插图采用相对路径。Git 可在本地记录版本。

## 资料标记

「原文」指可直接核对的用户原话、历史检索返回的逐字片段或本机原文快照。「历史检索摘记」保留可核对的课号、成绩及要点。「本次静态重制」指随档案保存的离线替代。Agent 原项目快照中提及的同步命令保留作历史记录，维护此知识库时直接更新本地文件。

[第十一至第十五章技术设计补稿](docs/v2-design-chapters-11-15.md) · [变更记录](CHANGELOG.md)

2026-12-10 从 ChatGPT 历史导出补回原始课堂、作业、图示及教师协议。按学科打开[历史补录报告与课程原文](docs/history-export-supplement.md)。
