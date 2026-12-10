"""保留的离线回归测试：只在 LLM 出站边界使用替身。"""
from collections import deque
import unittest

from rag_index import BM25Index, Chunk, split_document
from rag_agent import AgenticRAG
from llm_client import LLMClient, ChatResult


class ScriptedLLM(LLMClient):
    def __init__(self, outputs):
        self.outputs = deque(outputs)

    def chat_structured(self, messages, response_model, **kwargs):
        return response_model.model_validate(self.outputs.popleft()), ChatResult('', 0, 0, 0)


def judgment(sufficient=False, evidence_ids=None, rewritten_query=''):
    return dict(sufficient=sufficient, evidence_ids=evidence_ids or [],
                reason='测试证据判断', rewritten_query=rewritten_query)


class RetrievalTests(unittest.TestCase):
    def test_windows_cover_tail_and_preserve_exact_source_offsets(self):
        text = '差旅报销制度。' * 35 + '尾部规定'
        chunks = split_document('travel.md', text, chunk_size=50, overlap=10)
        covered = set()
        for chunk in chunks:
            self.assertEqual(chunk.text, text[chunk.start:chunk.end])
            self.assertLessEqual(len(chunk.text), 50)
            covered.update(range(chunk.start, chunk.end))
        self.assertEqual(covered, set(range(len(text))))
        self.assertTrue(chunks[-1].text.endswith('尾部规定'))
        self.assertEqual(len({c.id for c in chunks}), len(chunks))

    def test_invalid_window_cannot_loop_forever(self):
        for size, overlap in [(0, 0), (5, 5), (5, -1)]:
            with self.subTest(size=size, overlap=overlap), self.assertRaises(ValueError):
                split_document('a.md', '正文', size, overlap)

    def test_search_ranks_relevant_source_and_filters_zero_match(self):
        index = BM25Index([
            Chunk('travel:0', 'travel.md', 0, 8, '差旅住宿报销上限'),
            Chunk('access:0', 'access.md', 0, 8, '账号密码安全管理'),
        ])
        hits = index.search('住宿报销')
        self.assertEqual(hits[0].chunk.source, 'travel.md')
        self.assertEqual(index.search('unicornxyz'), [])
        self.assertEqual(index.search(''), [])
        self.assertEqual(index.search('住宿', limit=0), [])

    def test_empty_index_has_no_candidates(self):
        self.assertEqual(BM25Index([]).search('报销'), [])


class AgentTests(unittest.TestCase):
    def setUp(self):
        self.chunk = Chunk('travel:0', 'travel.md', 0, 12, '住宿报销上限为每晚500元。')
        self.index = BM25Index([self.chunk])

    def test_rewrite_finds_evidence_and_answer_keeps_valid_citation(self):
        llm = ScriptedLLM([
            judgment(rewritten_query='住宿报销'),
            judgment(True, ['travel:0']),
            dict(answer='每晚500元。', citations=['travel:0']),
        ])
        result = AgenticRAG(self.index, llm).ask('住店花费封顶多少？')
        self.assertEqual(result.status, 'answered')
        self.assertEqual(result.answer, '每晚500元。')
        self.assertEqual(result.sources[0].source, 'travel.md')
        self.assertEqual(len(result.trace), 2)

    def test_exhaustion_refuses_instead_of_generating_without_evidence(self):
        llm = ScriptedLLM([judgment(rewritten_query='unknown2'),
                           judgment(rewritten_query='unknown3')])
        result = AgenticRAG(self.index, llm, max_rounds=2).ask('unknown1')
        self.assertEqual(result.status, 'insufficient_evidence')
        self.assertEqual(len(result.trace), 2)
        self.assertEqual(result.sources, [])

    def test_repeated_rewrite_stops_early(self):
        llm = ScriptedLLM([judgment(rewritten_query='住宿')])
        result = AgenticRAG(self.index, llm).ask('住宿')
        self.assertEqual(result.status, 'insufficient_evidence')
        self.assertEqual(len(result.trace), 1)

    def test_unknown_judgment_citation_cannot_authorize_answer(self):
        llm = ScriptedLLM([judgment(True, ['invented:0'])])
        result = AgenticRAG(self.index, llm).ask('住宿')
        self.assertEqual(result.status, 'insufficient_evidence')

    def test_answer_cannot_cite_document_not_in_selected_evidence(self):
        llm = ScriptedLLM([judgment(True, ['travel:0']),
                           dict(answer='每晚500元。', citations=['invented:0'])])
        with self.assertRaisesRegex(ValueError, '引用'):
            AgenticRAG(self.index, llm).ask('住宿')


if __name__ == '__main__':
    unittest.main()
