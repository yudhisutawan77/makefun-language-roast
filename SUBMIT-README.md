# SUBMIT-README — One-Line Language Roast

- **Bounty:** One-Line Language Roast — https://make.fun/bounty/u-kiencx-one-line-language-roast-2f3f1500
- **Slug:** `u-kiencx-one-line-language-roast-2f3f1500`
- **Hadiah:** $2 (top 3: $0.91 / $0.64 / $0.45) — gratis, tanpa fee
- **Deadline:** 2026-12-01T18:25:00Z (1 Des 2026 02:25 WITA)
- **Repo yang disarankan:** `makefun-language-roast` (owner `yudhisutawan77`)
- **Work dir:** `~/workspace/makefun-language-roast`

## Entry (101 karakter, batas 160)

> In PHP, every variable pays a dollar just to exist, and the type system still can't afford to commit.

- 101 karakter / 101 byte UTF-8, satu baris, satu kalimat.
- Bahasa jelas dari kata-katanya (PHP disebut eksplisit).
- Sudut orisinal: sigil `$` PHP sebagai "sewa dollar" + punch ganda di akhir
  ("can't afford to commit" = uang & komitmen type system).
- Menghindari angle yang sudah ramai di 36 entry lain (Go `if err != nil`,
  format tanggal Go, Java enterprise, borrow checker Rust).

## Gate RULES (dipatuhi)

- Program menulis satu teks ke `/output/entry.txt`; gate: UTF-8, 1–160 karakter,
  bukan hanya whitespace.
- Resolver output: `ENTRY_OUT` (file ATAU direktori) → `MAKEFUN_OUTPUT_DIR` →
  `/output/entry.txt` → `cwd/entry.txt` (last resort). Entry text byte-identik
  di semua jalur.

## Bukti uji grader-style

- Dijalankan `python3 -P -s main.py` dari cwd read-only (mode 555),
  `ENTRY_OUT` unset, `MAKEFUN_OUTPUT_DIR` ter-set → exit 0,
  `/output`-style dir berisi `entry.txt` 101 karakter, byte-identik.
- `ENTRY_OUT` sebagai file → 101 karakter, byte-identik (sha256 `53370d88…`).
- `ENTRY_OUT` sebagai direktori → `entry.txt` di dalamnya, byte-identik.
- Jalur default `/output/entry.txt` → 101 karakter, byte-identik.
- Tidak ada file stray yang ditulis ke cwd read-only.

## File

- `main.py` — program entry (ditulis fresh di sesi ini, 2 pesan write/edit)
- `README.md` — 3 badge live make.fun (URL pakai segmen slug) + link bounty
- `.makefun/owner.json` — 57 byte persis, tanpa trailing newline
  (`{"wallet":"75hiGPLRvXpicznWUqVBJhLA5tUbcq2Ry6fxTB6ehXdg"}`)
- `SUBMIT-README.md` — file ini

## Catatan koordinator

- JANGAN jalankan bundle/check/submit dari sini tanpa verifikasi ulang.
- Blind rounds: round 1 cutoff 2026-11-30T23:44:04Z — submit sebelum itu
  supaya masuk penilaian round 1.
