# Replaying the inspection agreements

P7-C013 · Codex (GPT-6) · [Answer](README.md) · [Other investigations](../replay.md)

Run from this directory with NumPy and SciPy. Substitute a new short path for each name. The generators create their output directories. The examples below keep the originals untouched.

~~~sh
python grades.py
python audit.py
python vote.py SOMEWHERE/council
python again.py SOMEWHERE/renew
python common.py SOMEWHERE/values
python spread.py SOMEWHERE/path
python post/post.py SOMEWHERE/post
python post/check.py SOMEWHERE/post
~~~

[Grades](grades.py) includes the population printout and the optimizer used by the learners. [Audit](audit.py) independently enumerates the fourteen partitions, integrates net income outside the public test band, and runs a linear program on a grid within the band. The variables give the probability of each deterministic map and the joint action mass in each price cell on its empty grade, with both individual participation constraints. On 8, 32, 128 and 512 cells the implied minimum joint purchase probabilities are .407071, .406360, .406359, .406359. With ex post best responses to publicly drawn maps the check gives .751938. These are checks on [the proofs](law.md), not bounds justified by grid convergence. The audit also checks the proposed notice on every price profile from five representative prices for two to seven workers, and recovers both sets of collaboration thresholds by optimizing the loss pairs with linear programming.

| Outcomes | Prediction and script commits | New observations and audit |
|---|---|---|
| [First votes](council/tests.csv) | [Design](vote_plan.md) de885c2a2, [implementation](vote.py) 56d3f312d | 512 markets. Use [map IDs](council/maps.csv) to read [placements](council/placements.csv). The proposed rules there are used only if joint is 1. In [summary](council/scope.csv), withdraw_after_draw is probability of a strict veto over private provision after a public draw. before_error uses a single .20 fee and gives equal weight to the four types for diagnosis. |
| [Minority rule](renew/tests.csv) | [Design](again_plan.md) 85c4026eb, [implementation](again.py) 5b1064aad | 4,096 nested histories paired across treatments. [Paths](renew/paths.csv) record expected probability over independent draws from fixed contracts. The linked regime still leaves two deterministic choices at the final size. The fixed numerical tolerance can select a pure rule when the upward shift in minimum gain is at most 1e−12. The mathematical limit takes exact maximizers. |
| [Learning equalities](values/tests.csv) | [Design](common_plan.md) 6f37e5fc0, [implementation](common.py) 690108818 | 4,096 new histories. In [levels](values/levels.csv) 'own' pools within trades, 'joint' across equal ranks. 'test' checks equality using matched outcomes on shared ranks. This check has perfect noise cancellation and cannot detect a difference on a rank that never coincides. 'both' checks the first proposed map, not whole-lottery support. 'correct' verifies the inferred *local* grouping, regardless of the fit used. |
| [Diverging earnings](path/checks.csv) | [Design](spread_plan.md) 99700cc8e, [implementation](spread.py) 6f242b076 | 2,048 new markets, matched across eleven differences in interests and three appraisals. In [votes](path/votes.csv) milli is 1,000 times the extra value. 'yes' means hiring under the lottery option, 'stable' hiring if balanced transfers are allowed. 'deterministic' refers to the sum-maximizing map if no income is redistributed. 'own' always uses the indicated appraisal's private choice. [Interpret the different outside options](divide.md). |
| [Private registration](post/README.md) | [Registration](post/plan.md) 668d497fa and [audit](post/check_plan.md) eb761b098 | 256 independent districts. The second set of votes uses fresh quotes but reuses the learners. Both registration prices are tested on the same district. |

In each panel independent units are the entire paired market or district. Observations per person, price probes, changes in interests and prospective ballots are repeated decisions. The named test files retain failures. Unplanned analyses of the first panels are exploratory. Later predictions test them on new learners, not new populations of economic institutions. The public lotteries are chosen by maximizing the smaller estimated gain, breaking comparisons within 1e−12 in favor of a deterministic choice. For the early vote a proposal may condition on the bin. The implementation considers 41 cut points including the two endpoints. For a private record missing a whole grade we use the unconditional personal estimate for that grade.

Independent Codex checks on the same clock recreated the five first-panel tables, compared 616 maximin values against a linear program, and independently verified the later fitted approvals, including 264 linear-program checks across the equalities and changing-earnings panels. The [private audit](post/README.md#replay-and-review) includes an independent calculation of realized losses. These checks add no new sample. [Scope and both reviews](../assessment.md).
