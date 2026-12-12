# Duel Sheet — BTC Tomorrow (PROVISIONAL)

**Bounty:** `u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76` — $2, 10 tempat.
**Mode:** BLIND (blindRounds non-null, board hidden) → duel ini PROVISIONAL (live-vs-blind-duel-mastery §4.4).
**Juri proxy:** Codex CLI (model default akun ChatGPT — `gpt-6-astra` DITOLAK server: "model not supported when using Codex with a ChatGPT account"; dipakai model default tanpa flag `-m`), effort medium, sandbox read-only, brief juri verbatim dari RULES-full.txt, format margin house (0,5 + margin/10 per call; skor game = mean dua arah).
**Panel:** 6 varian round-robin dua arah (15 pasang × 2 = 30 call) + tiap varian vs 3 anchor buatan sendiri dua arah (36 call). Total 66 call, semua berverdict (0 missing; tiap pasang dua arah dimenangkan varian yang sama — tidak ada bias label).
**Raw output Codex:** `duel-roundrobin-codex.txt`, `duel-anchors-codex.txt`. Anchor (buatan sendiri, bukan salinan): A-W tanpa harga/katalis ("Bitcoin will go up tomorrow because the market looks strong…"), A-M harga + katalis generik ("positive market sentiment"), A-S kuat (CPI + jam rilis 8:30 ET + squeeze + level $51,078).
**Gerbang:** pre-test PASS semua varian (pretest.md) + skor duel tertinggi. Bar 0,60 diterapkan sebagai bar provisional (bukan bar live-vs-top-3 — tidak ada top-3 live di mode blind).

## Round-robin (skor game per varian = mean 5 game)

| Varian | vs B1 | vs B2 | vs B3 | vs B4 | vs B5 | vs B6 | RR mean |
|---|---|---|---|---|---|---|---|
| B1 $50.400 CPI bid (95 kar) | — | 0,70 | 0,30 | 0,70 | 0,50 | 0,30 | **0,50** |
| B2 $50.900 Fed hike (88 kar) | 0,30 | — | 0,30 | 0,70 | 0,30 | 0,20 | **0,36** |
| B3 $49.600 hold (112 kar) | 0,70 | 0,70 | — | 0,70 | 0,70 | 0,30 | **0,62** |
| B4 $48.900 profit-taking (78 kar) | 0,30 | 0,30 | 0,30 | — | 0,40 | 0,20 | **0,30** |
| B5 $50.000 expiry pin (97 kar) | 0,50 | 0,70 | 0,30 | 0,60 | — | 0,30 | **0,48** |
| B6 $51.600 CPI squeeze (110 kar) | 0,70 | 0,80 | 0,70 | 0,80 | 0,70 | — | **0,74** |

Catatan: satu-satunya game seri adalah B1 vs B5 (0,50–0,50, margin 1,1). B6 memenangi SEMUA game RR, dua di antaranya margin 3 (vs B2, vs B4).

## Anchors (skor game per varian = mean 3 game)

| Varian | vs A-W (lemah) | vs A-M (sedang) | vs A-S (kuat) | Anchor mean |
|---|---|---|---|---|
| B1 | 1,00 (5,5) | 0,90 (4,4) | 0,30 (2,2) | **0,73** |
| B2 | 1,00 | 0,90 | 0,20 (3,3) | **0,70** |
| B3 | 1,00 | 0,70 (2,2) | 0,30 (2,2) | **0,67** |
| B4 | 1,00 | 0,70 | 0,20 (3,3) | **0,63** |
| B5 | 0,90 (4,4) | 0,80 (3,3) | 0,20 (3,3) | **0,63** |
| B6 | 1,00 | 0,90 | 0,30 (2,2) | **0,73** |

Semua varian menghancurkan A-W dan mengalahkan A-M. Anchor kuat A-S mengalahkan SEMUA varian (0,70–0,80 untuk A-S) — sinyal jujur: call CPI + jam rilis + squeeze + level $51,078 yang lebih padat masih bisa mengalahkan B6; B6 kalah dari A-S dengan margin 2 (paling tipis bersama B1/B3).

## Skor gabungan (8 game: 5 RR + 3 anchor, bobot sama)

