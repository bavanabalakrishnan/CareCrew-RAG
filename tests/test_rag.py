import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from carecrew.rag import _chunks  # noqa: E402


def test_chunks_respect_size():
    text = "\n\n".join(["a" * 300] * 6)
    chunks = list(_chunks(text, size=700))
    assert len(chunks) > 1
    assert all(len(c) <= 1000 for c in chunks)
