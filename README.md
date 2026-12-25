# Berthe examples

Runnable examples for the **Berthe API**, the assistant built on Berthe-Mikro (Lingala,
Swahili, Kikongo, Tshiluba, French, English).

Every example reads `BERTHE_API_URL` and `BERTHE_API_KEY`. When they are not set, the SDK
examples run in **preview mode**: offline, deterministic answers flagged `preview: true`. The
public API is not online yet, so preview mode is what you will see today.

Documentation: [berthe-docs](https://github.com/bertheai/berthe-docs) ·
SDKs: [berthe-python](https://github.com/bertheai/berthe-python) ·
[berthe-js](https://github.com/bertheai/berthe-js) ·
CLI: [berthe-cli](https://github.com/bertheai/berthe-cli)

## Contents

| Folder           | Example                  | Shows                                               |
|------------------|--------------------------|-----------------------------------------------------|
| `python/`        | `quickstart.py`          | One completion in Lingala                           |
|                  | `streaming.py`           | Streaming in Swahili                                |
|                  | `tool_web_search.py`     | The `tools` extension (`web_search`)                |
|                  | `rag_local.py`           | Local retrieval over your own documents             |
|                  | `errors_handling.py`     | Typed errors, rate limits, invalid arguments        |
| `javascript/`    | `quickstart.mjs`         | One completion with the JS SDK                      |
|                  | `streaming.mjs`          | `for await` streaming                               |
|                  | `nextjs-route.ts`        | Next.js App Router route streaming to the browser   |
| `curl/`          | `chat.sh`, `models.sh`   | Raw HTTP requests                                   |
| `openai-compat/` | `python_openai_sdk.py`   | The official OpenAI Python SDK pointed at Berthe    |
|                  | `node_openai_sdk.mjs`    | The official OpenAI Node SDK pointed at Berthe      |

## Setup

```bash
cp .env.example .env   # optional: fill in a live key and URL; never commit it
```

The SDKs are not on PyPI or npm yet; the examples install them from GitHub.

### Python (3.10+)

```bash
python -m venv .venv && . .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r python/requirements.txt
python python/quickstart.py
```

### JavaScript (Node 18+)

```bash
cd javascript
npm install
node quickstart.mjs
```

### curl

```bash
export BERTHE_API_URL=https://api.example.com/v1   # your Berthe API base URL
export BERTHE_API_KEY=sk-berthe-live-...
./curl/chat.sh
```

Without these variables the scripts send nothing and print the request (or the preview models).

### OpenAI compatibility

The Berthe API follows the OpenAI chat completions format (`POST /v1/chat/completions`,
`GET /v1/models`, SSE streaming ending with `data: [DONE]`). Any OpenAI client works by setting
its base URL. `lang`, `tools` and `rags` are Berthe extensions, backward-compatible with OpenAI:
send them as extra body fields. The Berthe SDKs themselves do not depend on `openai`.

```bash
pip install -r openai-compat/requirements.txt
python openai-compat/python_openai_sdk.py
```

## Languages

`ln` Lingala · `sw` Swahili · `kg` Kikongo (as spoken in Kinshasa, Kongo Central and Bandundu,
i.e. Kituba) · `lu` Tshiluba · `fr` French · `en` English

## License

[MIT](LICENSE) © FomaDev

---

## Résumé en français

Exemples prêts à l'emploi pour l'API Berthe : Python, JavaScript, curl et compatibilité OpenAI.
Chaque exemple lit `BERTHE_API_URL` et `BERTHE_API_KEY` ; sans eux, les exemples SDK tournent en
**mode aperçu** (réponses locales simulées, `preview: true`), car l'API publique n'est pas encore
en ligne. Ne committez jamais votre clé. Documentation : [berthe-docs](https://github.com/bertheai/berthe-docs).
