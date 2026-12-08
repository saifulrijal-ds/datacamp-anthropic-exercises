"""Exercise 01: request pertama ke Anthropic API (DataCamp, Chapter 1).

Jalankan dari root repo:
    uv run python ch01-first-request/exercise_01.py
"""

import os

import anthropic
from dotenv import load_dotenv

# override=True: nilai di .env mengalahkan variabel environment sistem
# (default-nya False dan diam-diam mengabaikan .env).
load_dotenv(override=True)

MODEL = os.getenv("MODEL", "claude-haiku-5-5")
MAX_TOKENS = 300


def extract_text(response: anthropic.types.Message) -> str:
    """Kembalikan teks jawaban Claude dari `response`.

    TODO (kamu): jangan berasumsi `response.content[0]` adalah blok teks.
    Petunjuk 1: tiap blok punya atribut `type`; pilih blok bertipe "text".
    Petunjuk 2: kalau tidak ada blok "text" (mis. stop_reason == "max_tokens"),
    kembalikan pesan yang jelas, jangan crash dan jangan string kosong.
    """
    raise NotImplementedError("TODO: isi extract_text")


def main() -> None:
    if not os.getenv("ANTHROPIC_API_KEY"):
        raise SystemExit(
            "ANTHROPIC_API_KEY belum diisi. Salin .env.example menjadi .env "
            "(lewat editor), lalu isi key-nya."
        )
    client = anthropic.Anthropic()

    # TODO (kamu): kirim prompt pertama dengan client.messages.create(...)
    #   - model=MODEL, max_tokens=MAX_TOKENS
    #   - messages: satu pesan "user" (mis. ringkas manfaat Claude dalam satu kalimat)
    response = None  # ganti dengan hasil client.messages.create(...)

    print(extract_text(response))
    print("stop_reason:", response.stop_reason)  # TODO: cetak setelah response terisi
    print("usage:", response.usage)


if __name__ == "__main__":
    main()
