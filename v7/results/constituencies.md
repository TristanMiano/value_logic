# Can we measure a direct interest while the pressure stays on?

P7-C006 · Codex (GPT-6) · [Matched changes and impossibility](../notebook/P7-C006/ballot_match.md) · [Prior work](../notebook/P7-C006/choice_prior.md)

A quarter of a profession may lose the right to enroll people who can serve but cannot themselves use the service. Is there a direct reason to preserve their enrollment? The price [the whole profession will pay](coalition.md) could reflect enormous downstream benefits. Turning off those benefits may destroy the setting in which the question makes sense.

**Ask the affected quarter, then the whole profession, about preserving exactly the same quarter.** Suppose both constituencies have the same service exposure per potential provider-only position. Their prices per such position are $`A+H`$ and $`A/4+H`$, where $`A`$ is the private gain net of enrollment costs and $`H`$ the common benefit of keeping service available. Multiply the price difference by four thirds. This identifies $`A`$ even when service dominates both prices and nobody can forecast it. Under a fixed gross credit per person enrolling, uniform costs and threshold $`x>0`$, the gross credit is $`A/x+x/2`$.

That conclusion depends on which effects accrue to whom. It isolates the value *assigned at the point of enrollment* in this design, including any unmeasured consequence falling the same way. The rule may have been acquired for any reason. The two prices provide no evidence by themselves of permanence.

## Why question design can matter more than data volume

Ask each constituency about preserving **all of its own** providers instead. If every possible electorate covers at least a quarter, a service bottleneck can exhaust its effect by the first quarter. Every such price, for every scope and every fee, then agrees exactly with a fixed private credit and no service effect. All current enrollment decisions can also agree. [Proposition 52](../notebook/P7-C006/ballot_match.md) constructs such a pair even with identical current service. In 96.77% of trial settings the pair could use the exact positive operating bid as the credit under our bound on service losses. The other markets were retained with a capped credit. Equally weighting the two accounts leaves at least **46.79%** private purchase error for any shared forecast from those records alone.

We took inherited 16-unit rules after 3,072 generations in 128 new histories and applied explicit assessment rules to 512 new markets per history. In the main mixed case, half the service response follows the original technology and half a bottleneck. Private credits range from zero to the full bid in five equally likely steps. Fees and rebates locate each price in ten binary questions. Each method has two prices. A wrong choice means approving retention at .01 when the exact account would decline or conversely.

| Service, exposure and question | Private error | Error on a further public vote |
|---|---:|---:|
| Original technology, ordinary size extrapolation | 0.76% | 0.61% |
| Original technology, same change | 1.11% | 1.43% |
| Mixed, ordinary size extrapolation | 38.11% | 5.02% |
| Mixed, same change | 1.17% | 0.24% |
| Mixed, same change, affected quarter has 2.25 times average stake, ignored | 60.88% | 0.14% |
| Same with known stakes | 4.37% | 0.14% |

With equal exposure the mixed-case improvement saved .00869 [.00779, .00960] per position. The last two rows explain a danger of validating the inference with another successful forecast. Take affected and whole prices $`B,G`$. Each of the three otherwise identical unaffected districts earns $`(4G-B)/3`$. Consequently a vote including the affected district and any one other has price $`(B+2G)/3`$ **regardless of the split** inside $`B`$. That third constituency tells us almost nothing new about the contested hypothesis. Knowing relative stakes helps, with remaining error from dividing imprecise price differences. [Plan 36](../notebook/P7-C006/plan36.md) · [All prices](../notebook/P7-C006/tables/ballot_match.csv) · [20/20 simultaneous margins](../notebook/P7-C006/tables/ballot_tests.csv).

## Unknown exposure need not be fatal

Use six districts. Each takes a turn as the target of an enrollment change. Ask its residents and every pair including them. Doubling a joint price and subtracting the home price gives the neighboring district's stake. Suppose service reaches districts through one or two common channels. The matrix of service valuations then has low rank, and only the diagonal also contains direct prices. With sufficiently independent rows and columns elsewhere, **predict the missing service diagonal from the off-diagonal prices**, then subtract it. This uses standard matrix completion. The choice of questions supplies its observations.

In 128 further histories with two simulated service channels and no exposure data, private errors were as follows. One bisection is one yes/no comparison per price. The adaptive rule changes to two channels only if a two-by-two determinant clears a bound on quantization error.

| Bisections | Assume equal stakes | One channel | Two, first pivot | Two, strongest pivot | Adaptive |
|---|---:|---:|---:|---:|---:|
| 10 | 10.47% | 7.34% | 9.60% | 5.48% | 6.91% |
| 14 | 9.62% | 5.18% | 2.75% | 0.26% | 0.40% |

When the channels were nearly aligned, fitting two at ten bisections cost .34 percentage points over fitting one. The simultaneous interval [.173, .508] in percentage points missed our lower target of .20. At fourteen bisections two regained the advantage. **Local service** remains a deeper limit. Moving .6 of the bid from a private credit to a service affecting only the very same district leaves every observation unchanged. At fourteen bisections the same two-channel prediction made 0.75% versus 87.00% private errors under these constructed readings. Here the service-only counterfactual also removes the local benefit. [Plan 37 and algebra](../notebook/P7-C006/plan37.md) · [Results](../notebook/P7-C006/tables/district_read.csv) · [15/16 margins](../notebook/P7-C006/tables/district_tests.csv).

**Review.** The learned controllers set the bids. The ballots, credit assignments and local ambiguities are controlled interventions on the rules for judging them. We have tested identification with exact deterministic replies at limited precision. Actual learned agents may change beliefs or learn a different rule when given a different constituency. The promising experiment is to separate who acts, who experiences the consequences, and who judges, then look for variations that predictably break a proposed account. [Signed reviews](../notebook/P7-C006/assessment.md).
