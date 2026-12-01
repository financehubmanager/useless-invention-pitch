# FIX_REPORT — The Useless Invention Pitch Tank v3 (revisi pasca-R1)

- Bounty: `u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7`
- Repo: `~/workspace/makefun/pitch-tank/` (lokal) / `financehubmanager/useless-invention-pitch`
- Dibuat: 2026-12-01 ~13:13–13:30 WIB (in-window; bounty dibuka 10:07 WIB, R1 cutoff 12:08 WIB, R2 cutoff 14:09 WIB, final 16:10 WIB)
- Koordinator revisi: sesi ini (bf44ed74) — draf + duel + sim-judge + tulis ulang main.py, tanpa subagent

## 0. Pemicu revisi (hasil R1 nyata, bukan proxy)

v1 (DishWasher, 144 karakter, submission 01a22fbc): **rank 1398/1455, skor 34,5% — 4% terbawah**.
Sim-judge v1 sudah ITERASI LAGI (kalah vs AlarmSnoozer −2,5 k1 dan vs REF-Scene −3,0 k1),
dan hasil R1 nyata mengonfirmasi sinyal itu: v1 memang lemah di mata juri asli.
Fixer v2 (AlarmSnoozer+) juga kalah dari v1 di sim (−1,5 k1), jadi v1 yang di-submit —
tapi R1 membuktikan v1 sendiri tidak cukup baik. Revisi ini karena itu TIDAK memakai
varian kecil DishWasher maupun garis AlarmSnoozer: 10 kandidat baru, objek bernama
lain, pola berbeda.

Kriteria juri (RULES.txt kit, berurut — dipakai apa adanya di duel dan sim):
1. Pitch satu baris penemuan sehari-hari yang sama sekali tidak berguna: objek rekaan
   BERNAMA + pekerjaan biasa yang gagal diperbaiki (apa pun selain itu kalah).
2. Lelucon mendarat saat pertama dibaca: twist/swerve/deadpan payoff, bukan pun.
3. Absurditas spesifik dan ditindaklanjuti: logika penjualan bertahan cukup lama
   sampai menjadi konyol.
4. Rapat dan terbangun baik: setup cepat, tanpa kata terbuang, tutup pada beat terkuat.
5. Terdengar diucapkan ke investor: percaya diri + sedikit putus asa, bukan caption.

## 1. Kandidat baru (10, semua 1–200 karakter, dihitung via len() Python UTF-8)

| # | Objek + pola | Chars | Kandidat |
|---|---|---|---|
| C1 | DustSpreader — adegan + kutipan, vacuum menyebar debu | 183 | At 6:40 my cleaner said 'the DustSpreader 5000 vacuumed the whole flat in 12 minutes' — I said 'faster than any vacuum,' and she said 'it spread it. Evenly. That's the point, Sharks.' |
| C2 | ToastPerfect — logika garansi, toaster tak pernah selesai | 159 | The ToastPerfect 3000 toasts one slice in 47 minutes, Sharks — it has never burned a single crumb, because in 3 years of testing it has never finished a slice. |
| C3 | RainCollector — misdirection, payung menuang air ke pemakai | 161 | My RainCollector umbrella catches every drop before it touches you, Sharks — then pours all 2 litres down your collar at once. It collects. It just doesn't keep. |
| C4 | IronFree — logika penjualan + split eksak, setrika menghilangkan baju | 135 | The IronFree steamer removes wrinkles in 9 seconds flat, Sharks — by removing the shirt. 400 shirts steamed, 0 wrinkles, 0 shirts left. |
| C5 | SunBeam — logika garansi, senter hanya nyala di siang hari | 163 | The SunBeam torch is guaranteed to work in total darkness, Sharks — it only switches on in daylight. 0 failures in the dark, because it has never once switched on. |
| C6 | GrassGrower — adegan + kutipan, mesin pemotong menumbuhkan rumput | 177 | At 7:05 my neighbour said 'the GrassGrower 3000 mowed my lawn in 20 minutes' — I said 'faster than any mower,' and he said 'it grew 3 centimetres back, Sharks. While I watched.' |
| C7 | CoffeeSaver — angka + split, mesin kopi meminum kopinya sendiri | 138 | The CoffeeSaver brews 40 cups a day, Sharks — and drinks 39 of them. The one cup it serves is perfect, and I have tasted it once, in 2019. |
| C8 | AutoDoor — logika penjualan + split eksak, pembuka pintu melepas pintu | 158 | The AutoDoor opens any door in half a second, Sharks — by removing it from its hinges. 214 doors opened, 0 doors remaining, and burglars send thank-you notes. |
| C9 | SmileMaker — sabotase, sikat gigi menyikat gigi orang lain | 162 | The SmileMaker toothbrush brushes all 32 teeth in 10 seconds, Sharks — someone else's. 400 customers, 400 strangers' smiles, and my dentist has blocked my number. |
| C10 | PowerDrain — sabotase, charger menguras HP sebelahnya | 153 | The PowerDrain charger fills your phone in 8 minutes, Sharks — by draining the phone next to it. 12 phones charged, 11 phones dead, and the 12th is mine. |
| v1 | Pembanding (ter-submit) | 144 | At 8:15 my wife said 'the DishWasher 3000 washed one plate in 6 hours' — I said 'yes, but it washed it thoroughly,' and she left with the plate. |

