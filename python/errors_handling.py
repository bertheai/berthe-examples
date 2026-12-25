"""Handle API errors the right way.

python python/errors_handling.py
"""

from __future__ import annotations

import time

from berthe import (
    APIConnectionError,
    APIError,
    AuthError,
    BadRequestError,
    Berthe,
    BertheError,
    NotFoundError,
    RateLimitError,
)


def ask(client: Berthe, question: str, attempts: int = 3) -> str:
    for attempt in range(1, attempts + 1):
        try:
            return client.chat(messages=[{"role": "user", "content": question}]).text
        except RateLimitError as exc:
            # The SDK already retried; wait as long as the server asks, then try again.
            delay = exc.retry_after or 2.0
            print(f"rate limited, waiting {delay:.0f}s (attempt {attempt})")
            time.sleep(delay)
        except AuthError:
            raise SystemExit("Invalid or missing key: check BERTHE_API_KEY.") from None
        except NotFoundError as exc:
            raise SystemExit(f"Unknown model or route: {exc.message}") from None
        except BadRequestError as exc:
            raise SystemExit(f"Invalid request: {exc.message}") from None
        except APIConnectionError as exc:
            raise SystemExit(f"Cannot reach the API ({exc}). Check BERTHE_API_URL.") from None
        except APIError as exc:
            print(f"server error {exc.status_code}: {exc.message}")
        except BertheError as exc:  # any other API error
            raise SystemExit(str(exc)) from None
    raise SystemExit("giving up")


def main() -> None:
    client = Berthe(max_retries=2, timeout=20)
    print(f"[mode: {client.mode}]")
    print(ask(client, "Moyo! Udi muimpe?"))

    # Invalid arguments fail before any request.
    try:
        client.chat(messages=[{"role": "user", "content": "x"}], lang="xx")
    except ValueError as exc:
        print(f"ValueError: {exc}")


if __name__ == "__main__":
    main()
