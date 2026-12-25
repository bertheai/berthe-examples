"""One chat completion, in Lingala.

python python/quickstart.py
"""

from berthe import Berthe


def main() -> None:
    client = Berthe()  # BERTHE_API_URL + BERTHE_API_KEY, else preview mode
    print(f"[mode: {client.mode}]")
    response = client.chat(
        model="berthe-mikro-1.0-instruct",
        messages=[{"role": "user", "content": "Mbote! Yo nani?"}],
        lang="ln",
    )
    print(response.text)
    print(f"[{response.usage.total_tokens} tokens, preview={response.preview}]")


if __name__ == "__main__":
    main()
