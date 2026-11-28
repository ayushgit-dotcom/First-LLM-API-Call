
import hashlib
import json
from pathlib import Path

from google.genai import types

EMBEDDING_MODEL = "gemini-embedding-001"
CACHE_PATH = Path("cache/embeddings.json")


def _cache_key(
    text: str,
    task_type: str,
    model: str = EMBEDDING_MODEL
) -> str:
    """Generate a unique cache key for each text and task type."""

    raw = f"{model}::{task_type}::{text}".encode("utf-8")

    return hashlib.sha256(raw).hexdigest()


def _load_cache() -> dict:
    """Load previously saved embeddings."""

    CACHE_PATH.parent.mkdir(parents=True, exist_ok=True)

    if not CACHE_PATH.exists():
        return {}

    try:
        return json.loads(
            CACHE_PATH.read_text(encoding="utf-8")
        )

    except (json.JSONDecodeError, OSError):
        return {}


def _save_cache(cache: dict):
    """Save embeddings to the local JSON cache."""

    CACHE_PATH.parent.mkdir(parents=True, exist_ok=True)

    CACHE_PATH.write_text(
        json.dumps(cache, ensure_ascii=False),
        encoding="utf-8"
    )


def get_embedding(
    client,
    text: str,
    task_type: str
) -> list[float]:
    """Generate embeddings or reuse cached embeddings."""

    cache = _load_cache()

    # Generate a unique key
    key = _cache_key(text, task_type)

    # Check whether embedding already exists
    if key in cache:

        print("[CACHE HIT] Reusing saved embedding.")

        return cache[key]

    print("[CACHE MISS] Generating new embedding.")

    # Generate embedding using Gemini
    result = client.models.embed_content(
        model=EMBEDDING_MODEL,
        contents=text,
        config=types.EmbedContentConfig(
            task_type=task_type
        )
    )

    # Validate response
    if not result.embeddings or not result.embeddings[0].values:
        raise RuntimeError(
            "Gemini returned an empty embedding."
        )

    # Convert embedding into a list
    vector = list(result.embeddings[0].values)

    # Save embedding in cache
    cache[key] = vector

    _save_cache(cache)

    return vector
