# Interview Preparation — `rag-chunking-strategy-bench`

- **Category:** RAG and Knowledge Systems
- **Target Role:** RAG Engineer
- **Problem Solved:** Compares fixed-character chunking against sentence-aware chunking using sentence-boundary preservation metrics.
- **Testing Strategy:** Deterministic offline tests (`1/1` passing via `PYTHONPATH=src python3 -m unittest discover -s tests -v`).
- **Security & Privacy:** No hardcoded credentials; operates on synthetic or isolated test fixtures.
