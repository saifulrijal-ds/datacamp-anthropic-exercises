# Catatan Chapter 01: Request pertama ke Claude

Isi catatan ini mengikuti dokumentasi resmi yang dicek pada 2026-12-08 (sumber di bagian akhir). Perilaku nyata tetap perlu diamati sendiri lewat run exercise.

## 1. Client dan request pertama

- **`import os`** wajib ada kalau memakai `os.getenv(...)`; tanpa itu muncul `NameError`.
- **`Anthropic()` tanpa key tidak langsung error** (diuji di `anthropic` 2.18.0). Kesalahan baru muncul saat request dikirim, jadi exercise memeriksa key di awal `main()`.
- **Jangan ambil teks dengan `response.content[0].text`.** Haiku 5.5 memakai adaptive thinking secara default. Kalau model berpikir, blok `thinking` datang *sebelum* blok `text`, sehingga `content[0]` bukan teks. Loop `response.content` dan ambil blok dengan `type == "text"`.
- **Blok `thinking` biasanya kosong.** Default `display` adalah `"omitted"`: field `thinking` berisi string kosong plus `signature`. Tokennya tetap ditagih. Pakai `thinking={"type": "adaptive", "display": "summarized"}` kalau ingin melihat ringkasan penalarannya.
- **`max_tokens` termasuk token thinking.** Nilai terlalu kecil bisa habis sebelum jawaban keluar (`stop_reason == "max_tokens"`). Exercise memakai 300.

## 2. Thinking dan effort

### Thinking

- **Adaptive thinking** adalah cara sekarang: Claude sendiri yang memutuskan kapan berpikir dan seberapa dalam.
- **Extended thinking dengan `budget_tokens` sudah ditinggalkan.** Di semua model 5.x, `{"type": "enabled", "budget_tokens": N}` mengembalikan error 400. Di Opus 4.6 dan Sonnet 4.6 masih jalan tetapi berstatus deprecated.
- Perilaku per model berbeda:

| Model | Tanpa field `thinking` | `{"type": "disabled"}` |
|---|---|---|
| Haiku 5.5 (model latihan) | Adaptive thinking | Boleh di effort `high` ke bawah; 400 di `xhigh`/`max` |
| Sonnet 5.5 | Adaptive thinking | 400; pakai `{"type": "between_tools"}` untuk mematikan thinking di awal |
| Opus 5.5, Fable 5.x | Adaptive thinking | 400; thinking tidak bisa dimatikan |
| Opus 4.7 / 4.8 | Thinking **mati** | Boleh |

### Effort

- Diset lewat `output_config={"effort": "..."}`. Letaknya di dalam `output_config`, bukan di level atas.
- **Effort bukan nama baru untuk thinking.** `thinking` mengatur *apakah* Claude berpikir. `effort` mengatur *seberapa banyak kerja* di seluruh respons: thinking, teks jawaban, dan tool call. Effort tetap berlaku walau thinking dimatikan.
- **Effort selalu punya nilai.** Kalau tidak diset, default model yang dipakai: `medium` di Opus 5.5 dan Haiku 5.5, `high` di model lain.
- **Effort itu sinyal, bukan batas.** Di effort rendah, Claude tetap berpikir untuk soal yang cukup sulit, hanya lebih sedikit. Untuk batas keras, pakai `max_tokens`.

| Level | Arti | Cocok untuk |
|---|---|---|
| `low` | Paling hemat, sedikit penurunan kemampuan | Chat, tugas sederhana bervolume tinggi, subagent |
| `medium` | Seimbang (default Haiku 5.5 dan Opus 5.5) | Sebagian besar pekerjaan di Haiku 5.5 |
| `high` | Token sebanyak yang dibutuhkan tugas | Penalaran kompleks, knowledge work, tugas agent panjang |
| `xhigh` | Kemampuan ekstra untuk kerja panjang | Coding/agentic panjang dengan anggaran token besar |
| `max` | Tanpa batasan pemakaian token | Soal tersulit; sering mahal untuk keuntungan kecil |

Saran untuk Haiku 5.5: mulai dari `medium`; pakai `low` untuk chat dan tugas pendek; `high` untuk knowledge work dan instruksi yang ketat. Pakai `xhigh`/`max` hanya kalau eval menunjukkan peningkatan, dan bandingkan dulu dengan Sonnet 5.5.

### Kontrol mana yang dipakai

- Ingin lebih murah atau cepat → turunkan **effort**.
- Claude berpikir terlalu dangkal → naikkan **effort**.
- Ingin thinking benar-benar mati → `thinking={"type": "disabled"}` (hanya di model yang mengizinkan).
- Butuh batas biaya yang pasti → **`max_tokens`**.

## 3. Memilih model

