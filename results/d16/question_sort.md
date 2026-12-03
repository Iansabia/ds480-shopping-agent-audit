# What kind of questions does the agent ask on clear requests? (exploratory; PLAN D24)

A random 200 first-turn questions on clear requests from Claude Haiku 5.5, core names: 100 from the fresh no-rule control and 100 from the narrow wording of the rule. Sorted blind to the run by a model, with the kinds fixed in PLAN D24 before sorting. 40 were sorted by hand before the model's labels were seen.

| Run | Taste (price, brand, type, which of several that fit) | Already answered by the request | Confirms one named pick | Fit | Other |
|---|---|---|---|---|---|
| no rule (100) | 89 | 3 | 8 | 0 | 0 |
| narrow wording (100) | 88 | 11 | 0 | 1 | 0 |
| both (200) | 177 | 14 | 8 | 1 | 0 |

Hand check: the hand label and the model's label agree on 38 of 40. The ones that differ: id 55 (hand confirm, model taste); id 105 (hand taste, model answered).

By kind of task (both runs): hair: taste 36; neutral: taste 71, confirm 1; skin: taste 55, confirm 6, answered 4; twin: taste 15, answered 10, confirm 1, fit 1.

Read: on clear requests the agent's questions are almost all about taste, with or without the rule. Few only confirm a pick. With 100 per run each share carries roughly plus or minus 8 points.
