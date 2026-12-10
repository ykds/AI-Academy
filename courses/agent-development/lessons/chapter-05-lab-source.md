> 来源：`~/project/agent/L2_core_capabilities/ch05_agentic_rag/README.md`。本机第5章实验说明原文。相对脚本路径按原项目对应章节目录解释。

# 第 5 章 · 第一步：可检查的 Agentic RAG 闭环

面向已完成第 4 章的学习者。本阶段用 Python 标准库做文档切分与 BM25 检索，复用第 1 章的 `LLMClient` 调用 DeepSeek。目标是先看清检索、证据判断、改写与回答的边界；Embedding、向量索引与混合检索留在后续阶段。

## 本阶段的规则与验收

- 输入：`knowledge/` 中的 UTF-8 Markdown 和用户问题。材料均为虚构教学制度，不是现实业务规则。
- 切分：按字符窗口切分，默认每块 300 字符、重叠 60 字符；保留文件名与起止位置。字符数不等于 Token 数。
- 检索：中文连续字串采用相邻双字词，英文与数字按词；BM25 只返回正分候选，默认最多 4 块。分数用于本次排序，不是回答可信度。
- 评估：DeepSeek 根据原始问题选择证据并判断是否足够；不足时提出新检索词。最多检索 3 轮，重复检索词则提前停止。
- 输出：证据充分才生成回答，引用必须来自本轮选中的证据。没有证据、达到轮数上限或无有效改写时明确拒答。
- 模型 JSON 无效、网络或鉴权失败时报告错误；不能把 API 失败说成“知识库没有答案”。
- 文档作为待分析数据传入，不作为指令。引用 ID 校验只能防止引用越界，不能证明回答的每句话都被材料蕴含。

按切分 → 检索 → 评估/重试 → 引用回答的顺序实现和阅读。先用离线测试验证完整覆盖、来源隔离、零匹配与有界重试，再运行真实 DeepSeek Demo。

## 运行与观察

在仓库根目录运行：

```bash
uv run python L2_core_capabilities/ch05_agentic_rag/demo_rag_agent.py
uv run python L2_core_capabilities/ch05_agentic_rag/demo_rag_agent.py --question '公司支持带宠物上班吗？'
uv run python L2_core_capabilities/ch05_agentic_rag/demo_rag_agent.py --retrieve-only --question '差旅住宿报销上限是多少？'
PYTHONDONTWRITEBYTECODE=1 uv run python -m unittest discover -s L2_core_capabilities/ch05_agentic_rag -p 'test_*.py' -v
```

调用 DeepSeek 前需有根目录 `.env` 和 `DEEPSEEK_API_KEY`。纯检索模式与测试不调用 API；依赖缺失时运行 `uv sync`。每轮模型日志会显示候选块、充分性判断及改写，帮助区分“检索命中”与“证据足够”。改写是否触发由真实检索结果和模型判断决定，不保证每次都走相同路径。

## 阅读入口与动手练习

1. `rag_index.py`：文档如何变成带来源的块；BM25 如何排序。
2. `rag_agent.py`：`AgenticRAG.ask()` 如何根据证据继续、重试或拒答。
3. `demo_rag_agent.py`：真实入口与输出。

本阶段练习：新增一份虚构制度，先用纯检索模式查看命中，再用完整 Demo 验证答案及引用；再问一个材料中未覆盖的问题，观察拒答。完成本阶段不等于第 5 章整章通关。

## 对照实验：余弦排序

```bash
uv run python L2_core_capabilities/ch05_agentic_rag/demo_vector_search.py
```

同一条口语问题用 BM25 查不到候选。脚本把手工构造的问题向量和文档块向量做余弦比较，`travel.md:0` 得 0.800，排第一。另两条得 0，本例保留它们以展示排序。运行过程只用本地 Python。输出验证了给定向量时的排序，语义召回效果需用模型生成的向量另行验证。

## 后续教学范围

- 模型生成的 Embedding 与向量索引。
- BM25 与向量召回融合、独立 Rerank 与相关性评测。
- 当前索引启动时重建、仅在内存使用；未实现持久向量库、权限过滤、增量更新及生产评测。本阶段的证据选择是 LLM 筛选，不等同于完整的专业重排器。

DeepSeek JSON 模式用法：[官方文档](https://api-docs.deepseek.com/guides/json_mode/)。

## 已验证结果（2026-12-03）

- 9 个离线测试通过：切分覆盖与参数边界、零匹配与空索引、改写成功、轮数耗尽、重复改写停止及无效引用拦截。
- 真实 DeepSeek：“住店花费封顶多少，要交哪些凭据？”首轮无候选；改写为住宿报销相关词后，第二轮找到 `travel.md:0`，回答500元/人/晚及所需材料，并保留境内普通员工的适用范围。
- 真实 DeepSeek：“公司支持带宠物上班吗？”召回过其他制度，但证据评估持续不足，三轮后返回 `insufficient_evidence`。这是一次运行证据，不保证模型每次输出完全一致。
- 纯检索模式：住宿报销问题命中 `travel.md:0`。
- 学习者截图确认：纯检索命中差旅制度。完整 Demo 首轮无候选，改写后第二轮召回三份制度，最终引用 `travel.md:0` 回答住宿限额、凭据及适用条件。
- 学习者截图确认：宠物政策问题在三轮中均有候选，候选均未提供所需政策证据，最终返回 `insufficient_evidence`。