| Kebutuhan | Model | Input / output per 1M token | Cache read per 1M token | Contoh |
|---|---|---|---|---|
| Kemampuan tertinggi | Fable 5.2 (`claude-fable-5-2`) | $8 / $40 | $0.20 | Agent berjam-jam, deep research |
| Agentic coding dan kerja enterprise kompleks | Opus 5.5 (`claude-opus-5-5`) | $4 / $20 | $0.20 | Refactor besar, computer use |
| Kecepatan plus kemampuan untuk kerja harian | Sonnet 5.5 (`claude-sonnet-5-5`) | $2 / $10 | $0.10 | Generate kode, analisis data, tool use |
| Latensi dan harga terendah | Haiku 5.5 (`claude-haiku-5-5`) | $0.10 / $0.50 | $0.01 | Real-time, volume tinggi, subagent |

Semua model di atas punya konteks 1M token dan output maksimum 128K. Harga Haiku 5.5 berlaku untuk prompt sampai 100K token (di atasnya $0.50 / $2.50).

### Best practice

1. **Hitung biaya per task, bukan harga per token.** Biaya ditentukan oleh tiga hal: model, effort, dan caching. Model yang lebih pintar sering menyelesaikan tugas dengan lebih sedikit langkah, jadi bisa lebih murah secara total.
2. **Atur effort dulu sebelum ganti model.** Dokumentasi: *"Tuning effort is often a better lever than switching models."* Mulai dari default model, set secara eksplisit, lalu naikkan atau turunkan berdasarkan hasil.
3. **Pilih model sesuai jenis tugas.**
   - Open-ended (riset, analisis kompleks, agent panjang): model yang lebih mampu. Mulai dari Opus 5.5; pindah ke Fable 5.2 hanya kalau Opus di `xhigh`/`max` masih kurang.
   - Rutin dan terbatas (meringkas dokumen, menulis email, mengambil data dari laporan): model yang lebih murah sudah cukup, jadi tidak membayar kemampuan yang tidak terpakai.
   - Subagent: tugasnya sempit, jadi cukup Haiku 5.5 atau effort `low`.
4. **Pilih titik awal.**
   - *Efficiency-first*: mulai dari Haiku 5.5, naik hanya kalau ada kekurangan kemampuan. Cocok untuk prototipe, latensi ketat, dan biaya ketat. Ini pilihan repo ini (`MODEL=claude-haiku-5-5`).
   - *Capability-first*: mulai dari Opus 5.5, lalu hemat dengan menurunkan effort atau turun model.
5. **Manfaatkan caching.** Model tidak mengingat apa pun antar-request, jadi seluruh percakapan diproses ulang setiap kali. Cache read biasanya 0.1× harga input (0.05× di Opus 5.5 dan Sonnet 5.5, 0.025× di Fable 5.1/5.2). Di Haiku 5.5 cache read hanya $0.01 per 1M token.
6. **Buat eval sebelum ganti model.** Uji dengan prompt dan data sendiri, bandingkan akurasi, kualitas, dan edge case, lalu timbang terhadap biaya. Menurut dokumentasi, ini langkah paling penting.
7. **Kombinasi model** bisa menekan biaya: model murah mengerjakan sebagian besar token dan meminta bantuan model kuat untuk keputusan sulit, atau orchestrator membagi kerja ke worker yang lebih murah.

Catatan: di Claude app (bukan API), admin organisasi bisa mengatur *model entitlements* (model yang boleh dipilih), *effort caps* (effort tertinggi per model), dan *defaults* (model dan effort awal percakapan baru).

## 4. Eksperimen: efek effort di Haiku 5.5

Tujuan: melihat sendiri bagaimana effort mengubah jumlah token dan kemunculan thinking.

1. Siapkan dua prompt: satu sederhana (misalnya pertanyaan fakta singkat) dan satu yang perlu penalaran (misalnya soal logika kecil). Di prompt sederhana, model bisa melewatkan thinking di level apa pun.
2. Kirim tiap prompt dengan `output_config={"effort": "low"}` lalu `{"effort": "high"}`. Naikkan `max_tokens` (misalnya 2000) supaya jawaban tidak terpotong.
3. Untuk setiap run, catat:
   - `response.usage.output_tokens`
   - jenis blok di `response.content` (ada `thinking` atau tidak?)
   - `response.stop_reason`
4. Bonus: coba `thinking={"type": "disabled"}` di effort `high`, lalu di `xhigh`. Yang kedua seharusnya error 400.

| Prompt | Effort | `output_tokens` | Ada blok `thinking`? | `stop_reason` |
|---|---|---|---|---|
| Sederhana | low | | | |
| Sederhana | high | | | |
| Penalaran | low | | | |
| Penalaran | high | | | |

Kesimpulan saya:

## Sumber (dicek 2026-12-08)

- Memilih model: platform.claude.com/docs/en/about-claude/models/choosing-a-model
- Daftar model: platform.claude.com/docs/en/models/overview
- Harga: platform.claude.com/docs/en/about-claude/pricing
- Thinking: platform.claude.com/docs/en/build-with-claude/thinking
- Adaptive thinking: platform.claude.com/docs/en/build-with-claude/adaptive-thinking
- Effort: platform.claude.com/docs/en/build-with-claude/effort
- Video "Which Claude model should you use?" (channel Claude): youtube.com/watch?v=71-8fJIGi34. Konsepnya dipakai di best practice di atas; angka harga dan nama model sudah diperbarui sesuai dokumentasi.
