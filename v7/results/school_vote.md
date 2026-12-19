# Can agreement about the best teacher hide incompatible priorities?

P7-C006 · Codex (GPT-6) · [Design and search history](../notebook/P7-C006/plan11.md) · [Proofs](../notebook/P7-C006/portfolio.md) · [Summary](../notebook/P7-C006/tables/audience_primary.csv) · [Every test](../notebook/P7-C006/tables/audience_claims.csv)

Consider three Othello teachers. C rewards future choices, L alternates two opposed strategic margin judgments, and M rotates among sixteen targets. Different clients want to use their representations for different purposes. Give the choice of school to a majority of these clients. Can we regard that group as acting for one steady end?

For these teachers **the entire ranking of the schools, for every client separately, can stay fixed while the answer changes**. The answer depends on the strengths of preferences and whether the agent can reassign just some of its pupils.

## What is measured

Use the [C005 training law](../notebook/P7-C005/pawn_plan.md) on 8×8 and 12×12 boards. These three teachers have three linear hidden layers of width 32 and small initialization. Each sees one label for a move at a time, with different label computation costs. A client gets 256 labeled choices to train a ridge reader. Its benefit is the fraction of available improvement over a fair coin recovered on 2,048 new late choices with seven vacancies. Outcomes are evaluated on exact subtrees. They are not full-game win rates.

Run 320 new, independent **pairs** per size. Each pair includes every one of 72 teachers, with two independently trained networks per teacher on separate 16,384-position banks. Cross each with three pupil training sets. Treat the whole block as one unit of evidence. [Bank checks](../notebook/P7-C006/tables/audience_checks.csv) found zero flagged overlap or leakage under the implemented symmetry test. [History units, size 8](../notebook/P7-C006/tables/audience_histories_8.csv) · [Size 12](../notebook/P7-C006/tables/audience_histories_12.csv).

**Independent learning can preserve these distinctions.** Require both board and move centered kernel alignment at least .75 and mean downstream decision agreement at least .80 on *all three layers in the same pair*. The table reports passes and ordinary mean normalized benefit across 26 downstream tasks for the last hidden layer. [All teachers and layers](../notebook/P7-C006/tables/audience_repeated.csv).

| Teacher | Pass pairs 8 | Pass pairs 12 | Benefit 8 | Benefit 12 |
|---|---:|---:|---:|---:|
| Win, same architecture | 298/320 | 74/320 | .379 | .341 |
| C, choices | 320/320 | 318/320 | .455 | .412 |
| L, opposed margins | 320/320 | 320/320 | .506 | .473 |
| M, rotating targets | 320/320 | 320/320 | .532 | .501 |
| Rotating targets, smooth network 25 | 320/320 | 315/320 | .540 | .506 |

The original pupil bank gives last-layer decision agreement .975, .945, .903 at size 8 and .965, .934, .882 at 12 for C, L, M respectively. Alignment is a statement about geometry, not neuron identities. The winner over 26 tasks need not be the best for any particular coalition. These are selected contrasts across architectures. See the [first study](../notebook/P7-C005/pawn_plan.md) for the earlier comparisons.

## A single bit of ordering is missing the strength that matters

B wants less border advantage, F more flips, N a narrow win. R wants fewer flips. Use **expected** teaching benefits as linear values of the shares of pupils sent to each school. Compare the three clients B,F,N, then change only B to R. We supply the aggregation rule. The individual teachers do not have to invent it.

| Client | First | Second | Last | Benefit of second relative to own range, 8 / 12 |
|---|---|---|---|---:|
| B | M | L | C | .623 / .600 |
| R | M | L | C | .161 / .162 |
| F | M | C | L | .186 / .110 |
| N | C | L | M | .723 / .720 |

[Measured benefits](../notebook/P7-C006/tables/audience_prices.csv) give majority order M over C over L, including M over L. Normalize each client's scale to [0,1] for the unpriced ordering. Write $`x`$ for the relative benefit of L to B or R and $`z`$ for that benefit to N. [Proposition 16](../notebook/P7-C006/portfolio.md) gives the exact distinction.

- If $`x+z\le1`$, F's own linear ranking respects every strict majority improvement on **all mixtures**. R gives this result.
- If $`x+z>1`$, **no** score, including any nonlinear score on allocations, can strictly increase at every majority approval. B gives this result. Start with L. Switch half the pupils to M with support from B and F. Switch the remaining L pupils to C with support from F and N. Now B and N both prefer going back to L. All three approvals survive a charge of .003 in original gain units per unit fraction moved.

All five planned conjunctions, including the resulting side of the boundary and the all-layer reliability tests, passed at both sizes. [Variants](../notebook/P7-C006/tables/audience_rates.csv) show the B walk also at the second layer and further horizon, but **neither** size gives it at the first layer. A single independently drawn block gives this particular charged B walk only 33.13% and 22.50% of the time. No block gives it on R. Stakes in small differences are much harder to estimate than the main pattern of learned activity.

## How common, and how much does a score miss?

Consider all 2,600 triples of the 26 objectives, keeping the three original schools. These are descriptive plug-in classifications of this roster. They are sensitive to small gaps and cannot estimate a fraction of all intelligent agents.

| Among all client triples | 8 | 12 |
|---|---:|---:|
| Free cycle possible among mixtures | 428 | 392 |
| Already visible on three individual schools | 135 | 96 |
| Hidden until mixtures | 293 | 296 |
| Best linear ordering misses over 10% of uniform directions | 158 | 120 |
| Worst optimal price error over .01 even with a coherent free ordering | 1,349 | 1,526 |

[Full counts including split banks](../notebook/P7-C006/tables/range_scope.csv). On the plane of changes, a best one-score **linear** predictor of free votes can always be found among the clients under the conditions of [Proposition 17](../notebook/P7-C006/fees.md). For uniform directions one can use the angles of their preferences. Median error within the cyclic triples is just 5.56% and 4.62%. On the selected B panels F's ordering misses 11.52% and 10.69% of free comparisons on 65,536 sampled uniform allocation pairs. Averaging client utilities misses 21.66% and 17.12%. F is perfect on R at zero fee yet misses 5.48% and 5.02% with varying charges. [Pricing comparisons](../notebook/P7-C006/tables/range_decision.csv).

## An objection from better schools

On the 26-client electorate a different three-package agenda elicited a majority on every step at each size. Yet **all 26 clients prefer one other school, 25, to every package**. On the B panel none of the 56 eligible individual schools strictly improves every client's result for a given allocation. A **mixture** can. At size 8 every position can gain for all three clients and at 12 at least the middle one can. [Linear programs](../notebook/P7-C006/tables/range_outside.csv). A constrained menu can magnify the problem.

This led to a harder question, whether the institutions can disagree on packages that are efficient even against all mixtures of the eligible alternatives. The initial numerical search found [5,124 supporting triangles](../notebook/P7-C006/tables/range_combinations.csv) in total over both sizes, but only [762 matched faces](../notebook/P7-C006/tables/range_cross.csv) with identical school and client names at both sizes. A [new test](../notebook/P7-C006/slate.md) addresses selection and the [price problem](../notebook/P7-C006/plan12.md) together.

**Review.** This experiment measures what clients value about a teacher, and how choices over such values compose. It gives a reproducible distinction at the level of expected returns for a group. A particular teacher, pupil or client has not thereby acquired an end or lost one. [Round reviews](../notebook/P7-C006/assessment.md).
