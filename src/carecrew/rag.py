"""Minimal RAG layer: chunk -> embed -> store (ChromaDB) -> retrieve."""
from pathlib import Path

import chromadb
from chromadb.utils import embedding_functions

from .config import CHROMA_DIR, DATA_DIR

COLLECTION = "diagnostic_tests"


def _collection():
    client = chromadb.PersistentClient(path=CHROMA_DIR)
    return client.get_or_create_collection(
        COLLECTION, embedding_function=embedding_functions.DefaultEmbeddingFunction()
    )


def _chunks(text: str, size: int = 800):
    paras, buf = [p.strip() for p in text.split("\n\n") if p.strip()], ""
    for p in paras:
        if len(buf) + len(p) > size and buf:
            yield buf
            buf = ""
        buf += ("\n\n" if buf else "") + p
    if buf:
        yield buf


def ingest(data_dir: Path = DATA_DIR) -> int:
    col, n = _collection(), 0
    for f in sorted(Path(data_dir).glob("**/*")):
        if f.suffix.lower() not in {".md", ".txt"}:
            continue
        for i, chunk in enumerate(_chunks(f.read_text(encoding="utf-8"))):
            col.upsert(ids=[f"{f.stem}-{i}"], documents=[chunk], metadatas=[{"source": f.name}])
            n += 1
    return n


def retrieve(query: str, k: int = 4) -> str:
    col = _collection()
    if col.count() == 0:
        ingest()
    res = col.query(query_texts=[query], n_results=k)
    docs, metas = res["documents"][0], res["metadatas"][0]
    return "\n\n---\n\n".join(f"[{m['source']}]\n{d}" for d, m in zip(docs, metas))
