"""Exercise 01: first request to the Anthropic API (DataCamp, Chapter 1).

Run from the repo root:
    uv run python ch01-first-request/exercise_01.py
"""

import os

import anthropic
from dotenv import load_dotenv

# override=True: values in .env win over system environment variables
# (the default is False, which silently ignores .env).
load_dotenv(override=True)

MODEL = os.getenv("MODEL", "claude-haiku-5-5")
MAX_TOKENS = 16000
PROMPT = "What capabilities make Claude well-suited for enterprise applications?"


def extract_text(response: anthropic.types.Message) -> str:
    """Return Claude's answer text from `response`.

    `response.content` can hold several blocks (e.g. a thinking block before
    the text), so search for the first non-empty "text" block instead of
    assuming `content[0]`. If there is none, return a message that explains
    why, based on `stop_reason`.
    """
    for block in response.content:
        if block.type == "text" and block.text:
            return block.text

    if response.stop_reason == "max_tokens":
        return (
            "Model stopped before completing the response. "
            f"Increase MAX_TOKENS. Stop reason: {response.stop_reason}"
        )
    return f"No text in the response. Stop reason: {response.stop_reason}"


def main() -> None:
    if not os.getenv("ANTHROPIC_API_KEY"):
        raise SystemExit(
            "ANTHROPIC_API_KEY is not set. Copy .env.example to .env "
            "(in your editor), then fill in the key."
        )
    client = anthropic.Anthropic()

    try:
        response = client.messages.create(
            model=MODEL,
            max_tokens=MAX_TOKENS,
            messages=[{"role": "user", "content": PROMPT}],
        )
    except anthropic.NotFoundError:
        raise SystemExit("Model not found")
    except anthropic.APIStatusError as e:
        raise SystemExit(f"API status error. {e}")
    except anthropic.APIConnectionError as e:
        raise SystemExit(f"API connection error. {e}")
    except Exception as e:
        raise SystemExit(f"Error: {e}")

    print(extract_text(response))
    print("stop_reason:", response.stop_reason)
    print("usage:", response.usage)


if __name__ == "__main__":
    main()
