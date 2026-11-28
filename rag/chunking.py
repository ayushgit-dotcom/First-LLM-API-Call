from pathlib import Path


def chunk_text(text: str, size: int = 800, overlap: int = 100) -> list[str]:
    """Split text into overlapping character chunks."""
    if size <= 0:
        raise ValueError("size must be greater than zero")
    if overlap < 0 or overlap >= size:
        raise ValueError("overlap must be >= 0 and smaller than size")

    cleaned = " ".join(text.split())
    if not cleaned:
        return []

    chunks = []
    start = 0
    while start < len(cleaned):
        end = min(start + size, len(cleaned))
        chunk = cleaned[start:end].strip()
        if chunk:
            chunks.append(chunk)
        if end == len(cleaned):
            break
        start = end - overlap
    return chunks


def load_note_files(notes_dir: str = "notes") -> list[dict]:
    """Read all .txt files from notes_dir and return source/text records."""
    folder = Path(notes_dir)
    if not folder.exists():
        raise FileNotFoundError(f"Notes folder not found: {folder.resolve()}")

    records = []
    for path in sorted(folder.glob("*.txt")):
        text = path.read_text(encoding="utf-8").strip()
        if text:
            for index, chunk in enumerate(chunk_text(text)):
                records.append({
                    "source": path.name,
                    "chunk_id": index,
                    "text": chunk,
                })
    return records
