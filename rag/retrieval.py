from rag.embeddings import get_embedding
from rag.similarity import cosine_similarity


def retrieve(question: str, chunks: list[dict], client, top_k: int = 3) -> list[dict]:
    """Rank note chunks by cosine similarity to the user's question."""
    if not chunks:
        return []

    query_vector = get_embedding(client, question, "RETRIEVAL_QUERY")
    ranked = []

    for chunk in chunks:
        document_vector = get_embedding(
            client, chunk["text"], "RETRIEVAL_DOCUMENT"
        )
        score = cosine_similarity(query_vector, document_vector)
        ranked.append({**chunk, "score": score})

    ranked.sort(key=lambda item: item["score"], reverse=True)
    return ranked[:top_k]
