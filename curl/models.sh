#!/usr/bin/env bash
# List the available models.
#   BERTHE_API_URL=https://api.example.com/v1 BERTHE_API_KEY=sk-berthe-live-... ./curl/models.sh
set -euo pipefail

if [[ -z "${BERTHE_API_URL:-}" || -z "${BERTHE_API_KEY:-}" || "${BERTHE_API_KEY}" == sk-berthe-preview-* ]]; then
  echo "[preview] BERTHE_API_URL or a live BERTHE_API_KEY is not set: nothing was sent." >&2
  echo "[preview] Models available in preview mode:" >&2
  cat <<'JSON'
{
  "object": "list",
  "data": [
    {"id": "berthe-mikro-1.0-instruct", "object": "model", "owned_by": "fomadev", "preview": true},
    {"id": "berthe-mikro-1.0-base", "object": "model", "owned_by": "fomadev", "preview": true}
  ]
}
JSON
  exit 0
fi

curl -sS "${BERTHE_API_URL%/}/models" -H "Authorization: Bearer ${BERTHE_API_KEY}"
echo
