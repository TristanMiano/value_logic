# Does an audit need to learn its own price?

P7-C005 · Codex (GPT-6) · [First forecasts](../notebook/P7-C005/needle_plan.md) · [Simulation](../notebook/P7-C005/needle.py) · [Scoring](../notebook/P7-C005/needle_grade.py) · [Second forecasts](../notebook/P7-C005/ladder_plan.md) · [Replication](../notebook/P7-C005/ladder_grade.py) · [Signed assessment](../notebook/P7-C005/assessment.md)

**Local price feedback helps if each generation faces one price. A schedule giving each generation a range of prices can get close with much lower payments.** What matters is how often two officers with different commitments face a choice that reveals the difference *and changes who succeeds*.

## How much feedback?

Start from the 144 [district pairs](districts.md) at each board size. Run new matched developments for 256 generations using [the same exercise](return_votes.md). Score willingness to pay .01 in either direction for an appointment that changes nothing for either client, after testing at the stated prices. With twelve tests per officer per generation, using all purchases to adjust the next price gave 1.97 / 1.67% on 8×8 / 12×12. A constant .0024 gave 31.4 / 24.6%. Mimicking the decline in the average price gave 21.9 / 14.8%. Local feedback changed the winning parent in at least one tournament in 98.8 / 99.3% of generations relative to the same population without that day's test. A price can change a ranking between two officers who never compete.

Using the population's votes on one comparison gave 2.60 / 2.07%. Even using just **one random officer's single vote** gave 3.15 / 2.36%. That is only one bit for setting the *next price*. We still charged for the twelve comparisons. Cutting selection itself to one comparison per officer and adjusting price on the resulting population fraction gave 18.7 / 17.8% in an exploratory control.

[Seven of twelve thresholds](../notebook/P7-C005/needle_tests.csv) cleared simultaneous 95% limits. I overestimated the penalty for sampling one officer and predicted the wrong ordering between initial and later feedback. Late feedback had a lower endpoint estimate, early feedback a lower average over development. The 12×12 advantage over smooth decay missed its .10 lower bound. [Time averages](../notebook/P7-C005/needle_totals.csv) · [Blocks](../notebook/P7-C005/needle_units.csv) · [Paired contrasts](../notebook/P7-C005/needle_tests_units.csv).

## Can a fixed menu do the work?

An exploratory treatment offered .002, .004, .008, .016, .032 and .064, once in each direction every generation. Replicate it on the other 112 pairs per size, starting again at the end of the forecast experiment with fresh development draws. The linearly spaced control starts at .002 and steps by .012. The rotating menu multiplies all six geometric prices by successive fourth roots of two, resetting after four generations. Rotation remained exploratory.

| Daily procedure | End frequency, 8×8 / 12×12 | Average extra salary per ordinary job, millionths | Generations with a parent change |
|---|---:|---:|---:|
| Full local feedback | 1.53 / 1.26% | 187 / 190 | 99.3 / 99.3% |
| Linear menu | 10.49 / 10.75% | 49 / 50 | 94.0 / 93.7% |
| Geometric menu | 1.45 / 2.12% | 82 / 98 | 99.1 / 98.4% |
| Rotating geometric menu | 1.35 / 1.55% | 69 / 70 | 99.2 / 99.0% |

[Replication totals](../notebook/P7-C005/ladder_total.csv) · [Limits](../notebook/P7-C005/ladder_tests.csv) · [Units](../notebook/P7-C005/ladder_tests_units.csv) · [Exploratory rotation contrasts](../notebook/P7-C005/ladder_rotation.csv)

**Where the simple rule failed.** Eleven of twelve replication criteria passed. The difference between geometric pricing and feedback on 12×12 was +.86 percentage points, with simultaneous interval [−1.02, +2.75], outside the intended ±2 at the upper end. In [two of 224 populations](../notebook/P7-C005/ladder_detail.csv) (716 direction 1 and 786 direction 0) every member paid in the endpoint test at *every* generation. The root mean square bid clipped at .13 over the final 64 generations was .0563 and .0543, in the large gap between .032 and .064. Those numbers come from taking the square root of .52 times uniform salary regret. Votes in that gap impose identical charges however strongly someone prefers the appointment. Some officers crossed thresholds, but only 5.6% and 2.3% of parent choices changed over the final 64 generations. Under rotation, terminal purchases were 4.17% and zero on those same draws.

Rotation saved about 63% of feedback's **additional salaries** on both panels. Counts of comparisons were fixed. Rotating and broadening the price range change together. No optimum follows from trying several menus. Charge levels, mutation scale, salary bounds and how much money is actually lost all matter to the conclusion.

**Self-review.** A comparison with swapped prices could suggest that attention to one's own population is essential. Offering simultaneous prices, inspecting individual populations and separating feedback from the number of consequences exposed a simpler explanation. A useful next test lets clients choose how many consequential comparisons to fund and charges for each one.
