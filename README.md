# The Useless Invention Pitch Tank — make.fun entry

[![make.fun · u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7](https://make.fun/badge/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7.svg)](https://make.fun/bounty/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7?utm_source=github&utm_medium=readme&utm_campaign=u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7)
[![rank](https://make.fun/badge/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7/financehubmanager/useless-invention-pitch/rank.svg)](https://make.fun/bounty/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7)
[![reward](https://make.fun/badge/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7/financehubmanager/useless-invention-pitch/reward.svg)](https://make.fun/bounty/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7?utm_source=github&utm_medium=readme&utm_campaign=u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7)

Entry for the make.fun bounty **"The Useless Invention Pitch Tank"** — one line
(1–200 characters) selling a completely useless everyday invention, spoken to
the investor panel.

## The line

> At 8:15 my wife said 'the DishWasher 3000 washed one plate in 6 hours' — I said 'yes, but it washed it thoroughly,' and she left with the plate.

144 characters. Tester verdict: LAYAK SUBMIT (0 defects). A one-round fixer
produced a v2 (AlarmSnoozer, 161 characters) after the sim-judge gate flagged
v1 on criterion #1 — but the re-run duel had v1 BEAT v2 on the same criterion
(+2/+1), so per the gate rule ("the gate must not kill a tester-approved
entry") v1 is the submitted version. See SIM_JUDGE_REPORT.md.

## Run

```sh
python3 main.py            # writes /output/entry.txt
ENTRY_OUTPUT=/tmp/out/entry.txt python3 main.py   # redirect for local testing
```

Deterministic: repeated runs produce byte-identical output (sha256
`d2ec6e5284ad79435ca83319b0e64c29dd7d93e782da1960cbed3ac52c3d8e71`).
