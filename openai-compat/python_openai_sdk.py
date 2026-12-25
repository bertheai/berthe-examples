"""Call Berthe with the official OpenAI Python SDK.

The Berthe API is OpenAI-compatible: point `base_url` at it. Berthe extensions
(`lang`, `tools`, `rags`) go in `extra_body`.

Without BERTHE_API_URL and a live key, this falls back to the Berthe SDK preview mode.

    pip install -r openai-compat/requirements.txt
    python openai-compat/python_openai_sdk.py
"""

from __future__ import annotations

import os

MESSAGES = [{"role": "user", "content": "Mbote! Yo nani?"}]


def main() -> None:
    url = os.environ.get("BERTHE_API_URL", "")
    key = os.environ.get("BERTHE_API_KEY", "")

    if not url or not key or key.startswith("sk-berthe-preview-"):
        from berthe import Berthe

        print("[preview] No live API configured: using the Berthe SDK preview mode.")
        print(Berthe(mode="preview").chat(messages=MESSAGES, lang="ln").text)
        return

    from openai import OpenAI

    client = OpenAI(base_url=url, api_key=key)
    completion = client.chat.completions.create(
        model="berthe-mikro-1.0-instruct",
        messages=MESSAGES,  # type: ignore[arg-type]
        extra_body={"lang": "ln"},
    )
    print(completion.choices[0].message.content)


if __name__ == "__main__":
    main()
