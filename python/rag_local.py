"""Answer from your own documents (local retrieval-augmented generation).

The retrieval runs on your machine: a tiny keyword scorer picks the most relevant passages
and sends them to the model as context. No vector database needed for small corpora.

For the server-side knowledge bases, pass `rags=["global"]` to `chat()` instead.

    python python/rag_local.py "Ndenge nini nakoki kofuta?"
"""

from __future__ import annotations

import re
import sys

from berthe import Berthe

DOCUMENTS = {
    "horaires.txt": "Le magasin de Gombe est ouvert du lundi au samedi, de 8 h à 18 h.",
    "paiement.txt": "On peut payer en espèces, par M-Pesa, Airtel Money ou Orange Money.",
    "livraison.txt": "La livraison à Kinshasa prend 24 à 48 heures. Elle est gratuite dès 50 USD.",
    "lingala.txt": (
        "Kofuta (payer) : okoki kofuta na mbongo to na M-Pesa, Airtel Money to Orange Money."
    ),
}


def tokens(text: str) -> set[str]:
    return {t for t in re.findall(r"\w+", text.lower()) if len(t) > 2}


def retrieve(question: str, k: int = 2) -> list[tuple[str, str]]:
    query = tokens(question)
    scored = sorted(DOCUMENTS.items(), key=lambda item: len(query & tokens(item[1])), reverse=True)
    return scored[:k]


def main() -> None:
    question = " ".join(sys.argv[1:]) or "Comment puis-je payer avec M-Pesa ?"
    passages = retrieve(question)
    context = "\n".join(f"[{name}] {text}" for name, text in passages)

    client = Berthe()
    print(f"[mode: {client.mode}] sources: {', '.join(name for name, _ in passages)}")
    response = client.chat(
        messages=[
            {
                "role": "system",
                "content": "Réponds uniquement à partir des sources suivantes, et cite-les.\n"
                + context,
            },
            {"role": "user", "content": question},
        ],
        temperature=0.2,
    )
    print(response.text)


if __name__ == "__main__":
    main()
