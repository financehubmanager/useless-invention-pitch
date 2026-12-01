# SIM_JUDGE_REPORT — The Useless Invention Pitch Tank

Bounty: `u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7`
Slug panel: sama. Provider: Gemini gemini-3.5-flash (default) → fallback DeepSeek
(deepseek/deepseek-v4.1-flash:free via Sandbase). Kalibrasi TIDAK mentransfer antar
provider — DeepSeek di sini hanya opini kedua/cadangan, bukan pengganti verdict Gemini.
Referensi: `sim-judge/references/pitch-tank-sim.json` (173 karakter, pola simulasi N
kali + split eksak + twist mengalahkan diri) dan `pitch-tank-scene.json` (200 karakter,
pola adegan + kutipan + jam 2:47 a.m. + beat kedua). Keduanya ditulis sendiri dari pola
pemenang bounty teks — bukan entry orang lain, hanya untuk panel.

Kriteria juri (RULES.txt, berurut): k1 = pitch penemuan tak berguna bernama, pekerjaan
biasa yang dilakukan lebih buruk dari tidak ada; k2 = lelucon mendarat saat pertama
dibaca (twist/swerve/deadpan, bukan pun); k3 = absurditas spesifik dan ditindaklanjuti;
k4 = rapat, tutup pada beat terkuat; k5 = terdengar diucapkan ke investor.

## Panel v1 (1 Des 2026 ~10:26–10:37 WIB)

NEW (v1, pemenang builder, 144 karakter):
"At 8:15 my wife said 'the DishWasher 3000 washed one plate in 6 hours' — I said
'yes, but it washed it thoroughly,' and she left with the plate."
OLD (runner-up builder, AlarmSnoozer, 139 karakter):
"At 7:42 this morning my AlarmSnoozer 2.0 whispered 'five more minutes' to my boss,
who replied 'you're fired' — it works perfectly, Sharks."

Upaya panel penuh (`panel`): Gemini 429 tiga kali (10:26, 10:28, 10:32 WIB); panel
DeepSeek timeout dua kali (10:29, 10:31 WIB). Panel dijalankan sebagai duel-duel
tunggal DeepSeek (2 panggilan per duel) agar tiap duel bisa selesai:

| Duel (DeepSeek) | Hasil | Margin rata-rata | Deciding criterion |
|---|---|---|---|
| NEW vs OLD (AlarmSnoozer) | B (OLD) menang 2/2 | −2,5 | k1 (+3, +2) |
| NEW vs REF-Sim | TIMEOUT — tanpa hasil | — | — |
| NEW vs REF-Scene | B (REF) menang 2/2 | −3,0 | k1 (+3, +3) |

Panel win rate NEW: **0,00** (0 menang / 2 duel selesai).

## Verdict v1: ITERASI LAGI

Sinyal konsisten di keempat panggilan: k1. AlarmSnoozer menang di k1 karena snoozer itu
secara LANGSUNG membuat pekerjaan biasanya (membangunkan untuk kerja) lebih buruk dari
ketiadaan ("you're fired"); payoff DishWasher ("she left with the plate") berbelok ke
pernikahan, bukan ke ketidakbergunaan penemuannya; "DishWasher 3000" juga terbaca seperti
alat sungguhan. REF-Scene menang di k1 dengan alasan sejalan (adegan + kutipan + beat
kedua yang membingkai ulang penemuannya sendiri).

Tindakan: 1 putaran fixer (brief = alasan sim-judge di atas) → sim ulang SEKALI.
Bila sim ulang masih ITERASI LAGI, submit versi terbaik yang sudah LAYAK SUBMIT menurut
tester (v1) — gerbang tidak boleh membunuh entry layak submit.

## Sim ulang v2 (1 Des 2026 ~10:44–10:49 WIB, DeepSeek)

NEW v2 (161 karakter):
"At 7:42 my AlarmSnoozer 2.0 whispered 'five more minutes' to my boss, who
replied 'you're fired' — after snoozing 9 alarms, Sharks, it has never missed
a firing."
OLD v1 (144 karakter): DishWasher (lihat atas).

| Duel (DeepSeek) | Hasil | Margin rata-rata | Deciding criterion |
|---|---|---|---|
| v2 vs v1 | B (v1) menang 2/2 | −1,5 | k1 (+2, +1) |
| v2 vs REF-Sim | TIDAK SELESAI (proses dihentikan saat duel berjalan) | — | — |
| v2 vs REF-Scene | TIDAK DIJALANKAN | — | — |

Panel win rate v2: 0,00 (0 menang / 1 duel selesai).

## Verdict sim ulang: masih ITERASI LAGI — TAPI gerbang tidak membunuh entry layak submit

v2 kalah dari v1 pada proxy yang sama yang sebelumnya menilai v1 kalah dari
AlarmSnoozer asli — sinyal proxy DeepSeek di sini tidak konsisten (v1 < c,
lalu c2-v2 < v1, semuanya diputuskan di k1). Satu putaran fixer sudah dipakai
(maksimum). Sesuai aturan gerbang: submit versi terbaik yang sudah LAYAK
SUBMIT menurut tester, yaitu **v1 (DishWasher, 144 karakter)** — main.py
dikembalikan ke v1 dan v1-lah yang di-submit. v2 tetap terdokumentasi di
FIX_REPORT.md dan di git history (commit 97b36e8).