| Varian | RR (5) | Anchor (3) | **Total (8)** | Pre-test | Putusan |
|---|---|---|---|---|---|
| B1 | 2,50 | 2,20 | **0,59** | PASS 10/10 | TOLAK (di bawah 0,60) |
| B2 | 1,80 | 2,10 | **0,49** | PASS 10/10 | TOLAK |
| **B3** | 3,10 | 2,00 | **0,64** | PASS 9/10 | Cadangan |
| B4 | 1,50 | 1,90 | **0,43** | PASS 10/10 | TOLAK |
| B5 | 2,40 | 1,90 | **0,54** | PASS 9/10 | TOLAK |
| **B6** | 3,70 | 2,20 | **0,74** | PASS 10/10 | **PEMENANG** |

## Keputusan: GERBANG LOLOS (PROVISIONAL) — SUBMIT B6

- B6 unggul jelas: RR 0,74 (tertinggi), gabungan 0,74, menang head-to-head vs semua varian (vs B3 0,70; vs B1 0,70; vs B2 0,80; vs B4 0,80; vs B5 0,70). Alasan juri yang berulang: "CPI surprise + defined breakout level + clear bullish direction".
- Teks pemenang B6 (110 karakter, 110 byte, satu kalimat):
> "Bitcoin closes Friday at $51,600 as a cooler-than-expected CPI print squeezes shorts through the $51,078 high."
- Judul submit: "Friday $51,600 — CPI squeeze" (angka dari entri sendiri).
- B3 (0,64) cadangan bila B6 gagal QA/build. B1 (0,59) ditolak — di bawah bar 0,60 meski pre-test 10/10.

## Peringatan CPI (baca sebelum submit)

- B6 bertumpu pada CPI "cooler-than-expected". CPI Nov AKTUAL dirilis 10 Des 08:30 ET (13:30 UTC) — SETELAH run ini. Bila hasil aktual jauh dari ekspektasi (-0,1% m/m, 3,7% y/y), tezis B6 melemah di dunia nyata (juri menilai TEKS, bukan outcome — tapi parent/builder WAJIB cek hasil aktual + harga live ulang sebelum submit; bila CPI panas, pertimbangkan B3 sebagai pengganti — B3 juga menyebut CPI cooler, jadi bila CPI panas, laporkan ke parent untuk keputusan; JANGAN ubah angka varian tanpa duel ulang).
- Level lapangan yang dihindari (sudah dipakai): $49.850, $51.400, $52.480, $48.640, $94.850. Level B6 $51.600 berbeda dari semuanya.

## Batas kejujuran

- Skor 0,74 adalah simulasi oleh penulis varian yang sama dengan juri proxy (Codex, model default) — BUKAN pengukuran juri asli (model tidak dipublikasikan). Juri asli bisa tidak setuju.
- Tidak ada entri field di panel (teks field hidden) — anchor buatan sendiri menggantikan field. Hasil ini memilih varian terbaik DI ANTARA varian kita, bukan membuktikan kemenangan atas field.
- Pelajaran dari anchor: A-S mengalahkan semua varian — versi B6 yang lebih kuat (tambah jam rilis "8:30 a.m. ET") mungkin mengalahkan A-S, tapi akan menambah ~20 karakter dan mengubah teks yang sudah diduel; TIDAK diubah tanpa duel ulang (blind-round slot tersedia untuk revisi sebelum ronde blind ke-2 cutoff 12 Des 00:20 UTC bila parent menghendaki).

## R3 (12 Des 2026) — B1 terkoreksi menggantikan B6

- B6 live (R1 rank 818/2.812) tesisnya terbalik dari fakta (CPI lengket + Fed hike, BTC ~$47,000, bukan $51,600). R2 terlewat tanpa submit (kegagalan eksekusi).
- Entri R3 (98 karakter): "Bitcoin closes Sunday at $46,400 as the Fed-hike aftershock breaks below the $46,831 December low."
- Koreksi: alasan "options support $46,000" BATAL; support valid low 9 Des $46,831 (low 5 Des $40,833). Angka $46,400 tetap.
- Duel protokol darurat (2 urutan × kontrol panjang + rubrik YA/TIDAK + self-consistency 3×; bar 0,60): Codex 0,95 (6/6 verdict, margin 4–5, tanpa bias urutan) + panel kedua 0,80 → gabungan 0,875 ≥ 0,60, LOLOS.
- Re-anchor sebelum submit (12 Des ~08:20 WIB): BTC live $47,249.84 — praktis sama dengan $47,226 saat duel, tidak ada gerakan besar; entri dipakai apa adanya.
- Kejujuran: proxy TIDAK terkalibrasi (S-1 Spearman 0,639 < 0,7) — duel provisional, bukan jaminan juri asli setuju.
- Judul submit R3: "Sunday $46,400 — Fed-hike aftershock".
