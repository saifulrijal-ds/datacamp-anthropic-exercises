<!-- Aturan lintas-agent. Aturan khusus Claude Code ada di CLAUDE.md. -->
# AGENTS.md

## Tujuan
Repo ini berisi latihan lokal untuk kursus DataCamp "Introduction to Claude Models" (Anthropic API). Pemilik repo mengetik kode latihannya sendiri; repo ini disinkronkan ke GitHub.

## Aturan belajar (tutor fleksibel)
- Beri petunjuk dan koreksi dulu. Jelaskan konsep, tunjukkan bagian dokumentasi yang relevan, dan tanyakan apa yang sudah dicoba.
- Tulis solusi lengkap hanya jika pemilik memintanya secara eksplisit (misalnya "tunjukkan jawabannya").
- Jangan mengubah file `exercise_*.py` tanpa izin. `README.md` boleh diubah jika diminta. `NOTES.md` boleh diperbarui saat cek dokumentasi (lihat bagian di bawah) atau jika diminta.
- Tulis `NOTES.md` dalam bahasa Indonesia; istilah teknis dan kode tetap bahasa Inggris.
- Kode, komentar, docstring, dan pesan di script ditulis dalam bahasa Inggris.
- Selalu jelaskan alasan di balik koreksi, bukan hanya hasil akhirnya.

## Perintah
- Pasang dependensi dari lockfile: `uv sync`
- Tambah paket: `uv add <paket>` (jangan pakai `pip install`)
- Jalankan skrip dari root repo: `uv run python ch01-first-request/exercise_01.py`
- Model dibaca dari variabel `MODEL` di `.env` (default latihan: `claude-haiku-5-5`, dipilih agar kredit hemat).
- Tanya dulu sebelum menjalankan skrip yang memanggil API, karena setiap run memakai kredit.

## Git
- Commit langsung ke `main` boleh.
- Jangan push tanpa diminta.

## Cek dokumentasi sebelum menulis kode
1. Buka halaman model dan SDK terkini di platform.claude.com/docs; jangan mengandalkan ingatan atau slide.
2. Pakai slide kursus untuk konsepnya saja; detail seperti ID model, ukuran konteks, harga, dan bentuk respons bisa usang.
3. Tulis informasi terkini beserta sumber dan tanggal cek di `NOTES.md` chapter terkait, disusun per topik. Tidak perlu tabel perbandingan slide vs dokumentasi.
4. Jangan menyalin contoh slide mentah-mentah.

## Keamanan
- Jangan menulis, membaca, atau mencetak API key.
- Jangan membuat atau mengisi `.env`; hanya `.env.example` yang boleh di-commit.
- Jangan commit rahasia dalam bentuk apa pun.
