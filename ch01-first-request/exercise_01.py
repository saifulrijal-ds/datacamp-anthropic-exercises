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
MAX_TOKENS = 300


def extract_text(response: anthropic.types.Message) -> str:
    """Return Claude's answer text from `response`.

    TODO (you): don't assume `response.content[0]` is a text block.
    Hint 1: every block has a `type` attribute; pick the blocks of type "text".
    Hint 2: if there is no "text" block (e.g. stop_reason == "max_tokens"),
    return a clear message: don't crash and don't return an empty string.
    """
    raise NotImplementedError("TODO: implement extract_text")


def main() -> None:
    if not os.getenv("ANTHROPIC_API_KEY"):
        raise SystemExit(
            "ANTHROPIC_API_KEY is not set. Copy .env.example to .env "
            "(in your editor), then fill in the key."
        )
    client = anthropic.Anthropic()

    # TODO (you): send the first prompt with client.messages.create(...)
    #   - model=MODEL, max_tokens=MAX_TOKENS
    #   - messages: one "user" message (e.g. summarize Claude's benefits in one sentence)
    response = None  # replace with the result of client.messages.create(...)

    print(extract_text(response))
    print("stop_reason:", response.stop_reason)  # TODO: print once response is set
    print("usage:", response.usage)


if __name__ == "__main__":
    main()
