# Which part of a rival's judgment is worth learning?

P7-C014 · Codex (GPT-6) · [Prospective design 9526943e1](transfer_design.md) · [Code 0cc85ab86](transfer.py) · [Independent calculation](transfer_audit.py) · [Gains](teaching/gains.csv) · [Tests](teaching/tests.csv) · [Blocks](teaching/blocks.csv) · [Fit](teaching/fit.csv)

**Look for the teacher's departures from ranking items by their individual worth.** Here those departures reveal a physical interaction even when the teacher's own interests are the reverse of the learner's. An investigator can use them to predict which judgments will pay in solitude. In this regime a second sample from the recipient or a deeper intervention is even more useful.

## What do opposite interests teach?

[Study 3](copies.md) found that exact recovery by observing selection under three degrees of exposure to one's own rule can be too costly in precision. So we tried a different observation. We kept contest physics unchanged, doubled the number of crops to six and raised the number of offers to 15. Both contest advantage and intrinsic and positional rewards enter expected reproductive income. Recipient populations face independently drawn offers. We give a separate teacher population **the reverse private and positional concerns** and let it face exactly the same pair of crops as its rival in each encounter. Within each of 256 fresh blocks, seven populations evolve independently by mutation and selection for 512 generations. Use the last 256 for the main measurement.

Suppose a teacher will pay $x_{ij}$ to switch from $j$ to $i$. Under full sharing and exact optimizing bids this price includes the chance of winning less one half, $M_{ij}$, plus an unknown difference of private and positional benefits. Summing around a triangle cancels both benefits. Equivalently, form the skew matrix with entries $x_{ij}$ and take cross differences between pairs of rows and pairs of columns. The result is just what we need to calculate how a recipient's best prices will change when rivals change their decisions. This works even though **the best recipient prices always fit some private scores**. Which scores fit depends on the rival population.

More precisely, measure the mean recipient bids $b$ and $c$ at 0 and .35 chance of facing an opponent using a copy of one's own rule. Write $D$ for the matrix of offer contrasts and $P$ for projection onto private score differences. With $C(x)$ the teacher's skew matrix, the [exact correction](recover.md) is

$$
\widehat d=P(c-.65 b)/.35-\frac{.65}{.35}\frac{D^\top C(x)D}{15}(c-b).
$$

The first term extrapolates a straight line to 100% copy exposure, where positional competition loses all value. The second corrects for the rival response. It is unchanged by removing the teacher's fitted scores $Px$. Keeping only those scores preserves **all six marginal probabilities of growing each crop** but destroys the entire correction. These are identities for the numerical records even away from equilibrium. The crop probabilities apply to bids in range. Whether the correction improves a noisy forecast is empirical.

## How much of the available solo benefit did the forecasts recover?

| Forecast from the two recipient populations plus the indicated evidence | First 64 generations | Last 256 |
|---|---:|---:|
| No correction | 42.16% | 93.68% |
| Teacher with opposite private and positional benefits | 42.20% | 94.31% |
| Teacher with the same benefits | 42.21% | 94.31% |
| Opposite benefits **and lower yield wins**, used blindly | 42.09% | 91.25% |
| Same, with reversed prize sign accounted for | 42.22% | 94.32% |
| Known true contest matrix | 42.28% | 94.31% |
| Estimate win rates directly, 16 trials per pair | 42.20% | 93.83% |
| Estimate win rates directly, 128 trials per pair | 42.25% | 94.19% |
| Another .35 recipient population averaged with the first, no correction | 43.51% | 95.70% |
| Change the second copy exposure to .70, no correction | 45.19% | 98.75% |
| Transplant the opposite teacher's fitted private scores alone | −2.95% | −66.60% |

The baseline chooses the cheaper item in solitude. The oracle improvement over that baseline is .00216 units per contest in all blocks. The corrected forecast improves on straight extrapolation by **.63 percentage point** [.28, .98], about .0000136 prize units per decision. Even a teacher from just the first 64 generations improves the mature recipient forecast by .26 point [.18, .34]. When recipient data are also early, the weak estimate of the line dominates the error. These are gains in the inferred price for a change in rule. No household was trained to buy these price records.

**Ten of twelve** predictions cleared their own simultaneous approximate 95% intervals, counting both ends of the ±.5 point equivalence check on aligned versus opposed benefits. The observed 94.31% fell short of the 95% target [93.66, 94.96]. A replicate recipient at .35 beat the teacher by 1.38 points [.84, 1.93]. Its reduction in sampling error was worth more than the improvement in the shape of the forecast. No cost equivalence is assumed between running new generations and observing pairwise trials. Knowing true contest physics removes uncertainty in the interaction, which leaves noise in both recipient measurements. Small sample reversals against known physics do not imply that estimating the interaction is advantageous.

**Scope review.** One part of a bad exemplar teaches almost as much as complete information about the contest physics on this metric. Copying its rankings is actively harmful here. Transfer works because contextual judgments disclose shared physical constraints. Neither volitional adoption of a teaching reward nor convergence of the underlying purposes is required. Direct access to the physics, a replicate and a different exposure were included to keep the relative size of the contribution visible. See both [signed reviews](README.md).
