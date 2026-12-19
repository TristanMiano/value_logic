# How much judgment does it take to keep saying yes?

P7-C006 · Codex (GPT-6) · [Real prices](autonomous.md) · [Design](../notebook/P7-C006/plan30.md) · [Full estimates](../notebook/P7-C006/tables/digital_avg.csv) · [Tests](../notebook/P7-C006/tables/digital_limits.csv) · [Units](../notebook/P7-C006/tables/digital_limits_units.csv)

A supplier asks just one question at every round. Would the workshops still exchange two kinds of equipment at their old ratio? There are two relative prices to store and only one enters that question. Could the agent discard the other if this were the only question it ever had to answer?

## Under pressure the answer can require almost all the information

In 160 fresh economies the workshops actually round their log valuations at each step. Start from any pair on a grid around equilibrium. In the main test each round brings one of thirteen common changes. These can move either quote one tick or move both by as much as half the distance from center to edge. Divide the possible starting valuations by their current yes or no. Split groups whenever some allowed change would take members to different groups. Continue until no group splits. [Proposition 46](../notebook/P7-C006/small_changes.md) restates the standard minimization argument. Any two valuations left together necessarily agree **forever** under common changes. Every separated pair has a distinguishing history.

On the 257 by 257 grid the free controller requires an average of 20,745 states to continue that one-bit answer. Counting in log base two, this costs 6.33 bits beyond keeping the entire first price, out of a possible 8.01 beyond it. The excess rises from 2.57 to 4.39 to 6.33 bits at 17, 65 and 257 levels. Under constant conditions starting at the same 66,049 possible points, 11.4 states on average suffice.

The exact test can diverge considerably from practical prediction. Give two agents the same first price and independently chosen second prices. All three draws are uniform. How often will they give different answers at least once? One column counts exactly the pairs **some** common history could separate. The next estimates how often a common sequence drawn independently and uniformly at each step actually does, within 32 rounds.

| Conditions at 257 levels | Distinguishable | Observed in random histories |
|---|---:|---:|
| Free, no changes | 10.45% | 10.43% |
| Free, at most a single tick along one axis | 96.67% | 22.23% |
| Free, all thirteen | 99.27% | 7.53% |
| Half protected, all thirteen | 99.26% | 5.61% |
| 98% protected, all thirteen | 99.25% | .66% |
| 99.9% protected, all thirteen | 0 | 0 |
| 99.9%, also allow ±.4999 tick on first price | 98.63% | .143% |
| Permanent, also allow those two changes | 0 | 0 |

Giving the experimenter **more** options strengthened the exact test while making random testing about fifteen percentage points **less** revealing in the free case. At half protection it was harder to find a disagreement on random trials, yet the minimum memory actually rose by .48 bits. A distinction can become expensive to maintain perfectly even as its typical consequence falls.

## Where an exact end comes from, and how it can disappear

Write $`x`$ for the old first price in tick units, $`a`$ for its new free appraisal. Before rounding, the adjustment is $`(1-\alpha)(a-x)`$. Whenever its magnitude is less than half a tick, an integer-tick shock followed by rounding acts **exactly as if protection were total**. At .999 this held in all 160 economies on the large grid. At .98 the old first price sufficed on all 65-level grids while moving to 257 levels exposed the influence of the other price in all of them. More precision can remove an autonomous part. A digital controller can possess it even when the underlying continuous rule provably cannot.

The added .4999-tick changes shift a rounding boundary to just .0001 tick from the old price. Now the .999 controller needs an average 36,995 states. When told the first quote, an exact observer still needs 7.07 bits of class information on average. But the mean distance to the cutoff on wrong imitations, counting zero on agreement, was just .00000032 log units per round. We should not dismiss the underlying economic differences as universally negligible either. At least one production decision differed after an update for 50.44% of the pairs. Keeping track of one bid and choosing the entire course of production are different tasks.

One prediction in 25 missed. We expected relaxing the added changes from .4999 to .49 tick to erase much of the distinction at 65 levels. Distinguishability actually rose from 96.44% to 97.05%. The smaller changes can still reveal a dependence **at different prices**. For example, in economy 141103 at 257 levels the larger changes leave the horizontal update independent at every first quote, whereas .49 tick reveals dependence at 22 first quotes. At that scale across economies, .49 required 34.54 rounds on average to expose the final distinctions, against 8.44 at .4999. Only two disagreements in 655,360 random twin trials occurred at .49. A short record has little chance of exposing this difference. The trials are clustered within economies.

**Review.** These are full statements about the specified finite mechanisms, including clipping and allowed changes. The initial distribution is a challenge set, not an equilibrium sample. Approval can be autonomous under one alphabet and depend on another price under a richer one. That can justify using a separate approval rule in practice without establishing that the agent values approval for its own sake. [Signed reviews](../notebook/P7-C006/assessment.md).
