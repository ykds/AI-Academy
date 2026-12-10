"""第 5 章第一步：先观察检索，再观察证据评估与回答。"""
import argparse
from pathlib import Path

from openai import APIError

from rag_agent import AgenticRAG, LLMClient
from rag_index import BM25Index


def main() -> None:
    parser = argparse.ArgumentParser(description='虚构企业制度问答演示')
    parser.add_argument('--question', default='出差住酒店一晚上最多能报多少钱，需要交什么材料？')
    parser.add_argument('--retrieve-only', action='store_true', help='只检索，不调用 DeepSeek')
    args = parser.parse_args()
    index = BM25Index.from_directory(Path(__file__).resolve().parent / 'knowledge')
    print(f'[知识库] {len(index.chunks)} 个文档块；全部为虚构教学制度')
    print(f'[问题] {args.question}')
    if args.retrieve_only:
        hits = index.search(args.question)
        for hit in hits:
            print(f'\n[{hit.chunk.id}] BM25={hit.score:.3f}\n{hit.chunk.text}')
        if not hits:
            print('没有词面匹配；这还不能证明文档中不存在语义相关的内容。')
        return

    client = LLMClient()
    client.client = client.client.with_options(timeout=45.0, max_retries=0)
    result = AgenticRAG(index, client).ask(args.question)
    for number, step in enumerate(result.trace, 1):
        print(f'\n[第 {number} 轮] 检索词：{step.query}')
        print(f'候选：{step.candidate_ids}')
        print(f'证据充分：{step.decision.sufficient}；{step.decision.reason}')
        if not step.decision.sufficient:
            print(f'建议改写：{step.decision.rewritten_query or "(无)"}')
    print(f'\n[结果] {result.status}\n{result.answer}')
    for chunk in result.sources:
        print(f'[引用 {chunk.id}] {chunk.source} 字符区间 [{chunk.start}, {chunk.end})')
        print(f'原文：{chunk.text}')


if __name__ == '__main__':
    try:
        main()
    except (APIError, ValueError, RuntimeError) as exc:
        # 不打印 SDK 请求详情，避免日志中意外带出敏感输入。
        raise SystemExit(f'执行失败（{type(exc).__name__}）：请检查网络、配置或模型输出；'
                         '这不代表知识库没有答案。') from None
