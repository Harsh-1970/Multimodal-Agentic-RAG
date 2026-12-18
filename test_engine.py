import unittest
from engine import Source, cosine, investigate


class RetrievalTests(unittest.TestCase):
    def setUp(self):
        self.docs = [Source("note", "a", [1, 0]), Source("image", "b", [0, 1])]

    def test_cosine(self):
        self.assertAlmostEqual(cosine([1, 1], [2, 2]), 1)
        with self.assertRaises(ValueError):
            cosine([0, 0], [1, 2])

    def test_ranking(self):
        result, trace = investigate("q", self.docs, lambda q: [0, 1],
                                    lambda q, hits: str(hits[0][1])+" [2]", self.fail)
        self.assertEqual(result, "b [2]")
        self.assertEqual(trace[0][1][0][0], 2)

    def test_retry(self):
        result, trace = investigate("q", self.docs, lambda q: [-1, 0] if q == "q" else [1, 0],
                                    lambda q, hits: "note [1]", lambda q: "new")
        self.assertEqual(len(trace), 2)
        self.assertEqual(result, "note [1]")

    def test_abstain(self):
        for draft in ("no evidence", "wrong [2]", "unknown [99]"):
            result, trace = investigate("q", self.docs, lambda q: [1, 0],
                                        lambda q, hits: draft, lambda q: q)
            self.assertIn("couldn't find", result)
            self.assertEqual(len(trace), 2)
