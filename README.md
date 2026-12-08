# datacamp-anthropic-exercises

Latihan lokal untuk kursus DataCamp "Introduction to Claude Models" (Anthropic API). Kode latihan diketik sendiri; Claude Code boleh dipakai sebagai tutor (lihat `AGENTS.md`).

## Prasyarat
- [uv](https://docs.astral.sh/uv/) terpasang
- API key Anthropic (kredit terbatas, jadi latihan memakai `claude-haiku-5-5`)

## Setup
1. Pasang dependensi: `uv sync`
2. Salin `.env.example` menjadi `.env` **lewat editor** (jangan `echo > .env` di PowerShell 5.1: hasilnya bisa berformat UTF-16 dan gagal terbaca), lalu isi `ANTHROPIC_API_KEY`.
3. Pasang spend limit di Anthropic Console agar biaya tidak tak terduga.

## Menjalankan
Dari root repo:

```
uv run python ch01-first-request/exercise_01.py
```

Setiap exercise berdiri sendiri: membaca `.env` sendiri, tanpa modul bersama.

## Cek dokumentasi
Slide kursus bisa usang. Sebelum menulis kode, bandingkan dengan dokumentasi terkini di platform.claude.com/docs dan catat perbedaannya di `NOTES.md` chapter terkait (sumber + tanggal).

## Progres
| Chapter | Topik | Status |
|---|---|---|
| 01 | Apa itu Claude dan Anthropic API; request pertama | Sedang berjalan |
| berikutnya | menyusul | Belum dimulai |
