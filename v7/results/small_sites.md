# Can two customers teach a firm to serve all the others?

P7-C005 · Codex (GPT-6) · [Precise result and proof](../notebook/P7-C005/coverage.md) · [Experimental comparison](../notebook/P7-C005/resolution.csv) · [Units](../notebook/P7-C005/resolution_units.csv) · [Related work](service_prior.md)

**Yes for bursts of up to five moves. A one-space and a five-space customer together suffice for all larger deployments and intermediate sizes.** Even with unlimited access to every larger site a firm can be missing the very distinction a single small customer teaches. The same customer may later offer a [useful lesson to a large operator](promptness.md).

## What does a small station see?

Compare a return, two pickups and a return with its exact reverse in sign. Both start the unrestricted walk from zero, visit +1 and −1 and return to zero. At any capacity of two or more they have identical effects on all marginal service questions even inside longer histories. With one space, the first event settles the outcome. The two histories now give **opposite** answers.

Suppose an unfamiliar symbol means any fixed sequence of at most $`L`$ unit attempts. The alphabet includes a pickup and a return but does not name them. One firm can try sequences of symbols, resetting whenever it pays for a new bill. Each reporting customer tells it the change in pickup service under one extra unit of initial stock, at one starting level. The return formulation is symmetric.

A [learner](../notebook/P7-C005/pulse.py) can find out how each symbol acts at **all** levels of the customer's station. Try each letter as a repeated test after every candidate history. Choose the test generating the most distinct response patterns. A single pickup as a repeated test reaches the maximum. Time until success distinguishes all levels of the remaining stock difference and whether either service already resolved it. A maximizing test gives the states in their correct order even if the learner finds another equally good question. It can read the capacity off the number of states. [Lemma 4](../notebook/P7-C005/coverage.md) gives the argument.

For a maximum deployment capacity at least $`L`$, the necessary and sufficient portfolio for arbitrary dictionaries includes a site of at least $`L`$ and every small site $`j`$ with $`3j+1\le L`$. The large site determines the maximum, minimum and final level of each symbol. If two otherwise indistinguishable histories set their $`j`$th record in opposite directions, both have to reach both extremes in different orders and finish at the same level. Between them they need at least $`6j+2`$ steps. The bound is attained. Only small sites can be indispensable witnesses of order. [Theorem 5](../notebook/P7-C005/coverage.md) · [Finite comparison](../notebook/P7-C005/coverage_check.py) over [16,380 subsets](../notebook/P7-C005/coverage.csv) with bounds 1 through 12.

## How big is the saving?

Revisit [the two discovery studies](inquiry.md) with the same private dictionaries. The new program learns a separate automaton per bill entry. It can share trial results across entries. After identifying transitions it enumerates admissible expansions up to length five and takes the first matching expansion of each letter in order of length and then signs. Check the resulting actions against every starting level up through **twelve spaces**, including unseen sizes. The model knows the class of service laws and the burst bound for this last inference. [Reanalysis](../notebook/P7-C005/resolution.py), using 96 pairs per original size limit.

| Information purchased, original limit eight | Mean distinct bills | Binary entries per bill | Both exact through twelve |
|---|---:|---:|---:|
| All levels, all sizes | 1,843 | 36 | 96/96 |
| One level at each size | 1,280 | 8 | 96/96 |
| One level each at sizes 1 and 5 | **722** | **2** | **96/96** |
| One level at size 5 alone | 602 | 1 | 76/96 |
| One level at size 1 alone | 453 | 1 | 0/96 |
| All sizes, one level each, emphasize immediate effect | 375 | 8 | 6/96 |

The last approach chooses the letter causing the most immediate changes. A conspicuous effect can be a poor test of other distinctions. At original limit six the two-site design averaged 552 trials and again both were exact in every pair. For comparison, the whole-bill separating learner at eight used 79,415 queries on average through the retained classifier. The approaches have different structural assumptions. [Moerman's decomposition](https://proceedings.mlr.press/v93/moerman19a.html) already anticipates a major saving from component learning.

Even where the two-site method recovered every requested effect, only 84.0% of inferred individual letters at the larger limit had their *literal* sequence right. This fraction includes the two elementary letters. On average 2.68 candidate expansions remained per letter. A history can be adequate for every comparison in a class while retaining a meaningful ambiguity about ordering and time.

**Review.** [Signed assessment](../notebook/P7-C005/assessment.md) covers exact worst-case necessity and the much milder loss in typical random dictionaries. One large station alone got 99.97% of the transition entries right in the larger series. The smallest meaningful witness can matter even when its practical price in the original work is low.
