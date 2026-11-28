from rag.chunking import chunk_text


def test_empty_text():
    assert chunk_text("") == []


def test_single_chunk():
    assert chunk_text("hello world", size=20, overlap=2) == ["hello world"]


def test_chunks_overlap():
    text = "abcdefghijklmnopqrstuvwxyz"
    chunks = chunk_text(text, size=10, overlap=3)
    assert chunks[0] == "abcdefghij"
    assert chunks[1].startswith("hij")
    assert chunks[-1].endswith("z")
