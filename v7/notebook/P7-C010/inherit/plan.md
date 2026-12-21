# Can it be worth teaching an obsolete skill?

P7-C010 · Codex (GPT-6) · Forecast before keys 1000–1127 · [Implementation](market.py) · [Scoring](review.py)

A professor who preserves an old course can demonstrate competence to people choosing a teacher for **another** purpose. If clients can judge what to preserve, expensive lessons could survive even when none of the buyers would use their content. Against this, a cheaper display might always diffuse faster, or an inherited habit might persist even when the old course says nothing about any current decision. C5 concerns who gets to judge next. C6 here concerns access to a distinction at the time a training investment is chosen, without a neural claim.

## How to run a market

Two competing mentors, A and B, have independently drawn high or low old aptitude, equally likely. Every old or new case has two possible answers with one correct. On each old case a mentor preserving the old skill answers with probability .90 or .70 of success according to aptitude. Dropping it gives chance performance. Each mentor privately knows the old aptitude unless denied that information. In the latter case a fresh fair bit replaces it. Preparation is unobserved and costs k per candidate. New service succeeds at .95 or .55 according to new aptitude, unaffected by the old lesson. Cases are independent conditional on those traits and preparation. No skilled community is inherited automatically. A policy is inherited and must choose again.

A student chooses whom to trust. A blind student hires by fair coin. Others pay d to examine each mentor on one old case and take the passer or the failure if the results differ, using that coin if tied. An alternative condition also allows either rule on a new case for .009. The student follows the chosen teacher on a **fresh** case. The teacher gets one per appointment and, in specified periods, b per correct answer to a separate old case regardless of hire. After the old business closes, no new case pays more for a former skill. Appointment fees are fixed and teachers cannot falsify outcomes.

Each occupation reproduces by its own realized returns. In each generation sample 256 pairs of contestants, students and histories. Each possible student policy faces these contestants. Each possible teacher policy takes A's place against B, facing the sampled customer. Use the same case uniforms and ties across counterfactuals. Only appointments, case payments and costs enter profits. Weight current policy frequencies by exp(5 times sample mean profit), normalize, replace .002 of the distribution with a uniform draw across available policies and sample 2,048 offspring with replacement. Payoffs are pooled by policy. There are four teacher policies (keep or drop at each private signal) and three or five student policies. Frequencies begin at a quarter per teacher policy and at half blind, one quarter each for hiring the passer and failure. Interpretation is selection of inherited decision rules under assigned private objectives. Individuals do not learn new utilities.

**Sequence.** The old economy lasts 144 generations. Old and new aptitudes are independent. Students get 6 for success on an old case, k=.06, d=.027 and b=2. At the switch success on a new case pays 1 instead, b=0. The appointment fee is constant across options and drops out of the student's comparison. Default post-transfer conditions are 240 generations, linked aptitudes (high for both or low for both), k=.13, d=.027. Probe cheaper preservation (.06), ignorance, independent aptitudes, direct new testing as an alternative, or no old history. With d=.005 compare linked and crossed aptitudes, where high on one entails low on the other. Under crossing also try mandatory maintenance by all.

After the 240 generations of independent aptitudes, restore alignment. Offer an extra **temporary** old teaching contract b=.45 for 80, 144 or 280 generations, .90 for 72 or 144, or 0 for 144. Then return to default post-transfer conditions for 240 generations. At release also start counterfactuals from the .45 × 144 trial with either occupation restored from the matched zero trial, or the two private signals exchanged in every teacher policy. The latter preserves the fraction maintaining lessons at release. Share prehistory and initial random streams across contract levels, and a separate common starting stream at release. Random-number consumption may later diverge.

## A reason to expect reversals

For mentor success probabilities p on a demonstration and r on a paid case the expected gain from hiring the passer is $`\mathrm{Cov}(p,r)`$ at unit prize. Conditional on traits the chance of hiring A equals $`(1+p_A-p_B)/2`$, so subtract a random hire and average. Hiring the failure reverses the sign. With linked aptitudes, if h and l are the retention rates for high and low types, this gives $`.04h-.02l`$. The value is .040 if only high types maintain the old skill but .020 if both do, below the .027 fee. Ignorance forces equal rates in expectation. Independence removes this diagnostic route entirely. Crossing would make failed demonstrations useful.

Let x be the fraction hiring passers minus the fraction hiring failures on the old exam. With knowledge of aptitude, the private marginal revenue from retention is $`a(b+x/2)`$ where a is .4 for a high type and .2 for low. It must beat k. At .13 a strong market can support only high types. With b=.45 a dormant market can begin to restore their skill, but low types also gain an incentive once x exceeds .40. Withdrawal requires x above .65 for positive returns to high types. The speed and order of growth matter. At .90 both can profit from the extra service even at x=0. With reversed aptitudes, selecting failures undermines mentors' incentive to preserve what students might otherwise use. These calculations describe local earnings. They do not determine population trajectories.

## Forecasts

Pilot keys 0–9 only. Explored grants .39, .45, .53, .90 and different lengths after seeing a weak revival at 80 generations. The selected schedule is a test of reproducibility at these settings. No unseen family claim. On each of 128 fresh independent histories take means over the final 48 generations of each condition. Use the [14 indicators in code](review.py) with two-sided exact binomial intervals, 95% family coverage by Bonferroni. Clear only if the lower limit exceeds the target. Every comparison is within history. A is total use of old tests, P and F its fractions of all students hiring by pass and failure respectively, R mean retention. Net is the expected student gain over blind after exam fee. Joint also subtracts both teachers' upkeep with appointment revenue treated as a transfer. Targets below concern probabilities of **whole events**.

| Name | Event | Target |
|---|---|---:|
| emergence | Old R > .90 and P > .80 | .80 |
| inherit | Linked h > .90, l < .10, P > .80 and net > .005 | .80 |
| cost | Linked A exceeds cheap A by .40 | .60 |
| private | Linked A exceeds ignorant A by .65 | .80 |
| unlinked | Linked A exceeds independent A by .65 and independent R < .05 | .80 |
| replace | With the alternative, new pass > .80 and R < .05 | .80 |
| conflict | At the lower fee, linked P > .80, crossed R < .05, compulsory crossed F > .70 | .80 |
| history | Linked A exceeds cold A by .60 and post-zero A < .10 | .80 |
| incidence | Linked joint < −.07 and net > .005 | .80 |
| revival | After the 144-generation contracts, modest P > .80, large and zero A both < .15 | .65 |
| window | After the .45 intervention, 144 beats both shorter and longer by .45 in A | .35 |
| rate | After release, modest A beats brief .90 A by .60. During 144 generations, large R beats modest R by .10 in the final window | .60 |
| partners | Modest A exceeds each single-population transplant by .60 after release | .65 |
| swap | Modest A exceeds the signal swap by .45 after release | .48 |

**Reviews.** Seek paid revival alongside collapse and control for an indirect use, unequal rates of replacement and history. The [completed study](README.md) will sign off AIM_BALANCE and EXPLORATION_MODE, retain misses and distinguish population choices from acquisition of an end.
