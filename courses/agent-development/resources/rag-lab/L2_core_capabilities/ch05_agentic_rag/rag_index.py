"""文档切分 + BM25 词面检索。仅依赖标准库，先观察召回再学习向量检索。"""
from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
import math
from pathlib import Path
import re


@dataclass(frozen=True)
class Chunk:
    id: str
    source: str
    start: int
    end: int
    text: str


@dataclass(frozen=True)
class SearchHit:
    chunk: Chunk
    score: float


def split_document(source: str, text: str, chunk_size: int = 300,
                   overlap: int = 60) -> list[Chunk]:
    """字符窗口演示：保留重叠内容，起止位置采用 Python 的左闭右开区间。"""
    if chunk_size <= 0 or not 0 <= overlap < chunk_size:
        raise ValueError('必须满足 chunk_size > 0 且 0 <= overlap < chunk_size')
    chunks = []
    for start in range(0, len(text), chunk_size - overlap):
        end = min(start + chunk_size, len(text))
        content = text[start:end]
        if content.strip():
            chunks.append(Chunk(f'{source}:{start}', source, start, end, content))
        if end == len(text):
            break
    return chunks


def tokenize(text: str) -> list[str]:
    """英文/数字按词，中文连续字串按相邻双字切分；不是语义 Embedding。"""
    terms = []
    for word in re.findall(r'[a-z0-9_]+|[\u4e00-\u9fff]+', text.lower()):
        if '\u4e00' <= word[0] <= '\u9fff' and len(word) > 1:
            terms.extend(word[i:i + 2] for i in range(len(word) - 1))
        else:
            terms.append(word)
    return terms


class BM25Index:
    def __init__(self, chunks: list[Chunk]) -> None:
        self.chunks = list(chunks)
        if len({chunk.id for chunk in self.chunks}) != len(self.chunks):
            raise ValueError('文档块 ID 必须唯一')
        self.frequencies = [Counter(tokenize(chunk.text)) for chunk in self.chunks]
        self.lengths = [sum(freq.values()) for freq in self.frequencies]
        self.average_length = sum(self.lengths) / len(chunks) if chunks else 0
        self.document_frequency = Counter(
            term for freq in self.frequencies for term in freq
        )

    @classmethod
    def from_directory(cls, directory: Path) -> BM25Index:
        paths = sorted(directory.rglob('*.md'))
        if not paths:
            raise ValueError(f'未找到 Markdown 文档：{directory}')
        chunks = []
        for path in paths:
            chunks.extend(split_document(
                path.relative_to(directory).as_posix(), path.read_text(encoding='utf-8')
            ))
        if not chunks:
            raise ValueError('知识库文档均为空')
        return cls(chunks)

    def search(self, query: str, limit: int = 4) -> list[SearchHit]:
        if limit <= 0 or not self.average_length:
            return []
        query_terms = set(tokenize(query))
        hits = []
        k1, b = 1.5, 0.75
        count = len(self.chunks)
        for chunk, freq, length in zip(self.chunks, self.frequencies, self.lengths):
            score = 0.0
            for term in query_terms:
                tf = freq[term]
                if not tf:
                    continue
                df = self.document_frequency[term]
                idf = math.log(1 + (count - df + 0.5) / (df + 0.5))
                score += idf * tf * (k1 + 1) / (
                    tf + k1 * (1 - b + b * length / self.average_length)
                )
            if score > 0:
                hits.append(SearchHit(chunk, score))
        return sorted(hits, key=lambda hit: (-hit.score, hit.chunk.id))[:limit]
