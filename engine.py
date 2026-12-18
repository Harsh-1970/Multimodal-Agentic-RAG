"""Retrieval and evidence selection. No network access in this module."""
from dataclasses import dataclass
from math import hypot
import re


@dataclass
class Source:
    name: str
    part: object
    vector: list[float]


def cosine(a, b):
    norm = hypot(*a) * hypot(*b)
    if not norm or len(a) != len(b):
        raise ValueError("Embeddings need matching dimensions and nonzero norms.")
    return sum(x*y for x, y in zip(a, b)) / norm


def investigate(question, sources, embed, answer, rewrite, threshold=0.25):
    """Make at most two retrieval attempts. Cite stable 1-based source IDs."""
    query = question
    history = []
    for attempt in range(2):
        vector = embed(query)
        ranked = sorted(((i, cosine(vector, s.vector)) for i, s in
                         enumerate(sources, 1)), key=lambda pair: -pair[1])
        history.append((query, ranked))
        hits = [(i, sources[i-1].part) for i, score in ranked[:3] if score >= threshold]
        if hits:
            draft = answer(question, hits)
            ids = {int(x) for x in re.findall(r'\[(\d+)\]', draft)}
            if ids and ids <= {i for i, _ in hits}:
                return draft, history
        if not attempt:
            query = rewrite(question)
    return "I couldn't find enough cited evidence to answer this question.", history
