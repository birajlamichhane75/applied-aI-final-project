import os
import datetime
from pathlib import Path
import anthropic

DATA_DIR = Path(__file__).parent / "data"
LOGS_DIR = Path(__file__).parent / "logs"

_chunks = None


def _load_chunks():
    chunks = []
    for txt_file in sorted(DATA_DIR.glob("*.txt")):
        text = txt_file.read_text(encoding="utf-8")
        file_chunks = [c.strip() for c in text.split("\n\n") if c.strip()]
        chunks.extend(file_chunks)
    return chunks


def _get_chunks():
    global _chunks
    if _chunks is None:
        _chunks = _load_chunks()
    return _chunks


def retrieve(query: str, top_k: int = 2) -> str:
    chunks = _get_chunks()
    if not chunks:
        return ""
    if not query.strip():
        return "\n\n".join(chunks[:top_k])

    query_words = set(query.lower().split())
    scored = []
    for chunk in chunks:
        chunk_lower = chunk.lower()
        score = sum(1 for word in query_words if word in chunk_lower)
        scored.append((score, chunk))

    scored.sort(key=lambda x: x[0], reverse=True)
    top = [chunk for _, chunk in scored[:top_k]]
    return "\n\n".join(top)


def ask_ai_with_rag(question: str, api_key: str) -> tuple:
    context = retrieve(question)

    client = anthropic.Anthropic(api_key=api_key)
    message = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=512,
        system=(
            "You are a helpful game assistant for a number guessing game. "
            "Use the provided context to answer questions. "
            "Be concise and friendly. If the context does not contain "
            "the answer, say so honestly."
        ),
        messages=[
            {
                "role": "user",
                "content": f"Context:\n{context}\n\nQuestion: {question}",
            }
        ],
    )

    response_text = message.content[0].text

    LOGS_DIR.mkdir(exist_ok=True)
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_path = LOGS_DIR / "rag_log.txt"
    with open(log_path, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] Q: {question}\n")
        f.write(f"[{timestamp}] A: {response_text}\n\n")

    return response_text, context
