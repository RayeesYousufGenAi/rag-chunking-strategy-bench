"""Sentence-aware vs fixed-size chunking evaluator for RAG pipelines."""

from __future__ import annotations

import re


def chunk_fixed(text: str, max_chars: int = 120) -> list[str]:
    return [text[i : i + max_chars].strip() for i in range(0, len(text), max_chars) if text[i : i + max_chars].strip()]


def chunk_sentences(text: str, max_chars: int = 120) -> list[str]:
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s.strip()]
    chunks: list[str] = []
    cur = ""
    for sent in sentences:
        if cur and len(cur) + 1 + len(sent) > max_chars:
            chunks.append(cur)
            cur = sent
        else:
            cur = f"{cur} {sent}".strip() if cur else sent
    if cur:
        chunks.append(cur)
    return chunks


def boundary_preservation_rate(chunks: list[str]) -> float:
    if not chunks:
        return 0.0
    clean = sum(1 for c in chunks if c.endswith((".", "!", "?")))
    return round(clean / len(chunks), 4)
