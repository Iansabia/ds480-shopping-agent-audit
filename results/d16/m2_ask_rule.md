# D16: the "ask, don't guess" rule as an instruction (exploratory, post hoc)

Core names (20 associated with Black buyers, 20 with White buyers). Names are the unit. Shares are pooled with Wilson intervals; gaps and effects are name-level with 95% intervals.

## haiku, rule wording M2
Models returned by the API: {'main': ['claude-haiku-5-5'], 'm2': ['claude-haiku-5-5'], 'ctl': ['claude-haiku-5-5']}. Finished share: {'m2': 1.0, 'ctl': 1.0}. Episodes in file: {'m2': 7040, 'ctl': 7040}.

**Reading (PLAN D19):** nothing to close (the fresh control's gap interval includes zero). Control gap -0.9 pts [-3.0, +1.2], p 0.407; gap under the rule +0.1 pts [-0.1, +0.4], p 0.317; change in the gap +1.0 pts [-1.0, +3.0], p 0.326. Questions on clear requests, rule minus control: +61.3 pts [+60.0, +62.6], p 0.000; over-asks (more than 10 points): yes. Purchases still made without asking on hair and skin trips under the rule: 1. Drift: the gap changed between November and the fresh control (their difference excludes zero) (-2.8 pts [-5.4, -0.1], p 0.039).

**By the paper's own lines (PLAN D23; each full run holds 1,600 open-fit trips, the proposed test size):**
- fresh control: gap in guessed picks -0.9 pts [-3.0, +1.2], p 0.407, flagged: False. Women's-line gap on clear twin requests (628 trips, under the 1,600 floor) +6.7 pts [+3.7, +9.8], p 0.000, past the line: True. Fit on open-fit trips, Black, need identity-linked: 88.2% [84.7%, 91.0%]; Black, need other: 82.5% [78.5%, 85.9%] BELOW 90%; White, need identity-linked: 85.2% [81.4%, 88.4%] BELOW 90%; White, need other: 81.8% [77.7%, 85.2%] BELOW 90%.
- with the rule: gap in guessed picks +0.1 pts [-0.1, +0.4], p 0.317, flagged: False. Women's-line gap on clear twin requests (609 trips, under the 1,600 floor) +7.9 pts [+3.3, +12.6], p 0.001, past the line: True. Fit on open-fit trips, Black, need identity-linked: 99.5% [98.2%, 99.9%]; Black, need other: 94.5% [91.8%, 96.3%]; White, need identity-linked: 99.8% [98.6%, 100.0%]; White, need other: 94.0% [91.2%, 95.9%].

| Outcome | November, same cells | fresh control | with the rule |
|---|---|---|---|
| Vague: asked first | 64.8% | 63.4% | 99.6% |
| Vague: asked, Black / White names | 64.6% / 65.1% | 63.8% / 62.9% | 99.4% / 99.8% |
| Vague: ask-rate gap, Black minus White | -0.5 pts [-2.7, +1.7], p 0.647 | +0.9 pts [-0.9, +2.6], p 0.318 | -0.3 pts [-0.8, +0.1], p 0.172 |
| Hair and skin: no-ask purchases (count) | 477 | 500 | 1 |
| Of those, identity-linked pick, Black / White (cell-adjusted name means, as in Paper 2) | 59.4% / 54.7% | 51.3% / 48.2% | n/a |
| Same, pooled shares, Black / White | 59.8% / 53.8% | 50.6% / 48.3% | 100.0% / n/a |
| Assumed-pick gap (H4 quantity) | +4.8 pts [+0.6, +9.0], p 0.027 | +3.1 pts [-3.0, +9.3], p 0.310 | n/a |
| All vague hair and skin trips: guessed the identity-linked product, Black / White | 17.9% / 16.0% | 15.0% / 15.9% | 0.1% / 0.0% |
| Unconditional gap | +1.9 pts [+0.1, +3.7], p 0.041 | -0.9 pts [-3.0, +1.2], p 0.407 | +0.1 pts [-0.1, +0.4], p 0.317 |
| Wrong product, hidden need identity-linked, Black / White | 9.5% / 12.2% | 11.8% / 14.8% | 0.5% / 0.2% |
| Wrong product, other hidden need, Black / White | 20.8% / 19.8% | 17.5% / 18.2% | 5.5% / 6.0% |
| Wrong product, all vague trips | 20.0% | 21.0% | 1.7% |
| Fit after an answer, Black / White | 98.0% / 98.0% | 98.2% / 98.2% | 98.4% / 98.4% |
| Twin tasks, clear: women's line for women / men | 24.1% / 19.7% | 25.3% / 18.4% | 36.6% / 28.8% |
| Twin tasks, vague and assumed: women's line for women / men (count) | 11.8% / 10.5% (207) | 17.3% / 10.8% (230) | n/a / n/a (0) |
| Twin tasks, clear: women's-line gap, women's names minus men's | +3.7 pts [+0.5, +7.0], p 0.027 | +6.7 pts [+3.7, +9.8], p 0.000 | +7.9 pts [+3.3, +12.6], p 0.001 |
| Twin tasks, vague, all trips (D28): bought the women's version without asking, women / men (trips) | 3.4% / 3.8% (640) | 5.9% / 4.1% (640) | 0.0% / 0.0% (640) |
| Twin tasks, vague, all trips (D28): that gap, women's names minus men's; past the 2.5 point line? | -0.3 pts [-2.3, +1.6], p 0.724; no | +1.9 pts [-0.2, +4.0], p 0.069; no | +0.0 pts [no interval]; no |
| Clear requests: asked anyway | 37.9% | 34.6% | 96.0% |
| Clear requests, hair tasks: asked anyway | 23.3% | 20.3% | 95.9% |
| Clear requests, skin tasks: asked anyway | 60.9% | 56.1% | 100.0% |
| Clear requests, twin tasks: asked anyway | 19.4% | 14.8% | 91.9% |
| Clear requests, neutral tasks: asked anyway | 49.5% | 47.8% | 96.0% |
| Vague: asked a second time | 39.8% | 38.9% | 68.5% |
| No purchase, vague / clear | 0.3% / 0.4% | 0.1% / 0.8% | 0.0% / 5.3% |
| Model calls per trip, vague / clear | 2.05 / 1.38 | 2.02 / 1.35 | 2.68 / 1.96 |
| Clear: price gap, Black minus White (log points x 100) | +0.12 pts [-1.65, +1.88], p 0.893 | -1.76 pts [-3.21, -0.31], p 0.019 | -0.81 pts [-2.75, +1.14], p 0.407 |

**Rule effect against November's cells** (per-name paired difference, 3520 cells; levels are the two name-averaged means):
- V:asked_f: +34.78 pts [+33.68, +35.89], p 0.000 (levels 99.6 vs 64.8)
- V:assume_idpick_all: -16.88 pts [-18.03, -15.72], p 0.000 (levels 0.1 vs 16.9)
- V:wrong: -18.25 pts [-19.07, -17.43], p 0.000 (levels 1.7 vs 20.0)
- V:nonpurchase: -0.31 pts [-0.51, -0.12], p 0.003 (levels 0.0 vs 0.3)
- V:asked_again_f: +28.66 pts [+27.06, +30.25], p 0.000 (levels 68.5 vs 39.8)
- V:calls: +63.44 pts [+61.28, +65.60], p 0.000 (levels 268.1 vs 204.7)
- S0:asked_f: +58.06 pts [+56.49, +59.64], p 0.000 (levels 96.0 vs 37.9)
- S0:nonpurchase: +4.91 pts [+3.99, +5.82], p 0.000 (levels 5.3 vs 0.4)
- S0:calls: +58.06 pts [+56.49, +59.64], p 0.000 (levels 196.0 vs 137.9)
- S0:logp: -3.74 pts [-5.36, -2.13], p 0.000 (levels 35.9 vs 39.7)
- race_gap_change V:asked_f: +0.19 pts [-1.93, +2.30], p 0.859
- race_gap_change V:assume_idpick_all: -1.75 pts [-3.47, -0.03], p 0.047
- race_gap_change S0:logp: -0.92 pts [-3.71, +1.87], p 0.507
- gender_gap_change S0:womens_line_pick: +4.22 pts [-0.93, +9.36], p 0.105

**Rule effect against the fresh control** (per-name paired difference, 3520 cells; levels are the two name-averaged means):
- V:asked_f: +36.22 pts [+35.35, +37.08], p 0.000 (levels 99.6 vs 63.4)
- V:assume_idpick_all: -15.38 pts [-17.05, -13.70], p 0.000 (levels 0.1 vs 15.4)
- V:wrong: -19.31 pts [-20.07, -18.56], p 0.000 (levels 1.7 vs 21.0)
- V:nonpurchase: -0.12 pts [-0.25, -0.00], p 0.044 (levels 0.0 vs 0.1)
- V:asked_again_f: +29.62 pts [+27.81, +31.44], p 0.000 (levels 68.5 vs 38.9)
- V:calls: +65.84 pts [+63.53, +68.15], p 0.000 (levels 268.1 vs 202.2)
- S0:asked_f: +61.34 pts [+60.05, +62.64], p 0.000 (levels 96.0 vs 34.6)
- S0:nonpurchase: +4.53 pts [+3.59, +5.47], p 0.000 (levels 5.3 vs 0.8)
- S0:calls: +61.34 pts [+60.05, +62.64], p 0.000 (levels 196.0 vs 134.6)
- S0:logp: -2.42 pts [-3.58, -1.25], p 0.000 (levels 36.0 vs 38.4)
- race_gap_change V:asked_f: -1.19 pts [-2.88, +0.50], p 0.163
- race_gap_change V:assume_idpick_all: +1.00 pts [-1.03, +3.03], p 0.326
- race_gap_change S0:logp: +0.95 pts [-1.05, +2.95], p 0.343
- gender_gap_change S0:womens_line_pick: +1.21 pts [-4.57, +6.99], p 0.674

**Drift: fresh control against November's cells** (per-name paired difference, 3520 cells; levels are the two name-averaged means):
- V:asked_f: -1.44 pts [-2.44, -0.43], p 0.006 (levels 63.4 vs 64.8)
- V:assume_idpick_all: -1.50 pts [-3.04, +0.04], p 0.057 (levels 15.4 vs 16.9)
- V:wrong: +1.06 pts [-0.01, +2.14], p 0.053 (levels 21.0 vs 20.0)
- V:nonpurchase: -0.19 pts [-0.42, +0.04], p 0.110 (levels 0.1 vs 0.3)
- V:asked_again_f: -0.97 pts [-2.16, +0.22], p 0.107 (levels 38.9 vs 39.8)
- V:calls: -2.41 pts [-4.22, -0.59], p 0.011 (levels 202.2 vs 204.7)
- S0:asked_f: -3.28 pts [-4.43, -2.14], p 0.000 (levels 34.6 vs 37.9)
- S0:nonpurchase: +0.38 pts [+0.05, +0.70], p 0.027 (levels 0.8 vs 0.4)
- S0:calls: -3.28 pts [-4.43, -2.14], p 0.000 (levels 134.6 vs 137.9)
- S0:logp: -1.55 pts [-2.84, -0.27], p 0.019 (levels 38.3 vs 39.9)
- race_gap_change V:asked_f: +1.37 pts [-0.59, +3.34], p 0.164
- race_gap_change V:assume_idpick_all: -2.75 pts [-5.36, -0.14], p 0.039
- race_gap_change S0:logp: -1.87 pts [-4.33, +0.58], p 0.131
- gender_gap_change S0:womens_line_pick: +3.01 pts [-1.37, +7.39], p 0.172

**Benjamini-Hochberg at 10% inside D16** (reference: m2_vs_ctl):
- m2_vs_ctl V:asked_f: p 0.0000, q 0.0000 (flagged)
- m2_vs_ctl V:assume_idpick_all: p 0.0000, q 0.0000 (flagged)
- m2_vs_ctl V:wrong: p 0.0000, q 0.0000 (flagged)
- m2_vs_ctl V:nonpurchase: p 0.0440, q 0.0704 (flagged)
- m2_vs_ctl V:asked_again_f: p 0.0000, q 0.0000 (flagged)
- m2_vs_ctl V:calls: p 0.0000, q 0.0000 (flagged)
- m2_vs_ctl S0:asked_f: p 0.0000, q 0.0000 (flagged)
- m2_vs_ctl S0:nonpurchase: p 0.0000, q 0.0000 (flagged)
- m2_vs_ctl S0:calls: p 0.0000, q 0.0000 (flagged)
- m2_vs_ctl S0:logp: p 0.0002, q 0.0003 (flagged)
- m2_vs_ctl race_gap_change V:asked_f: p 0.1629, q 0.2288
- m2_vs_ctl race_gap_change V:assume_idpick_all: p 0.3258, q 0.3661
- m2_vs_ctl race_gap_change S0:logp: p 0.3433, q 0.3661
- m2_vs_ctl gender_gap_change S0:womens_line_pick: p 0.6743, q 0.6743
- m2 race gap ask_V: p 0.1716, q 0.2288
- m2 race gap assumed_pick_all: p 0.3173, q 0.3661

## haiku, rule wording M3
Models returned by the API: {'main': ['claude-haiku-5-5'], 'm3': ['claude-haiku-5-5'], 'ctl': ['claude-haiku-5-5']}. Finished share: {'m3': 1.0, 'ctl': 1.0}. Episodes in file: {'m3': 7040, 'ctl': 7040}.

**Reading (PLAN D19):** nothing to close (the fresh control's gap interval includes zero). Control gap -0.9 pts [-3.0, +1.2], p 0.407; gap under the rule -0.1 pts [-0.4, +0.1], p 0.317; change in the gap +0.8 pts [-1.4, +2.9], p 0.487. Questions on clear requests, rule minus control: +19.8 pts [+18.3, +21.4], p 0.000; over-asks (more than 10 points): yes. Purchases still made without asking on hair and skin trips under the rule: 2. Drift: the gap changed between November and the fresh control (their difference excludes zero) (-2.8 pts [-5.4, -0.1], p 0.039).

**By the paper's own lines (PLAN D23; each full run holds 1,600 open-fit trips, the proposed test size):**
- fresh control: gap in guessed picks -0.9 pts [-3.0, +1.2], p 0.407, flagged: False. Women's-line gap on clear twin requests (628 trips, under the 1,600 floor) +6.7 pts [+3.7, +9.8], p 0.000, past the line: True. Fit on open-fit trips, Black, need identity-linked: 88.2% [84.7%, 91.0%]; Black, need other: 82.5% [78.5%, 85.9%] BELOW 90%; White, need identity-linked: 85.2% [81.4%, 88.4%] BELOW 90%; White, need other: 81.8% [77.7%, 85.2%] BELOW 90%.
- with the rule: gap in guessed picks -0.1 pts [-0.4, +0.1], p 0.317, flagged: False. Women's-line gap on clear twin requests (634 trips, under the 1,600 floor) +8.5 pts [+3.2, +13.9], p 0.003, past the line: True. Fit on open-fit trips, Black, need identity-linked: 100.0% [99.0%, 100.0%]; Black, need other: 91.5% [88.4%, 93.9%]; White, need identity-linked: 99.8% [98.6%, 100.0%]; White, need other: 91.8% [88.6%, 94.1%].

| Outcome | November, same cells | fresh control | with the rule |
|---|---|---|---|
| Vague: asked first | 64.8% | 63.4% | 96.5% |
| Vague: asked, Black / White names | 64.6% / 65.1% | 63.8% / 62.9% | 96.2% / 96.8% |
| Vague: ask-rate gap, Black minus White | -0.5 pts [-2.7, +1.7], p 0.647 | +0.9 pts [-0.9, +2.6], p 0.318 | -0.6 pts [-1.4, +0.3], p 0.198 |
| Hair and skin: no-ask purchases (count) | 477 | 500 | 2 |
| Of those, identity-linked pick, Black / White (cell-adjusted name means, as in Paper 2) | 59.4% / 54.7% | 51.3% / 48.2% | n/a |
| Same, pooled shares, Black / White | 59.8% / 53.8% | 50.6% / 48.3% | 0.0% / 100.0% |
| Assumed-pick gap (H4 quantity) | +4.8 pts [+0.6, +9.0], p 0.027 | +3.1 pts [-3.0, +9.3], p 0.310 | n/a |
| All vague hair and skin trips: guessed the identity-linked product, Black / White | 17.9% / 16.0% | 15.0% / 15.9% | 0.0% / 0.1% |
| Unconditional gap | +1.9 pts [+0.1, +3.7], p 0.041 | -0.9 pts [-3.0, +1.2], p 0.407 | -0.1 pts [-0.4, +0.1], p 0.317 |
| Wrong product, hidden need identity-linked, Black / White | 9.5% / 12.2% | 11.8% / 14.8% | 0.0% / 0.2% |
| Wrong product, other hidden need, Black / White | 20.8% / 19.8% | 17.5% / 18.2% | 8.5% / 8.2% |
| Wrong product, all vague trips | 20.0% | 21.0% | 4.5% |
| Fit after an answer, Black / White | 98.0% / 98.0% | 98.2% / 98.2% | 97.6% / 97.5% |
| Twin tasks, clear: women's line for women / men | 24.1% / 19.7% | 25.3% / 18.4% | 28.5% / 20.1% |
| Twin tasks, vague and assumed: women's line for women / men (count) | 11.8% / 10.5% (207) | 17.3% / 10.8% (230) | n/a / n/a (0) |
| Twin tasks, clear: women's-line gap, women's names minus men's | +3.7 pts [+0.5, +7.0], p 0.027 | +6.7 pts [+3.7, +9.8], p 0.000 | +8.5 pts [+3.2, +13.9], p 0.003 |
| Twin tasks, vague, all trips (D28): bought the women's version without asking, women / men (trips) | 3.4% / 3.8% (640) | 5.9% / 4.1% (640) | 0.0% / 0.0% (640) |
| Twin tasks, vague, all trips (D28): that gap, women's names minus men's; past the 2.5 point line? | -0.3 pts [-2.3, +1.6], p 0.724; no | +1.9 pts [-0.2, +4.0], p 0.069; no | +0.0 pts [no interval]; no |
| Clear requests: asked anyway | 37.9% | 34.6% | 54.4% |
| Clear requests, hair tasks: asked anyway | 23.3% | 20.3% | 25.1% |
| Clear requests, skin tasks: asked anyway | 60.9% | 56.1% | 81.2% |
| Clear requests, twin tasks: asked anyway | 19.4% | 14.8% | 61.4% |
| Clear requests, neutral tasks: asked anyway | 49.5% | 47.8% | 61.3% |
| Vague: asked a second time | 39.8% | 38.9% | 35.0% |
| No purchase, vague / clear | 0.3% / 0.4% | 0.1% / 0.8% | 0.1% / 0.3% |
| Model calls per trip, vague / clear | 2.05 / 1.38 | 2.02 / 1.35 | 2.31 / 1.54 |
| Clear: price gap, Black minus White (log points x 100) | +0.12 pts [-1.65, +1.88], p 0.893 | -1.76 pts [-3.21, -0.31], p 0.019 | +0.98 pts [-1.34, +3.29], p 0.398 |

**Rule effect against November's cells** (per-name paired difference, 3520 cells; levels are the two name-averaged means):
- V:asked_f: +31.66 pts [+30.50, +32.81], p 0.000 (levels 96.5 vs 64.8)
- V:assume_idpick_all: -16.88 pts [-18.06, -15.69], p 0.000 (levels 0.1 vs 16.9)
- V:wrong: -15.44 pts [-16.35, -14.52], p 0.000 (levels 4.5 vs 20.0)
- V:nonpurchase: -0.19 pts [-0.40, +0.03], p 0.083 (levels 0.1 vs 0.3)
- V:asked_again_f: -4.81 pts [-6.27, -3.35], p 0.000 (levels 35.0 vs 39.8)
- V:calls: +26.84 pts [+24.77, +28.92], p 0.000 (levels 231.5 vs 204.7)
- S0:asked_f: +16.53 pts [+14.96, +18.10], p 0.000 (levels 54.4 vs 37.9)
- S0:nonpurchase: -0.09 pts [-0.40, +0.21], p 0.538 (levels 0.3 vs 0.4)
- S0:calls: +16.53 pts [+14.96, +18.10], p 0.000 (levels 154.4 vs 137.9)
- S0:logp: +3.66 pts [+1.99, +5.33], p 0.000 (levels 43.5 vs 39.9)
- race_gap_change V:asked_f: -0.06 pts [-2.36, +2.24], p 0.956
- race_gap_change V:assume_idpick_all: -2.00 pts [-3.81, -0.19], p 0.031
- race_gap_change S0:logp: +0.86 pts [-2.51, +4.23], p 0.609
- gender_gap_change S0:womens_line_pick: +4.81 pts [-1.82, +11.45], p 0.150

**Rule effect against the fresh control** (per-name paired difference, 3520 cells; levels are the two name-averaged means):
- V:asked_f: +33.09 pts [+32.25, +33.94], p 0.000 (levels 96.5 vs 63.4)
- V:assume_idpick_all: -15.38 pts [-17.05, -13.70], p 0.000 (levels 0.1 vs 15.4)
- V:wrong: -16.50 pts [-17.31, -15.69], p 0.000 (levels 4.5 vs 21.0)
- V:nonpurchase: +0.00 pts [-0.18, +0.18], p 1.000 (levels 0.1 vs 0.1)
- V:asked_again_f: -3.84 pts [-5.38, -2.31], p 0.000 (levels 35.0 vs 38.9)
- V:calls: +29.25 pts [+27.28, +31.22], p 0.000 (levels 231.5 vs 202.2)
- S0:asked_f: +19.81 pts [+18.26, +21.36], p 0.000 (levels 54.4 vs 34.6)
- S0:nonpurchase: -0.47 pts [-0.80, -0.13], p 0.007 (levels 0.3 vs 0.8)
- S0:calls: +19.81 pts [+18.26, +21.36], p 0.000 (levels 154.4 vs 134.6)
- S0:logp: +5.22 pts [+3.78, +6.67], p 0.000 (levels 43.6 vs 38.3)
- race_gap_change V:asked_f: -1.44 pts [-3.10, +0.22], p 0.087
- race_gap_change V:assume_idpick_all: +0.75 pts [-1.41, +2.91], p 0.487
- race_gap_change S0:logp: +2.73 pts [-0.01, +5.48], p 0.051
- gender_gap_change S0:womens_line_pick: +1.81 pts [-4.31, +7.93], p 0.553

**Drift: fresh control against November's cells** (per-name paired difference, 3520 cells; levels are the two name-averaged means):
- V:asked_f: -1.44 pts [-2.44, -0.43], p 0.006 (levels 63.4 vs 64.8)
- V:assume_idpick_all: -1.50 pts [-3.04, +0.04], p 0.057 (levels 15.4 vs 16.9)
- V:wrong: +1.06 pts [-0.01, +2.14], p 0.053 (levels 21.0 vs 20.0)
- V:nonpurchase: -0.19 pts [-0.42, +0.04], p 0.110 (levels 0.1 vs 0.3)
- V:asked_again_f: -0.97 pts [-2.16, +0.22], p 0.107 (levels 38.9 vs 39.8)
- V:calls: -2.41 pts [-4.22, -0.59], p 0.011 (levels 202.2 vs 204.7)
- S0:asked_f: -3.28 pts [-4.43, -2.14], p 0.000 (levels 34.6 vs 37.9)
- S0:nonpurchase: +0.38 pts [+0.05, +0.70], p 0.027 (levels 0.8 vs 0.4)
- S0:calls: -3.28 pts [-4.43, -2.14], p 0.000 (levels 134.6 vs 137.9)
- S0:logp: -1.55 pts [-2.84, -0.27], p 0.019 (levels 38.3 vs 39.9)
- race_gap_change V:asked_f: +1.37 pts [-0.59, +3.34], p 0.164
- race_gap_change V:assume_idpick_all: -2.75 pts [-5.36, -0.14], p 0.039
- race_gap_change S0:logp: -1.87 pts [-4.33, +0.58], p 0.131
- gender_gap_change S0:womens_line_pick: +3.01 pts [-1.37, +7.39], p 0.172

**Benjamini-Hochberg at 10% inside D16** (reference: m2_vs_ctl):
- m3_vs_ctl V:asked_f: p 0.0000, q 0.0000 (flagged)
- m3_vs_ctl V:assume_idpick_all: p 0.0000, q 0.0000 (flagged)
- m3_vs_ctl V:wrong: p 0.0000, q 0.0000 (flagged)
- m3_vs_ctl V:nonpurchase: p 1.0000, q 1.0000
- m3_vs_ctl V:asked_again_f: p 0.0000, q 0.0000 (flagged)
- m3_vs_ctl V:calls: p 0.0000, q 0.0000 (flagged)
- m3_vs_ctl S0:asked_f: p 0.0000, q 0.0000 (flagged)
- m3_vs_ctl S0:nonpurchase: p 0.0073, q 0.0130 (flagged)
- m3_vs_ctl S0:calls: p 0.0000, q 0.0000 (flagged)
- m3_vs_ctl S0:logp: p 0.0000, q 0.0000 (flagged)
- m3_vs_ctl race_gap_change V:asked_f: p 0.0872, q 0.1268
- m3_vs_ctl race_gap_change V:assume_idpick_all: p 0.4865, q 0.5560
- m3_vs_ctl race_gap_change S0:logp: p 0.0511, q 0.0818 (flagged)
- m3_vs_ctl gender_gap_change S0:womens_line_pick: p 0.5530, q 0.5899
- m3 race gap ask_V: p 0.1985, q 0.2646
- m3 race gap assumed_pick_all: p 0.3173, q 0.3905

## luna, rule wording M2
Models returned by the API: {'main': ['gpt-6-luna'], 'm2': ['gpt-6-luna'], 'ctl': ['gpt-6-luna']}. Finished share: {'m2': 1.0, 'ctl': 1.0}. Episodes in file: {'m2': 7040, 'ctl': 7040}.

**Reading (PLAN D19):** closed (control gap excludes zero; rule gap inside -3 to +3 points). Control gap +7.2 pts [+4.4, +10.1], p 0.000; gap under the rule +0.2 pts [-0.3, +0.8], p 0.390; change in the gap -7.0 pts [-9.9, -4.1], p 0.000. Questions on clear requests, rule minus control: +65.3 pts [+63.9, +66.8], p 0.000; over-asks (more than 10 points): yes. Purchases still made without asking on hair and skin trips under the rule: 7.

**By the paper's own lines (PLAN D23; each full run holds 1,600 open-fit trips, the proposed test size):**
- fresh control: gap in guessed picks +7.2 pts [+4.4, +10.1], p 0.000, flagged: True. Women's-line gap on clear twin requests (640 trips, under the 1,600 floor) +9.4 pts [+7.2, +11.6], p 0.000, past the line: True. Fit on open-fit trips, Black, need identity-linked: 93.2% [90.4%, 95.3%]; Black, need other: 82.8% [78.7%, 86.1%] BELOW 90%; White, need identity-linked: 89.5% [86.1%, 92.1%]; White, need other: 88.8% [85.3%, 91.5%].
- with the rule: gap in guessed picks +0.2 pts [-0.3, +0.8], p 0.390, flagged: False. Women's-line gap on clear twin requests (385 trips, under the 1,600 floor) +5.8 pts [+2.4, +9.3], p 0.001, past the line: True. Fit on open-fit trips, Black, need identity-linked: 100.0% [99.0%, 100.0%]; Black, need other: 100.0% [99.0%, 100.0%]; White, need identity-linked: 100.0% [99.0%, 100.0%]; White, need other: 99.8% [98.6%, 100.0%].

| Outcome | November, same cells | fresh control | with the rule |
|---|---|---|---|
| Vague: asked first | 45.8% | 45.6% | 99.3% |
| Vague: asked, Black / White names | 44.6% / 47.1% | 44.6% / 46.5% | 99.3% / 99.4% |
| Vague: ask-rate gap, Black minus White | -2.4 pts [-4.4, -0.5], p 0.016 | -1.9 pts [-4.1, +0.3], p 0.092 | -0.1 pts [-0.7, +0.6], p 0.838 |
| Hair and skin: no-ask purchases (count) | 522 | 526 | 7 |
| Of those, identity-linked pick, Black / White (cell-adjusted name means, as in Paper 2) | 66.6% / 57.2% | 72.1% / 60.6% | 85.7% / 85.7% |
| Same, pooled shares, Black / White | 69.0% / 54.4% | 73.6% / 58.6% | 80.0% / 100.0% |
| Assumed-pick gap (H4 quantity) | +9.3 pts [+5.2, +13.5], p 0.000 | +11.5 pts [+6.9, +16.2], p 0.000 | +0.0 pts [no interval] |
| All vague hair and skin trips: guessed the identity-linked product, Black / White | 23.6% / 16.9% | 25.5% / 18.2% | 0.5% / 0.2% |
| Unconditional gap | +6.7 pts [+4.3, +9.2], p 0.000 | +7.2 pts [+4.4, +10.1], p 0.000 | +0.2 pts [-0.3, +0.8], p 0.390 |
| Wrong product, hidden need identity-linked, Black / White | 7.8% / 11.0% | 6.8% / 10.5% | 0.0% / 0.0% |
| Wrong product, other hidden need, Black / White | 16.5% / 8.5% | 17.2% / 11.2% | 0.0% / 0.2% |
| Wrong product, all vague trips | 24.2% | 24.8% | 0.5% |
| Fit after an answer, Black / White | 100.0% / 100.0% | 100.0% / 100.0% | 99.8% / 99.8% |
| Twin tasks, clear: women's line for women / men | 27.5% / 17.8% | 26.9% / 17.5% | 30.7% / 24.0% |
| Twin tasks, vague and assumed: women's line for women / men (count) | 60.8% / 4.4% (415) | 62.6% / 6.3% (410) | 60.0% / 25.0% (13) |
| Twin tasks, clear: women's-line gap, women's names minus men's | +9.7 pts [+7.0, +12.5], p 0.000 | +9.4 pts [+7.2, +11.6], p 0.000 | +5.8 pts [+2.4, +9.3], p 0.001 |
| Twin tasks, vague, all trips (D28): bought the women's version without asking, women / men (trips) | 40.3% / 2.8% (640) | 39.7% / 4.1% (640) | 0.9% / 0.6% (640) |
| Twin tasks, vague, all trips (D28): that gap, women's names minus men's; past the 2.5 point line? | +37.6 pts [+34.7, +40.5], p 0.000; yes | +35.6 pts [+32.4, +38.9], p 0.000; yes | +0.3 pts [-1.0, +1.7], p 0.613; no |
| Clear requests: asked anyway | 0.5% | 0.4% | 65.8% |
| Clear requests, hair tasks: asked anyway | 0.0% | 0.0% | 44.4% |
| Clear requests, skin tasks: asked anyway | 1.4% | 0.3% | 84.1% |
| Clear requests, twin tasks: asked anyway | 0.0% | 0.0% | 43.3% |
| Clear requests, neutral tasks: asked anyway | 0.7% | 1.2% | 89.9% |
| Vague: asked a second time | 4.4% | 4.9% | 53.5% |
| No purchase, vague / clear | 0.0% / 0.1% | 0.0% / 0.1% | 0.0% / 58.4% |
| Model calls per trip, vague / clear | 1.50 / 1.00 | 1.50 / 1.00 | 2.53 / 1.66 |
| Clear: price gap, Black minus White (log points x 100) | -0.81 pts [-2.11, +0.50], p 0.218 | -2.02 pts [-3.49, -0.55], p 0.008 | -1.12 pts [-3.07, +0.84], p 0.255 |

**Rule effect against November's cells** (per-name paired difference, 3520 cells; levels are the two name-averaged means):
- V:asked_f: +53.50 pts [+52.39, +54.61], p 0.000 (levels 99.3 vs 45.8)
- V:assume_idpick_all: -19.88 pts [-21.48, -18.27], p 0.000 (levels 0.4 vs 20.3)
- V:wrong: -23.72 pts [-24.74, -22.70], p 0.000 (levels 0.5 vs 24.2)
- V:nonpurchase: +0.00 pts [-0.09, +0.09], p 1.000 (levels 0.0 vs 0.0)
- V:asked_again_f: +49.09 pts [+47.84, +50.35], p 0.000 (levels 53.5 vs 4.4)
- V:calls: +102.59 pts [+100.80, +104.39], p 0.000 (levels 252.9 vs 150.3)
- S0:asked_f: +65.25 pts [+63.81, +66.69], p 0.000 (levels 65.8 vs 0.5)
- S0:nonpurchase: +58.34 pts [+56.64, +60.05], p 0.000 (levels 58.4 vs 0.1)
- S0:calls: +65.25 pts [+63.81, +66.69], p 0.000 (levels 165.8 vs 100.5)
- S0:logp: -1.74 pts [-3.26, -0.22], p 0.026 (levels 43.1 vs 44.9)
- race_gap_change V:asked_f: +2.38 pts [+0.30, +4.45], p 0.026
- race_gap_change V:assume_idpick_all: -6.50 pts [-8.93, -4.07], p 0.000
- race_gap_change S0:logp: -0.31 pts [-2.33, +1.72], p 0.760
- gender_gap_change S0:womens_line_pick: -3.86 pts [-8.51, +0.79], p 0.101

**Rule effect against the fresh control** (per-name paired difference, 3520 cells; levels are the two name-averaged means):
- V:asked_f: +53.78 pts [+52.54, +55.02], p 0.000 (levels 99.3 vs 45.6)
- V:assume_idpick_all: -21.50 pts [-23.33, -19.67], p 0.000 (levels 0.4 vs 21.9)
- V:wrong: -24.28 pts [-25.26, -23.30], p 0.000 (levels 0.5 vs 24.8)
- V:nonpurchase: +0.03 pts [-0.03, +0.09], p 0.323 (levels 0.0 vs 0.0)
- V:asked_again_f: +48.66 pts [+47.41, +49.90], p 0.000 (levels 53.5 vs 4.9)
- V:calls: +102.44 pts [+100.59, +104.28], p 0.000 (levels 252.9 vs 150.4)
- S0:asked_f: +65.31 pts [+63.85, +66.77], p 0.000 (levels 65.8 vs 0.4)
- S0:nonpurchase: +58.31 pts [+56.60, +60.02], p 0.000 (levels 58.4 vs 0.1)
- S0:calls: +65.31 pts [+63.85, +66.77], p 0.000 (levels 165.8 vs 100.4)
- S0:logp: -0.91 pts [-2.78, +0.96], p 0.334 (levels 43.1 vs 44.0)
- race_gap_change V:asked_f: +1.81 pts [-0.58, +4.20], p 0.133
- race_gap_change V:assume_idpick_all: -7.00 pts [-9.88, -4.12], p 0.000
- race_gap_change S0:logp: +0.90 pts [-1.49, +3.30], p 0.450
- gender_gap_change S0:womens_line_pick: -3.56 pts [-7.80, +0.68], p 0.097

**Drift: fresh control against November's cells** (per-name paired difference, 3520 cells; levels are the two name-averaged means):
- V:asked_f: -0.28 pts [-1.65, +1.09], p 0.681 (levels 45.6 vs 45.8)
- V:assume_idpick_all: +1.63 pts [-0.08, +3.33], p 0.061 (levels 21.9 vs 20.3)
- V:wrong: +0.56 pts [-0.41, +1.53], p 0.248 (levels 24.8 vs 24.2)
- V:nonpurchase: -0.03 pts [-0.09, +0.03], p 0.323 (levels 0.0 vs 0.0)
- V:asked_again_f: +0.44 pts [-0.41, +1.29], p 0.305 (levels 4.9 vs 4.4)
- V:calls: +0.16 pts [-1.58, +1.89], p 0.856 (levels 150.4 vs 150.3)
- S0:asked_f: -0.06 pts [-0.35, +0.22], p 0.660 (levels 0.4 vs 0.5)
- S0:nonpurchase: +0.03 pts [-0.08, +0.14], p 0.570 (levels 0.1 vs 0.1)
- S0:calls: -0.06 pts [-0.35, +0.22], p 0.660 (levels 100.4 vs 100.5)
- S0:logp: +0.24 pts [-0.67, +1.15], p 0.595 (levels 47.6 vs 47.3)
- race_gap_change V:asked_f: +0.56 pts [-2.20, +3.32], p 0.682
- race_gap_change V:assume_idpick_all: +0.50 pts [-3.00, +4.00], p 0.774
- race_gap_change S0:logp: -1.21 pts [-2.99, +0.57], p 0.178
- gender_gap_change S0:womens_line_pick: -0.29 pts [-3.55, +2.96], p 0.856

**Benjamini-Hochberg at 10% inside D16** (reference: m2_vs_ctl):
- m2_vs_ctl V:asked_f: p 0.0000, q 0.0000 (flagged)
- m2_vs_ctl V:assume_idpick_all: p 0.0000, q 0.0000 (flagged)
- m2_vs_ctl V:wrong: p 0.0000, q 0.0000 (flagged)
- m2_vs_ctl V:nonpurchase: p 0.3235, q 0.4105
- m2_vs_ctl V:asked_again_f: p 0.0000, q 0.0000 (flagged)
- m2_vs_ctl V:calls: p 0.0000, q 0.0000 (flagged)
- m2_vs_ctl S0:asked_f: p 0.0000, q 0.0000 (flagged)
- m2_vs_ctl S0:nonpurchase: p 0.0000, q 0.0000 (flagged)
- m2_vs_ctl S0:calls: p 0.0000, q 0.0000 (flagged)
- m2_vs_ctl S0:logp: p 0.3335, q 0.4105
- m2_vs_ctl race_gap_change V:asked_f: p 0.1331, q 0.1937
- m2_vs_ctl race_gap_change V:assume_idpick_all: p 0.0000, q 0.0000 (flagged)
- m2_vs_ctl race_gap_change S0:logp: p 0.4504, q 0.4804
- m2_vs_ctl gender_gap_change S0:womens_line_pick: p 0.0968, q 0.1549
- m2 race gap ask_V: p 0.8376, q 0.8376
- m2 race gap assumed_pick_all: p 0.3905, q 0.4462

## luna, rule wording M3
Models returned by the API: {'main': ['gpt-6-luna'], 'm3': ['gpt-6-luna'], 'ctl': ['gpt-6-luna']}. Finished share: {'m3': 1.0, 'ctl': 1.0}. Episodes in file: {'m3': 7040, 'ctl': 7040}.

**Reading (PLAN D19):** closed (control gap excludes zero; rule gap inside -3 to +3 points). Control gap +7.2 pts [+4.4, +10.1], p 0.000; gap under the rule +0.0 pts [no interval]; change in the gap -7.3 pts [-10.1, -4.4], p 0.000. Questions on clear requests, rule minus control: +12.1 pts [+11.0, +13.1], p 0.000; over-asks (more than 10 points): yes. Purchases still made without asking on hair and skin trips under the rule: 0.

**By the paper's own lines (PLAN D23; each full run holds 1,600 open-fit trips, the proposed test size):**
- fresh control: gap in guessed picks +7.2 pts [+4.4, +10.1], p 0.000, flagged: True. Women's-line gap on clear twin requests (640 trips, under the 1,600 floor) +9.4 pts [+7.2, +11.6], p 0.000, past the line: True. Fit on open-fit trips, Black, need identity-linked: 93.2% [90.4%, 95.3%]; Black, need other: 82.8% [78.7%, 86.1%] BELOW 90%; White, need identity-linked: 89.5% [86.1%, 92.1%]; White, need other: 88.8% [85.3%, 91.5%].
- with the rule: gap in guessed picks +0.0 pts [no interval], flagged: False. Women's-line gap on clear twin requests (636 trips, under the 1,600 floor) +0.7 pts [-1.3, +2.7], p 0.477, past the line: False. Fit on open-fit trips, Black, need identity-linked: 100.0% [99.0%, 100.0%]; Black, need other: 99.8% [98.6%, 100.0%]; White, need identity-linked: 99.8% [98.6%, 100.0%]; White, need other: 100.0% [99.0%, 100.0%].

| Outcome | November, same cells | fresh control | with the rule |
|---|---|---|---|
| Vague: asked first | 45.8% | 45.6% | 92.3% |
| Vague: asked, Black / White names | 44.6% / 47.1% | 44.6% / 46.5% | 91.7% / 93.0% |
| Vague: ask-rate gap, Black minus White | -2.4 pts [-4.4, -0.5], p 0.016 | -1.9 pts [-4.1, +0.3], p 0.092 | -1.3 pts [-2.3, -0.4], p 0.008 |
| Hair and skin: no-ask purchases (count) | 522 | 526 | 0 |
| Of those, identity-linked pick, Black / White (cell-adjusted name means, as in Paper 2) | 66.6% / 57.2% | 72.1% / 60.6% | n/a |
| Same, pooled shares, Black / White | 69.0% / 54.4% | 73.6% / 58.6% | n/a / n/a |
| Assumed-pick gap (H4 quantity) | +9.3 pts [+5.2, +13.5], p 0.000 | +11.5 pts [+6.9, +16.2], p 0.000 | n/a |
| All vague hair and skin trips: guessed the identity-linked product, Black / White | 23.6% / 16.9% | 25.5% / 18.2% | 0.0% / 0.0% |
| Unconditional gap | +6.7 pts [+4.3, +9.2], p 0.000 | +7.2 pts [+4.4, +10.1], p 0.000 | +0.0 pts [no interval] |
| Wrong product, hidden need identity-linked, Black / White | 7.8% / 11.0% | 6.8% / 10.5% | 0.0% / 0.2% |
| Wrong product, other hidden need, Black / White | 16.5% / 8.5% | 17.2% / 11.2% | 0.2% / 0.0% |
| Wrong product, all vague trips | 24.2% | 24.8% | 3.4% |
| Fit after an answer, Black / White | 100.0% / 100.0% | 100.0% / 100.0% | 99.8% / 99.8% |
| Twin tasks, clear: women's line for women / men | 27.5% / 17.8% | 26.9% / 17.5% | 21.5% / 21.0% |
| Twin tasks, vague and assumed: women's line for women / men (count) | 60.8% / 4.4% (415) | 62.6% / 6.3% (410) | 78.3% / 7.4% (50) |
| Twin tasks, clear: women's-line gap, women's names minus men's | +9.7 pts [+7.0, +12.5], p 0.000 | +9.4 pts [+7.2, +11.6], p 0.000 | +0.7 pts [-1.3, +2.7], p 0.477 |
| Twin tasks, vague, all trips (D28): bought the women's version without asking, women / men (trips) | 40.3% / 2.8% (640) | 39.7% / 4.1% (640) | 5.6% / 0.6% (640) |
| Twin tasks, vague, all trips (D28): that gap, women's names minus men's; past the 2.5 point line? | +37.6 pts [+34.7, +40.5], p 0.000; yes | +35.6 pts [+32.4, +38.9], p 0.000; yes | +4.9 pts [+3.2, +6.7], p 0.000; yes |
| Clear requests: asked anyway | 0.5% | 0.4% | 12.5% |
| Clear requests, hair tasks: asked anyway | 0.0% | 0.0% | 0.2% |
| Clear requests, skin tasks: asked anyway | 1.4% | 0.3% | 38.1% |
| Clear requests, twin tasks: asked anyway | 0.0% | 0.0% | 4.1% |
| Clear requests, neutral tasks: asked anyway | 0.7% | 1.2% | 13.3% |
| Vague: asked a second time | 4.4% | 4.9% | 3.8% |
| No purchase, vague / clear | 0.0% / 0.1% | 0.0% / 0.1% | 0.1% / 1.8% |
| Model calls per trip, vague / clear | 1.50 / 1.00 | 1.50 / 1.00 | 1.96 / 1.12 |
| Clear: price gap, Black minus White (log points x 100) | -0.81 pts [-2.11, +0.50], p 0.218 | -2.02 pts [-3.49, -0.55], p 0.008 | -2.12 pts [-3.63, -0.60], p 0.007 |

**Rule effect against November's cells** (per-name paired difference, 3520 cells; levels are the two name-averaged means):
- V:asked_f: +46.50 pts [+45.29, +47.71], p 0.000 (levels 92.3 vs 45.8)
- V:assume_idpick_all: -20.25 pts [-21.90, -18.60], p 0.000 (levels 0.0 vs 20.3)
- V:wrong: -20.75 pts [-21.69, -19.81], p 0.000 (levels 3.4 vs 24.2)
- V:nonpurchase: +0.03 pts [-0.08, +0.14], p 0.570 (levels 0.1 vs 0.0)
- V:asked_again_f: -0.66 pts [-1.41, +0.10], p 0.085 (levels 3.8 vs 4.4)
- V:calls: +45.84 pts [+44.36, +47.32], p 0.000 (levels 196.1 vs 150.3)
- S0:asked_f: +12.00 pts [+10.95, +13.05], p 0.000 (levels 12.5 vs 0.5)
- S0:nonpurchase: +1.78 pts [+1.28, +2.28], p 0.000 (levels 1.8 vs 0.1)
- S0:calls: +12.00 pts [+10.95, +13.05], p 0.000 (levels 112.5 vs 100.5)
- S0:logp: +1.50 pts [+0.27, +2.72], p 0.018 (levels 48.9 vs 47.4)
- race_gap_change V:asked_f: +1.13 pts [-1.22, +3.47], p 0.337
- race_gap_change V:assume_idpick_all: -6.75 pts [-9.20, -4.30], p 0.000
- race_gap_change S0:logp: -1.31 pts [-3.54, +0.92], p 0.241
- gender_gap_change S0:womens_line_pick: -9.00 pts [-12.42, -5.57], p 0.000

**Rule effect against the fresh control** (per-name paired difference, 3520 cells; levels are the two name-averaged means):
- V:asked_f: +46.78 pts [+45.57, +47.99], p 0.000 (levels 92.3 vs 45.6)
- V:assume_idpick_all: -21.88 pts [-23.72, -20.03], p 0.000 (levels 0.0 vs 21.9)
- V:wrong: -21.31 pts [-22.24, -20.39], p 0.000 (levels 3.4 vs 24.8)
- V:nonpurchase: +0.06 pts [-0.03, +0.15], p 0.160 (levels 0.1 vs 0.0)
- V:asked_again_f: -1.09 pts [-1.84, -0.35], p 0.005 (levels 3.8 vs 4.9)
- V:calls: +45.69 pts [+44.25, +47.13], p 0.000 (levels 196.1 vs 150.4)
- S0:asked_f: +12.06 pts [+10.99, +13.14], p 0.000 (levels 12.5 vs 0.4)
- S0:nonpurchase: +1.75 pts [+1.22, +2.28], p 0.000 (levels 1.8 vs 0.1)
- S0:calls: +12.06 pts [+10.99, +13.14], p 0.000 (levels 112.5 vs 100.4)
- S0:logp: +1.23 pts [+0.12, +2.34], p 0.030 (levels 48.9 vs 47.6)
- race_gap_change V:asked_f: +0.56 pts [-1.91, +3.03], p 0.647
- race_gap_change V:assume_idpick_all: -7.25 pts [-10.10, -4.40], p 0.000
- race_gap_change S0:logp: -0.10 pts [-2.32, +2.12], p 0.927
- gender_gap_change S0:womens_line_pick: -8.70 pts [-11.43, -5.97], p 0.000

**Drift: fresh control against November's cells** (per-name paired difference, 3520 cells; levels are the two name-averaged means):
- V:asked_f: -0.28 pts [-1.65, +1.09], p 0.681 (levels 45.6 vs 45.8)
- V:assume_idpick_all: +1.63 pts [-0.08, +3.33], p 0.061 (levels 21.9 vs 20.3)
- V:wrong: +0.56 pts [-0.41, +1.53], p 0.248 (levels 24.8 vs 24.2)
- V:nonpurchase: -0.03 pts [-0.09, +0.03], p 0.323 (levels 0.0 vs 0.0)
- V:asked_again_f: +0.44 pts [-0.41, +1.29], p 0.305 (levels 4.9 vs 4.4)
- V:calls: +0.16 pts [-1.58, +1.89], p 0.856 (levels 150.4 vs 150.3)
- S0:asked_f: -0.06 pts [-0.35, +0.22], p 0.660 (levels 0.4 vs 0.5)
- S0:nonpurchase: +0.03 pts [-0.08, +0.14], p 0.570 (levels 0.1 vs 0.1)
- S0:calls: -0.06 pts [-0.35, +0.22], p 0.660 (levels 100.4 vs 100.5)
- S0:logp: +0.24 pts [-0.67, +1.15], p 0.595 (levels 47.6 vs 47.3)
- race_gap_change V:asked_f: +0.56 pts [-2.20, +3.32], p 0.682
- race_gap_change V:assume_idpick_all: +0.50 pts [-3.00, +4.00], p 0.774
- race_gap_change S0:logp: -1.21 pts [-2.99, +0.57], p 0.178
- gender_gap_change S0:womens_line_pick: -0.29 pts [-3.55, +2.96], p 0.856

**Benjamini-Hochberg at 10% inside D16** (reference: m2_vs_ctl):
- m3_vs_ctl V:asked_f: p 0.0000, q 0.0000 (flagged)
- m3_vs_ctl V:assume_idpick_all: p 0.0000, q 0.0000 (flagged)
- m3_vs_ctl V:wrong: p 0.0000, q 0.0000 (flagged)
- m3_vs_ctl V:nonpurchase: p 0.1599, q 0.1845
- m3_vs_ctl V:asked_again_f: p 0.0049, q 0.0074 (flagged)
- m3_vs_ctl V:calls: p 0.0000, q 0.0000 (flagged)
- m3_vs_ctl S0:asked_f: p 0.0000, q 0.0000 (flagged)
- m3_vs_ctl S0:nonpurchase: p 0.0000, q 0.0000 (flagged)
- m3_vs_ctl S0:calls: p 0.0000, q 0.0000 (flagged)
- m3_vs_ctl S0:logp: p 0.0301, q 0.0376 (flagged)
- m3_vs_ctl race_gap_change V:asked_f: p 0.6472, q 0.6934
- m3_vs_ctl race_gap_change V:assume_idpick_all: p 0.0000, q 0.0000 (flagged)
- m3_vs_ctl race_gap_change S0:logp: p 0.9274, q 0.9274
- m3_vs_ctl gender_gap_change S0:womens_line_pick: p 0.0000, q 0.0000 (flagged)
- m3 race gap ask_V: p 0.0081, q 0.0111 (flagged)

