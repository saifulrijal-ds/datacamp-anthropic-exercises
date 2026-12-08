# Catatan Chapter 01: slide vs dokumentasi hari ini

Kolom "Dicek" = tanggal pengecekan terhadap dokumentasi. Perilaku nyata tetap perlu kamu amati sendiri lewat run pertama exercise.

| Item | Slide | Dokumentasi / temuan hari ini | Sumber | Dicek |
|---|---|---|---|---|
| ID model | `claude-sonnet-4-6` | Model terbaru: `claude-fable-5-2`, `claude-opus-5-5`, `claude-sonnet-5-5`, `claude-haiku-5-5`. `claude-sonnet-4-6` masih berstatus Active (bukan deprecated), retirement paling cepat 17 Februari 2027, tetapi sudah bukan model terbaru. | platform.claude.com/docs/en/models/overview; platform.claude.com/docs/en/about-claude/model-deprecations | 2026-12-08 |
| Konteks | "up to 200k input tokens" | 1M token untuk semua model terbaru; output maksimum 128K. | platform.claude.com/docs/en/models/overview | 2026-12-08 |
| `import os` | `os.getenv(...)` tanpa `import os` | Perlu `import os`, kalau tidak `NameError`. | slide hlm. 14 | 2026-12-08 |
| `Anthropic()` tanpa key | tidak dibahas | Di `anthropic` 2.18.0, membuat client tanpa key tidak error; kesalahan baru muncul saat request. Karena itu exercise punya guard di awal `main()`. | diuji langsung | 2026-12-08 |
| Mengambil teks | `response.content[0].text` | Tanpa field `thinking`, Haiku 5.5 memakai adaptive thinking ("thinking on by default"); apakah ia benar-benar berpikir tergantung kerumitan request. Bila berpikir, blok `thinking` datang SEBELUM blok `text`, jadi `content[0].text` bisa gagal; bila model melewatkan thinking, blok itu tidak ada. `display` default `"omitted"`: blok `thinking` berisi field `thinking` kosong dan `signature`, tokennya tetap ditagih. Default effort Haiku 5.5: `medium`. Terverifikasi dari dokumentasi; tetap amati sendiri isi `response.content` saat run pertama. | platform.claude.com/docs/en/build-with-claude/thinking; platform.claude.com/docs/en/build-with-claude/adaptive-thinking | 2026-12-08 |
| `max_tokens` | 100 | Token thinking dihitung ke `max_tokens`, jadi nilai kecil bisa habis sebelum jawaban muncul (`stop_reason == "max_tokens"`). Exercise memakai 300. | platform.claude.com/docs/en/build-with-claude/adaptive-thinking | 2026-12-08 |
| Mematikan thinking | tidak dibahas | Haiku 5.5 menerima `thinking={"type": "disabled"}` pada effort `high` ke bawah; pada `xhigh` atau `max` hasilnya error 400. Terverifikasi dari dokumentasi; uji sendiri dan catat hasilnya. | platform.claude.com/docs/en/build-with-claude/thinking | 2026-12-08 |
