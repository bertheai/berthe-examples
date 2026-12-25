"""Let the model use the server-side web search tool.

`tools` is a Berthe extension: the server runs the tool and the answer includes what it
found. In preview mode the tool is acknowledged but not executed.

    python python/tool_web_search.py
"""

from berthe import Berthe


def main() -> None:
    client = Berthe()
    print(f"[mode: {client.mode}]")
    response = client.chat(
        messages=[
            {"role": "user", "content": "Quelles sont les nouvelles de Kinshasa aujourd'hui ?"}
        ],
        lang="fr",
        tools=["web_search"],
    )
    print(response.text)


if __name__ == "__main__":
    main()
