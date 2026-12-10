"""用手工构造的向量对比 BM25 与余弦排序。"""

from math import hypot
from pathlib import Path
from typing import Sequence

from rag_index import BM25Index, Chunk, SearchHit


def cosine_similarity(left: Sequence[float], right: Sequence[float]) -> float:
    if not left or len(left) != len(right):
        raise ValueError('向量必须同维且非空')
    left_norm, right_norm = hypot(*left), hypot(*right)
    if not left_norm or not right_norm:
        raise ValueError('零向量的余弦相似度未定义')
    return sum((a / left_norm) * (b / right_norm) for a, b in zip(left, right))


def vector_search(query_vector: Sequence[float],
                  index: Sequence[tuple[Chunk, Sequence[float]]],
                  limit: int = 3) -> list[SearchHit]:
    if limit <= 0:
        return []
    hits = [SearchHit(chunk, cosine_similarity(query_vector, vector))
            for chunk, vector in index]
    return sorted(hits, key=lambda hit: (-hit.score, hit.chunk.id))[:limit]


def main() -> None:
    question = '住店花费封顶多少，要交哪些凭据？'
    bm25 = BM25Index.from_directory(Path(__file__).resolve().parent / 'knowledge')
    print(f'问题：{question}')
    print('BM25 候选：', [hit.chunk.id for hit in bm25.search(question)])

    # 固定教学输入。每个向量对应一个块，数值由人工设定。
    example_vectors = {
        'travel.md:0': (0.8, 0.6, 0.0),
        'leave.md:0': (0.0, 1.0, 0.0),
        'access.md:0': (0.0, 0.0, 1.0),
    }
    index = [(chunk, example_vectors[chunk.id]) for chunk in bm25.chunks
             if chunk.id in example_vectors]
    print('教学向量的余弦排序：')
    for hit in vector_search((1.0, 0.0, 0.0), index):
        print(f'  {hit.chunk.id}  cosine={hit.score:.3f}')


if __name__ == '__main__':
    main()