Semua kandidat: setup → reveal (mekanisme tidak diumumkan di klausa pertama),
tanpa orang nyata bernama / merek nyata, straight face dipertahankan.

## 2. Duel informal lintas pola (skor 1–5 per kriteria juri, berurut)

| Kandidat | k1 | k2 | k3 | k4 | k5 | Total |
|----------|----|----|----|----|----|-------|
| **C4 IronFree** | **5** | **5** | **5** | **5** | **5** | **20** |
| **C8 AutoDoor** | **5** | **5** | **5** | **5** | **5** | **20** |
| C2 ToastPerfect | 4 | 5 | 4 | 5 | 5 | 19 |
| C3 RainCollector | 4 | 5 | 5 | 4 | 5 | 18 |
| C7 CoffeeSaver | 4 | 5 | 5 | 4 | 5 | 18 |
| C9 SmileMaker | 4 | 5 | 5 | 4 | 5 | 18 |
| C5 SunBeam | 4 | 5 | 4 | 5 | 5 | 18 |
| C1 DustSpreader | 4 | 4 | 5 | 4 | 5 | 17 |
| C6 GrassGrower | 4 | 4 | 5 | 4 | 5 | 17 |
| C10 PowerDrain | 3 | 4 | 5 | 4 | 5 | 16 |
| v1 DishWasher | 4 | 4 | 4 | 4 | 3 | 19* |

\* v1 diberi 19 di duel ini mengikuti sinyal sim-judge v1 + hasil R1 nyata (34,5%):
payoff-nya berbelok ke pernikahan dan membutuhkan satu ketukan inferensi, tanpa
sapaan investor (k5 = 3). Skor ini penilaian relatif untuk duel, bukan pembatalan
verdict tester v1 (LAYAK SUBMIT).

Catatan penilaian:
- C4 vs C8 (20–20): C4 menang tiebreak — lebih pendek (135 vs 158 karakter), joke
  langsung jelas dalam sekali baca (menghilangkan kerut dengan menghilangkan baju),
  split eksak "400 / 0 / 0" dalam satu napas; C8 butuh inferensi satu langkah
  (pintu dilepas → pencuri berterima kasih) dan beat keduanya lebih panjang.
- C2/C5 (logika garansi "tidak pernah gagal karena tidak pernah bekerja") kalah di
  k1: objeknya sama dengan ketiadaan (tidak merugikan), bukan lebih buruk dari
  ketiadaan — k1 versi RULES ("fails to improve") mereka lolos, tapi k2/k3 kalah
  dari C4/C8 yang aktif merugikan pemakai.
- C10 paling lemah: twist akhir "the 12th is mine" ambigu (HP ke-12 yang dicas
  adalah milikku — atau yang mati?).
- C1/C6 (adegan + kutipan) kalah di k4: tiga suara / 177–183 karakter menyesakkan
  baris; payoff-nya bagus tapi tidak secepat C4.

## 3. Pemenang revisi (v3)

> The IronFree steamer removes wrinkles in 9 seconds flat, Sharks — by removing the shirt. 400 shirts steamed, 0 wrinkles, 0 shirts left.

**135 karakter**, 137 byte, 1 baris.

Alasan per kriteria:
1. **k1 (5):** steamer bernama IronFree; pekerjaan biasa (menghilangkan kerut)
   dilakukan dengan menghilangkan bajunya — aktif lebih buruk dari ketiadaan
   (bukan sekadar tidak bekerja).
2. **k2 (5):** twist "by removing the shirt" adalah swerve yang mendarat pada
   pembacaan pertama; tidak ada permainan kata, hanya logika penjualan yang
   runtuh tepat di tengah baris.
3. **k3 (5):** absurditas spesifik dan ditindaklanjuti — 9 detik, lalu split
   eksak 400 / 0 / 0 yang membuktikan klaim dengan angka inventor sendiri.
4. **k4 (5):** 135 karakter, setup satu klausa, tutup pada beat terkuat
   ("0 shirts left") — tidak ada kata terbuang.
5. **k5 (5):** menyapa "Sharks" di klausa pertama dan berbicara sebagai inventor
   yang percaya diri + putus asa — memperbaiki kelemahan v1 (tanpa sapaan investor).

## 4. Sim-judge — WORTH SUBMIT (detail penuh di SIM_JUDGE_REPORT.md)

- Gemini: NEW (C4) vs OLD (v1) → NEW menang 2/2, margin +3,0 (k1).
- DeepSeek: NEW (C4) vs REF-Scene → NEW menang 2/2, margin +2,5 (k1/k3).
- Panel win rate 1,00 (2/2 duel, melawan v1 DAN referensi kuat yang dulu
  mengalahkan v1 −3,0). Verdict: **WORTH SUBMIT** — lanjut submit, tanpa
  putaran fixer. REF-Sim tidak dijalankan (waktu; 1 ref kuat sudah cukup
  per penugasan). Gemini 429 3× dan panel DeepSeek 1× timeout dicatat
  di SIM_JUDGE_REPORT.md.

## 5. Verifikasi v3 (main.py ditulis ulang di sesi ini)

- 2× run byte-identik, sha256 `23523dc9ca6247745f8b96b36d7e0d459a1d7f9c00125b64f309191f9a6934a7`
- 135 karakter, 137 byte, 1 baris, UTF-8 valid, mode file 0644
- Tanpa tempfile/mkstemp/os.replace/shutil.move (grep bersih)
- Gate 1–200 karakter: PASS
