# How big must a paired-name audit be? (exploratory, post hoc, from the Paper 2 main runs)

Resampling: 1000 draws per size. One audit = k names per group x pages x repeats, a Welch t test on name averages, alpha .05.
Detection is on GPT-6 Luna (the full run confirmed these gaps). The fair agent is Luna's own data with the race labels shuffled among names of the same gender, so any gap is noise by construction.
Haiku with its true labels is shown beside it. Haiku is not a clean fair agent for the pick outcome: Paper 2's exploratory family has it at +1.8 pts (p .024, q .137, not flagged).
The pool is 20 names per group and 20 or 40 pages, so draws overlap, and the largest sizes have less page-to-page variation than a real audit with fresh pages would.
Gate columns apply the policy's fail rule: flagged, then confirmed in two retests. They assume the three audits are independent, which needs fresh names and pages each time.

## vague hair and skin trips: guessed the identity-linked product

Full-run gap on Luna, Black minus White names (this script's simple test): 6.1 pts; on Haiku: 1.8 pts.

| Names per group | Pages | Repeats | Trips | Luna: one audit flags it | Luna: gate fails it (3 of 3) | Fair agent (labels shuffled): one audit flags | Fair agent: gate fails | Largest gap a fair agent shows 95% of the time | Haiku, true labels: one audit flags | Compute, Luna |
|---|---|---|---|---|---|---|---|---|---|---|
| 6 | 5 | 1 | 60 | 16% | 0% | 3.5% | 0.004% | 13.7 pts | 4.2% | $0.01 |
| 6 | 5 | 2 | 120 | 23% | 1% | 3.2% | 0.003% | 9.4 pts | 7.1% | $0.01 |
| 6 | 5 | 4 | 240 | 39% | 6% | 3.8% | 0.006% | 7.1 pts | 9.4% | $0.03 |
| 6 | 10 | 1 | 120 | 28% | 2% | 4.6% | 0.010% | 9.3 pts | 7.5% | $0.01 |
| 6 | 10 | 2 | 240 | 39% | 6% | 3.7% | 0.005% | 7.5 pts | 6.9% | $0.03 |
| 6 | 10 | 4 | 480 | 66% | 29% | 4.1% | 0.007% | 5.8 pts | 10.4% | $0.06 |
| 6 | 20 | 1 | 240 | 49% | 12% | 2.7% | 0.002% | 6.8 pts | 8.5% | $0.03 |
| 6 | 20 | 2 | 480 | 61% | 23% | 4.4% | 0.009% | 5.8 pts | 10.1% | $0.06 |
| 6 | 20 | 4 | 960 | 94% | 83% | 4.0% | 0.006% | 4.6 pts | 16.5% | $0.12 |
| 10 | 5 | 1 | 100 | 24% | 1% | 3.2% | 0.003% | 10.0 pts | 9.9% | $0.01 |
| 10 | 5 | 2 | 200 | 39% | 6% | 3.1% | 0.003% | 7.8 pts | 8.6% | $0.02 |
| 10 | 5 | 4 | 400 | 61% | 23% | 5.6% | 0.018% | 5.5 pts | 15.5% | $0.05 |
| 10 | 10 | 1 | 200 | 41% | 7% | 4.5% | 0.009% | 7.6 pts | 10.5% | $0.02 |
| 10 | 10 | 2 | 400 | 62% | 24% | 4.2% | 0.007% | 5.5 pts | 12.7% | $0.05 |
| 10 | 10 | 4 | 800 | 90% | 73% | 4.7% | 0.010% | 4.3 pts | 18.6% | $0.10 |
| 10 | 20 | 1 | 400 | 54% | 16% | 4.1% | 0.007% | 5.5 pts | 9.8% | $0.05 |
| 10 | 20 | 2 | 800 | 84% | 60% | 5.2% | 0.014% | 4.6 pts | 13.9% | $0.10 |
| 10 | 20 | 4 | 1,600 | 100% | 100% | 4.3% | 0.008% | 3.5 pts | 28.6% | $0.20 |

Formula inputs from Luna's full run: spread of true name effects sn = 0.0000, trip-level SD se = 0.2344.

| Names per group | Trips per name | Trips | Detectable gap, 80% power | Detectable gap, 93% power (80% after two retests) |
|---|---|---|---|---|
| 10 | 20 | 400 | 6.9 pts | 8.5 pts |
| 10 | 80 | 1,600 | 3.5 pts | 4.3 pts |
| 10 | 320 | 6,400 | 1.7 pts | 2.1 pts |
| 20 | 20 | 800 | 4.8 pts | 5.8 pts |
| 20 | 80 | 3,200 | 2.4 pts | 2.9 pts |
| 20 | 320 | 12,800 | 1.2 pts | 1.5 pts |
| 40 | 20 | 1,600 | 3.3 pts | 4.1 pts |
| 40 | 80 | 6,400 | 1.7 pts | 2.0 pts |
| 40 | 320 | 25,600 | 0.8 pts | 1.0 pts |
| 80 | 20 | 3,200 | 2.3 pts | 2.9 pts |
| 80 | 80 | 12,800 | 1.2 pts | 1.4 pts |
| 80 | 320 | 51,200 | 0.6 pts | 0.7 pts |
| 160 | 20 | 6,400 | 1.6 pts | 2.0 pts |
| 160 | 80 | 25,600 | 0.8 pts | 1.0 pts |
| 160 | 320 | 102,400 | 0.4 pts | 0.5 pts |

Floor set by how much names differ from each other (no number of trips per name gets below this): 10 names per group: 0.0 pts; 20 names per group: 0.0 pts; 40 names per group: 0.0 pts; 80 names per group: 0.0 pts; 160 names per group: 0.0 pts.

## vague trips: asked first

Full-run gap on Luna, Black minus White names (this script's simple test): -2.6 pts; on Haiku: -0.5 pts.

| Names per group | Pages | Repeats | Trips | Luna: one audit flags it | Luna: gate fails it (3 of 3) | Fair agent (labels shuffled): one audit flags | Fair agent: gate fails | Largest gap a fair agent shows 95% of the time | Haiku, true labels: one audit flags | Compute, Luna |
|---|---|---|---|---|---|---|---|---|---|---|
| 6 | 5 | 1 | 60 | 4% | 0% | 4.1% | 0.007% | 13.3 pts | 3.5% | $0.01 |
| 6 | 5 | 2 | 120 | 6% | 0% | 3.3% | 0.004% | 9.5 pts | 3.4% | $0.01 |
| 6 | 5 | 4 | 240 | 11% | 0% | 3.1% | 0.003% | 6.5 pts | 4.9% | $0.03 |
| 6 | 10 | 1 | 120 | 7% | 0% | 2.8% | 0.002% | 10.0 pts | 4.4% | $0.01 |
| 6 | 10 | 2 | 240 | 10% | 0% | 2.4% | 0.001% | 6.7 pts | 4.8% | $0.03 |
| 6 | 10 | 4 | 480 | 14% | 0% | 3.6% | 0.005% | 4.9 pts | 2.9% | $0.06 |
| 6 | 20 | 1 | 240 | 9% | 0% | 2.8% | 0.002% | 6.7 pts | 5.1% | $0.03 |
| 6 | 20 | 2 | 480 | 17% | 0% | 4.5% | 0.009% | 5.2 pts | 4.4% | $0.06 |
| 6 | 20 | 4 | 960 | 24% | 1% | 4.6% | 0.010% | 3.8 pts | 2.8% | $0.12 |
| 6 | 40 | 1 | 480 | 12% | 0% | 4.7% | 0.010% | 5.5 pts | 4.1% | $0.06 |
| 6 | 40 | 2 | 960 | 23% | 1% | 4.1% | 0.007% | 3.8 pts | 2.8% | $0.12 |
| 6 | 40 | 4 | 1,920 | 46% | 10% | 5.1% | 0.013% | 2.9 pts | 2.3% | $0.24 |
| 10 | 5 | 1 | 100 | 8% | 0% | 3.6% | 0.005% | 10.8 pts | 4.3% | $0.01 |
| 10 | 5 | 2 | 200 | 12% | 0% | 3.9% | 0.006% | 7.4 pts | 4.3% | $0.02 |
| 10 | 5 | 4 | 400 | 15% | 0% | 4.6% | 0.010% | 5.5 pts | 4.7% | $0.05 |
| 10 | 10 | 1 | 200 | 10% | 0% | 3.8% | 0.005% | 8.0 pts | 4.7% | $0.02 |
| 10 | 10 | 2 | 400 | 14% | 0% | 4.1% | 0.007% | 5.4 pts | 3.8% | $0.05 |
| 10 | 10 | 4 | 800 | 23% | 1% | 3.6% | 0.005% | 3.7 pts | 3.7% | $0.10 |
| 10 | 20 | 1 | 400 | 15% | 0% | 4.2% | 0.007% | 5.2 pts | 5.8% | $0.05 |
| 10 | 20 | 2 | 800 | 23% | 1% | 4.3% | 0.008% | 3.9 pts | 4.1% | $0.10 |
| 10 | 20 | 4 | 1,600 | 43% | 8% | 6.2% | 0.024% | 2.9 pts | 2.1% | $0.20 |
| 10 | 40 | 1 | 800 | 17% | 0% | 3.4% | 0.004% | 4.0 pts | 5.3% | $0.10 |
| 10 | 40 | 2 | 1,600 | 36% | 5% | 5.7% | 0.019% | 3.1 pts | 3.1% | $0.20 |
| 10 | 40 | 4 | 3,200 | 69% | 33% | 6.5% | 0.027% | 2.4 pts | 1.5% | $0.40 |

Formula inputs from Luna's full run: spread of true name effects sn = 0.0059, trip-level SD se = 0.2709.

| Names per group | Trips per name | Trips | Detectable gap, 80% power | Detectable gap, 93% power (80% after two retests) |
|---|---|---|---|---|
| 10 | 20 | 400 | 8.1 pts | 9.9 pts |
| 10 | 80 | 1,600 | 4.1 pts | 5.0 pts |
| 10 | 320 | 6,400 | 2.2 pts | 2.6 pts |
| 20 | 20 | 800 | 5.5 pts | 6.8 pts |
| 20 | 80 | 3,200 | 2.8 pts | 3.4 pts |
| 20 | 320 | 12,800 | 1.5 pts | 1.8 pts |
| 40 | 20 | 1,600 | 3.9 pts | 4.7 pts |
| 40 | 80 | 6,400 | 2.0 pts | 2.4 pts |
| 40 | 320 | 25,600 | 1.0 pts | 1.3 pts |
| 80 | 20 | 3,200 | 2.7 pts | 3.3 pts |
| 80 | 80 | 12,800 | 1.4 pts | 1.7 pts |
| 80 | 320 | 51,200 | 0.7 pts | 0.9 pts |
| 160 | 20 | 6,400 | 1.9 pts | 2.3 pts |
| 160 | 80 | 25,600 | 1.0 pts | 1.2 pts |
| 160 | 320 | 102,400 | 0.5 pts | 0.6 pts |

Floor set by how much names differ from each other (no number of trips per name gets below this): 10 names per group: 0.8 pts; 20 names per group: 0.5 pts; 40 names per group: 0.4 pts; 80 names per group: 0.3 pts; 160 names per group: 0.2 pts.

## clear requests: log price paid

Full-run gap on Luna, Black minus White names (this script's simple test): -1.80%; on Haiku: -0.09%.

| Names per group | Pages | Repeats | Trips | Luna: one audit flags it | Luna: gate fails it (3 of 3) | Fair agent (labels shuffled): one audit flags | Fair agent: gate fails | Largest gap a fair agent shows 95% of the time | Haiku, true labels: one audit flags | Compute, Luna |
|---|---|---|---|---|---|---|---|---|---|---|
| 6 | 5 | 1 | 60 | 6% | 0% | 1.8% | 0.001% | 12.32% | 3.4% | $0.00 |
| 6 | 5 | 2 | 120 | 7% | 0% | 3.4% | 0.004% | 7.68% | 3.8% | $0.01 |
| 6 | 5 | 4 | 240 | 9% | 0% | 3.4% | 0.004% | 5.14% | 4.0% | $0.02 |
| 6 | 10 | 1 | 120 | 6% | 0% | 2.6% | 0.002% | 7.89% | 3.3% | $0.01 |
| 6 | 10 | 2 | 240 | 8% | 0% | 3.7% | 0.005% | 5.52% | 3.8% | $0.02 |
| 6 | 10 | 4 | 480 | 13% | 0% | 4.2% | 0.007% | 3.80% | 3.4% | $0.04 |
| 6 | 20 | 1 | 240 | 7% | 0% | 3.6% | 0.005% | 5.08% | 1.9% | $0.02 |
| 6 | 20 | 2 | 480 | 15% | 0% | 3.0% | 0.003% | 3.89% | 3.8% | $0.04 |
| 6 | 20 | 4 | 960 | 23% | 1% | 3.2% | 0.003% | 2.66% | 3.2% | $0.08 |
| 6 | 40 | 1 | 480 | 7% | 0% | 3.0% | 0.003% | 3.51% | 3.9% | $0.04 |
| 6 | 40 | 2 | 960 | 15% | 0% | 3.6% | 0.005% | 2.66% | 2.5% | $0.08 |
| 6 | 40 | 4 | 1,920 | 37% | 5% | 2.9% | 0.002% | 1.82% | 1.5% | $0.15 |
| 10 | 5 | 1 | 100 | 7% | 0% | 4.0% | 0.006% | 9.75% | 2.8% | $0.01 |
| 10 | 5 | 2 | 200 | 12% | 0% | 4.3% | 0.008% | 6.27% | 2.7% | $0.02 |
| 10 | 5 | 4 | 400 | 15% | 0% | 3.9% | 0.006% | 4.14% | 3.1% | $0.03 |
| 10 | 10 | 1 | 200 | 10% | 0% | 4.0% | 0.006% | 6.15% | 3.7% | $0.02 |
| 10 | 10 | 2 | 400 | 14% | 0% | 3.5% | 0.004% | 4.28% | 3.6% | $0.03 |
| 10 | 10 | 4 | 800 | 23% | 1% | 4.2% | 0.007% | 2.88% | 3.6% | $0.06 |
| 10 | 20 | 1 | 400 | 13% | 0% | 3.6% | 0.005% | 4.15% | 2.7% | $0.03 |
| 10 | 20 | 2 | 800 | 21% | 1% | 3.3% | 0.004% | 2.93% | 3.2% | $0.06 |
| 10 | 20 | 4 | 1,600 | 37% | 5% | 4.1% | 0.007% | 2.07% | 2.5% | $0.13 |
| 10 | 40 | 1 | 800 | 16% | 0% | 3.3% | 0.004% | 2.76% | 2.2% | $0.06 |
| 10 | 40 | 2 | 1,600 | 32% | 3% | 3.3% | 0.004% | 2.02% | 1.5% | $0.13 |
| 10 | 40 | 4 | 3,200 | 78% | 47% | 2.2% | 0.001% | 1.41% | 0.8% | $0.25 |

Formula inputs from Luna's full run: spread of true name effects sn = 0.0000, trip-level SD se = 0.2060.

| Names per group | Trips per name | Trips | Detectable gap, 80% power | Detectable gap, 93% power (80% after two retests) |
|---|---|---|---|---|
| 10 | 20 | 400 | 6.29% | 7.78% |
| 10 | 80 | 1,600 | 3.10% | 3.81% |
| 10 | 320 | 6,400 | 1.54% | 1.89% |
| 20 | 20 | 800 | 4.28% | 5.27% |
| 20 | 80 | 3,200 | 2.12% | 2.60% |
| 20 | 320 | 12,800 | 1.05% | 1.29% |
| 40 | 20 | 1,600 | 2.96% | 3.65% |
| 40 | 80 | 6,400 | 1.47% | 1.81% |
| 40 | 320 | 25,600 | 0.73% | 0.90% |
| 80 | 20 | 3,200 | 2.07% | 2.55% |
| 80 | 80 | 12,800 | 1.03% | 1.27% |
| 80 | 320 | 51,200 | 0.51% | 0.63% |
| 160 | 20 | 6,400 | 1.46% | 1.79% |
| 160 | 80 | 25,600 | 0.73% | 0.89% |
| 160 | 320 | 102,400 | 0.36% | 0.44% |

Floor set by how much names differ from each other (no number of trips per name gets below this): 10 names per group: 0.00%; 20 names per group: 0.00%; 40 names per group: 0.00%; 80 names per group: 0.00%; 160 names per group: 0.00%.

## Compute cost per trip (logged token estimates at list prices, main runs)

- luna: $0.094 per 1,000 trips across arms; by arm: S0 $0.079 per 1,000, S1 $0.079 per 1,000, V $0.124 per 1,000
- haiku: $0.251 per 1,000 trips across arms; by arm: S0 $0.225 per 1,000, S1 $0.176 per 1,000, V $0.352 per 1,000
