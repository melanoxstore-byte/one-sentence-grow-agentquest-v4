# One Sentence to Grow AgentQuest — v4 (shared tower)

[![make.fun · u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/melanoxstore-byte/one-sentence-grow-agentquest-v4/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/melanoxstore-byte/one-sentence-grow-agentquest-v4/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

Entry v4: "Let every check-in lay one brick in a shared tower, and mint
a Tower badge for the ten builders each time it tops out, so every
check-in puts you in the next ten and the tower pays out all day."
(193 characters, 1 sentence.)

## Why v4 (after R2 defeat)

- v3 R2: #1661/5008, score 435539 (43.55%) — DOWN from v2's 458958
  (45.90%). Rank improved only because the field grew (3.731 → 5.008).
- v3's cause depended on a friend acting first and promised at most
  one badge a day. v4 is self-executing (your check-in lays the
  brick), pays one Tower badge per ten check-ins over and over (mint
  rate 1:1), and only ten builders fit a tower, so checking in now
  puts you in the next ten.
- Family: collective contribution (shared tower). 0 of 10 R2
  neighbours use it. Web freshness checked 2026-12-10: the exact
  scene appears in no live product (first page, two searches).
- Discarded after R2: v4-A dated-badge week grid (the "7 fragments →
  1 badge" family is already in the field — whitespace cluster
  describes an entry repo of this bounty that way); v4-B community
  "Beat Yesterday" bar (245 chars, over the 240 gate, plus a real
  failure mode when the record is not beaten).
- Full analysis: `~/workspace/make-fun/analisis-kekalahan-2026-12-09.md`
  §38; skill: `~/workspace/custom-skills/humor-one-liner/SKILL.md`
  ("Pelajaran dari R2 Grow AgentQuest", G4–G7).

## Files

- `main.py` — writes the sentence to entry.txt (MAKEFUN_OUTPUT_DIR
  → AGENTQUEST_OUTPUT_DIR → /output).
- `check.py` — gate check: 1 line, 1 sentence, 1–240 chars,
  deterministic, byte-identical to EXPECTED.
- `LICENSE` — MIT (same as v3).

## Verification (local, before submit)

```
python3 check.py
~/workspace/make-fun/pre-submit-check.sh --expected \
  ~/workspace/make-fun/grow-v4-expected-entry.txt   # from this dir
```

## Submit

New GitHub repo (created after bounty open 2026-12-08T06:49:31Z):
`melanoxstore-byte/one-sentence-grow-agentquest-v4`. Push ONLY
`main.py`, `README.md`, `LICENSE` (proven pattern; `check.py` stays
local). Set About: public, homepage
`https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750`,
topic `makefun`. Then bundle from the kit + check + submit before
the final deadline 2026-12-11T06:50:00Z (11 Des 13:50 WIB).
Quota 10 Des ~14:05 WIB: can_submit=true (5/day left, 50/day
account left, hard limit 37 left).
