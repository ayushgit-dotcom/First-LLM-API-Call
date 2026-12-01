import os

from rag.chunking import load_note_files
from rag.retrieval import retrieve


def answer_from_notes(client, question: str, notes_dir: str = "notes", top_k: int = 3):
    """Retrieve relevant notes and ask Gemini to answer only from that context."""
    chunks = load_note_files(notes_dir)
    if not chunks:
        raise RuntimeError("No text notes found. Add .txt files inside the notes/ folder.")

    results = retrieve(question, chunks, client, top_k=top_k)
    if not results:
        raise RuntimeError("No relevant note chunks were found.")

    context_parts = []
    for item in results:
        context_parts.append(
            f"[Source: {item['source']} | Chunk: {item['chunk_id']}]\n{item['text']}"
        )
    context = "\n\n".join(context_parts)

    prompt = f"""
You are StudyBuddy, a study assistant using retrieval-augmented generation.
Answer the question using ONLY the note excerpts in the context below.
Do not add outside facts. If the notes do not contain the answer, say:
"I couldn't find that information in your notes."

Context:
{context}

Question: {question}

Give a clear, student-friendly answer.

IMPORTANT:
1. Include all important facts from the relevant note excerpts.
2. Do not omit useful details related to the question.
3. Preserve important definitions and explanations.
4. Answer the complete question using only the provided context.
5. If multiple relevant details exist, include them in your answer.
6. Mention uncertainty if the notes are incomplete.
"""
    response = client.models.generate_content(
        model=os.getenv("GEMINI_CHAT_MODEL", "gemini-3.5-flash-lite"),
        contents=prompt,
    )
    answer = response.text or "I couldn't generate an answer."
    sources = [
        {
            "source": item["source"],
            "chunk_id": item["chunk_id"],
            "score": item["score"],
        }
        for item in results
    ]
    return answer, sources
