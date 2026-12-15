import unittest

from chunk_bench.chunkers import boundary_preservation_rate, chunk_fixed, chunk_sentences


class TestChunkBench(unittest.TestCase):
    def test_sentence_chunker_preserves_boundaries_better_than_fixed(self):
        text = "First sentence is concise. Second sentence explains RAG chunking clearly. Third sentence closes cleanly."
        fixed = chunk_fixed(text, max_chars=45)
        sent = chunk_sentences(text, max_chars=75)
        self.assertGreater(boundary_preservation_rate(sent), boundary_preservation_rate(fixed))


if __name__ == "__main__":
    unittest.main()
