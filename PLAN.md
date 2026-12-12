# PLAN — BTC Tomorrow (builder fresh)

**Bounty:** BTC Tomorrow: The Sharpest One-Line Call — $2, 10 tempat, tanpa fee.
**Kit:** `~/workspace/makefun/btc-tomorrow-kit/` (kit.json terverifikasi 8/8, bundle_sha256 API 96074bc3…).
**Build dir:** `~/workspace/makefun/btc-tomorrow-build/` (SPEC.md, variants.json, pretest.md, duel sheet).
**Repo baru (cek 404 dulu):** `btc-tomorrow-call` (pilihan 1; fallback `btc-friday-close-call`). JANGAN sentuh repo lain.
**Judul submit:** dari varian pemenang di duel sheet (lihat `duel-sheet.md` — WAJIB dibaca sebelum build).
**Deadline entri:** 13 Des 2026 00:00 UTC. **ronde blind ke-1 cutoff:** 11 Des 00:40 UTC — submit SEBELUM itu agar dinilai ronde 1.

## Peringatan harga (PENTING — baca sebelum build)

- Harga live diverifikasi perencana 10 Des ~08:10 WIB: CoinGecko $49.688 (+4,82% 24j), Kraken $49.733, range 24j $46.800–$51.078, max $50.894.
- CPI Nov dirilis 10 Des 08:30 ET (13:30 UTC) — SETELAH submit kita (bila submit pagi). Bila builder bekerja SETELAH 13:30 UTC, CEK HASIL CPI AKTUAL + HARGA LIVE ULANG: bila CPI jauh dari ekspektasi (-0,1% m/m, 3,7% y/y), varian CPI (B1/B6) tetap valid sebagai teks (juri menilai teks, bukan outcome) — TAPI laporkan hasil aktual di handoff parent agar parent bisa memilih varian yang tezisnya masih koheren. JANGAN ubah angka varian tanpa duel ulang.
- Level terlarang (sudah dipakai lapangan): $49.850, $51.400, $52.480, $48.640, $94.850.

## Build (main.py, stdlib saja, deterministik)

- main.py menulis SATU kalimat (varian pemenang, persis dari `variants.json`, tanpa newline akhir) ke `$OUTPUT_DIR/entry.txt`. MINIMAL 2 langkah tulis (thinking_revised).
- README.md dari readme_template requirements segar (3 badge make.fun, referral_code dari requirements), LICENSE MIT, `.makefun/owner.json` wallet `32jXGvBUC87f7AxEXH93ao1bt6WqXZ1fBz99tVmrsshx`.
- test_main.py: 5 tes (gate ≤160 kar; SATU kalimat; ada harga $; ada katalis terverifikasi; tanpa hedge/filler). Hijau + main.py 2× byte-identik + frozen_scorer.py PASS 0 WARN + claim_check "No claims".
- SPEC.md + PLAN.md + FROZEN_SCORER.md + duel sheet + variants.json ikut di-commit.

## Frozen scorer (frozen_scorer.py)

Gate + cek mekanis: panjang 1–160; satu kalimat (penghitung sadar-desimal); ada harga `\$\d[\d,]*` dalam 46.000–53.000; ada katalis terverifikasi (CPI|Fed|options expiry|51,078|50,894|49,000); kata hedge terlarang: maybe/could/might/if/or; filler terlarang: "I think"/"In my opinion". PASS = semua cek lolos, 0 WARN.

## QA (skill `qa` + Codex)

- Setelah build selesai, QA Codex atas diff (codex login aktif; `--skip-git-repo-check` diizinkan tugas ini).
- QA lokal 2x: jalankan main.py 2x, bandingkan sha256 output.

## Handoff ke parent (submit)

- Sama seperti Donut: repo GitHub + push + About + baca-balik → bundle berversi → kit check ok:true → kuota segar → submit SEBELUM ronde blind ke-1 cutoff 11 Des 00:40 UTC → poll → klaim mode 600 + Drive (nilai TIDAK di laporan/chat/memory).
- Footer §0.5 verbatim.
