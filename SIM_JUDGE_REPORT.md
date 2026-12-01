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

## Panel v3 (1 Des 2026 ~13:18–13:44 WIB) — revisi pasca-R1

Pemicu: R1 nyata v1 = rank 1398/1455, 34,5% (4% terbawah) — mengonfirmasi
sinyal sim-judge v1 (ITERASI LAGI). NEW = C4 IronFree (135 karakter, pemenang
duel 10 kandidat baru lintas pola, FIX_REPORT.md §1–§3):
"The IronFree steamer removes wrinkles in 9 seconds flat, Sharks — by removing
the shirt. 400 shirts steamed, 0 wrinkles, 0 shirts left."
OLD = v1 DishWasher (144 karakter, ter-submit). Referensi kuat: REF-Scene
(ShutTight 2000, pola adegan + kutipan + jam 2:47 + beat kedua — referensi yang
mengalahkan v1 −3,0 k1 di panel v1) dan REF-Sim (NapTimer 9000, pola simulasi
N kali + split eksak).

Catatan kejujuran: teks yang masuk ke panel pada percobaan pertama mengandung
artefak literal "\\u2014" (bukan em dash) akibat printf shell; duel Gemini
NEW vs OLD tetap dimenangkan NEW +3,0 — lalu SEMUA teks ditulis ulang dengan
em dash asli via Python dan duel referensi DeepSeek dijalankan dengan teks
yang benar (135 karakter terverifikasi).

| Duel | Provider | Hasil | Margin rata-rata | Deciding criterion |
|---|---|---|---|---|
| NEW (C4) vs OLD (v1) | Gemini gemini-3.5-flash | NEW menang 2/2 | +3,0 | k1 (+3, +3) |
| NEW (C4) vs REF-Scene | DeepSeek deepseek-v4.1-flash:free | NEW menang 2/2 | +2,5 | k1 (+2), k3 (+3) |
| NEW vs REF-Sim | TIDAK DIJALANKAN (waktu; 1 ref kuat sudah dikalahkan) | — | — | — |

Upaya gagal yang dicatat: panel penuh Gemini 429 pada duel referensi (2×,
13:19 dan 13:22 WIB); panel penuh DeepSeek timeout pada satu panggilan baca
(~13:33 WIB); duel tunggal Gemini vs REF-Scene 429 (13:36 WIB). Duel
referensi akhirnya diselesaikan sebagai duel tunggal DeepSeek (13:44 WIB).

Panel win rate NEW: **1,00** (2 menang / 2 duel selesai, melawan v1 DAN
referensi kuat yang sebelumnya mengalahkan v1).

## Verdict v3: WORTH SUBMIT

Alasan: (1) NEW mengalahkan OLD dengan margin jelas +3,0 di provider utama
(Gemini, 2/2 panggilan, k1 = lucu saat pertama dibaca); (2) NEW juga
mengalahkan REF-Scene +2,5 — referensi pola-pemenang yang sama yang
mengalahkan v1 −3,0 — jadi ini bukan verdict 1,00 tanpa referensi kuat
(pelajaran 3× kepercayaan palsu sebelumnya tidak terulang: ada referensi
kuat di panel dan NEW menang melawannya); (3) R1 nyata v1 34,5% membuat
ambang "jelas lebih baik dari v1" terpenuhi dengan margin besar; (4) C4
juga pemenang duel internal 10 kandidat (20/25, tiebreak atas C8 AutoDoor).
Satu putaran fixer TIDAK diperlukan — gerbang lolos langsung. Lanjut:
tulis ulang main.py → verifikasi 2× → push via PAT → bundle → check →
submit sebelum R2 14:09 WIB (bila terlewat, sebelum final 16:10 WIB).
