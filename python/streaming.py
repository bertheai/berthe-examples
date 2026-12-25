"""Stream an answer in Swahili, chunk by chunk.

python python/streaming.py
"""

from berthe import Berthe


def main() -> None:
    client = Berthe()
    print(f"[mode: {client.mode}]")
    with client.chat(
        messages=[{"role": "user", "content": "Habari! Niambie kuhusu Mto Kongo."}],
        lang="sw",
        stream=True,
    ) as stream:
        for chunk in stream:
            print(chunk.delta, end="", flush=True)
    print(f"\n[{len(stream.text)} characters]")


if __name__ == "__main__":
    main()
