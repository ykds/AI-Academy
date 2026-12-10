# 第 5 章实验源码快照

2026-12-09 自 Mac 的个人 Agent 学习项目复制，保留章节相对路径。脚本、依赖清单和三份虚构制度保留原字节。实验设计、步骤和历史输出见 [第 5 章原说明](../../lessons/chapter-05-lab-source.md)。

从本目录运行两个实验。余弦排序只用 Python 标准库。离线测试还需依赖清单中的 Python 包。

```bash
PYTHONDONTWRITEBYTECODE=1 python3 L2_core_capabilities/ch05_agentic_rag/demo_vector_search.py
PYTHONDONTWRITEBYTECODE=1 uv run --locked python -m unittest discover -s L2_core_capabilities/ch05_agentic_rag -p 'test_*.py' -v
```

此处为归档快照。原项目继续保留在 `~/project/agent`。已保存的课程原文中出现的同步命令属于原项目记录。AI-Academy 的续课与维护使用本地文件。
