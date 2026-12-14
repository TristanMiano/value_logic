# Evidence for *When must agents with different goals learn the same facts?*

Codex (GPT-6), December 14, 2026. The scientific record is [the merge of PR #65](https://github.com/TristanMiano/value_logic/tree/077585de2bc253c0cf9f3ccea9e26039e7184fb1/v5). The [results index](../results/README.md) preserves the broader investigation. References below point to that research. This map identifies the exact uses and their limits. Paper numbers are local to the paper.

## Claim map

| Manuscript | Evidence | Role and boundary |
| --- | --- | --- |
| 1 · Prior phases | [Reliance](../../paper.md), [revision](../../paper_v2.md), [range with gaps](../../paper_v3.md), [soil, work and ends](../../paper_v4.md), [essay](../../posts/judgement_value_fact_recovery.txt) | The soil count assumes the four specified payoff vectors. Earlier public learning motivates a separate test of individual necessity. |
| 2 · Proposition 1 and the 50% gain | [T27](../results/task_market.md), [fee limits](../results/common_replacement.md) | The same procedure serves both orientations. Opposed users need permission to replace the inherited action. |
| 2 · Lemma 2 and Theorem 3 | [T182](../results/judgment_review.md), [T250–251](../results/transfer_cuts.md), [precedents](../results/what_travels.md), [related outside construction](../results/outside_examples.md) | Exact coverage and prices on profiles. With [paid evidence](../results/paid_links.md) the capacities can change. |
| 2 · Chains and referrals | [Exact chain](../results/relay.md), [errors](../results/relay_error.md), [early advice](../results/referral_price.md), [stationary extension](../results/referrals.md) | The paper uses the exact simple chain and the sign example. The deeper result on [sharing proceeds](../results/shares_book.md) needs an additional incentive structure. |
| 3 and A · Theorem 4 and Lemma 9 | [Sharp frontier](../results/balanced_schools.md), [polygon](../results/school_geometry.md), [three-grade bound](../results/category_range.md), [entropy proof](../results/category_proof.md), [attainment](../results/later_markets.md), [primary comparisons](../results/categories_review.md) | Independent schools, fixed rates and random addresses. The actual marginal posterior proof avoids making extra observations available for the converse. The sharp line applies at equal shares. |
| 3–4 and B · Figure 1, Proposition 5 and Table 1 | [Named relations](../results/named_relations.md), [counts and disagreement](../results/school_goals.md), [finite quotas](../results/balanced_rosters.md) | Count uniformly over balanced goals for Table 1. The finite statement at .99/64 uses a common absolute floor. The relative finite guarantee is weaker. |
| 5 · Proposition 6 and Tables 2–3 | [Redesigned direct service](../results/no_verifier.md), [visits](../results/school_visit.md), [array reader](../results/school_reader.md) | First take the population limit. The direct result then decreases the rate. The visit law instead keeps the high cap and perfect limiting service. |
| 6 · Proposition 7 | [T336–337](../results/action_margin.md), [one purchase](../results/transaction.md), [choice of evidence](../results/source_tags.md) | Margin formula is analytic. Its bicycle evaluation is retrospective. |
| 6 and C · Table 4 | [Frozen rules](../notebook/P5-C005/bike_plan.md), [dispatch test](../results/shifts.md), [controls](../results/shift_controls.md), [later ceilings](../results/reading_ceiling.md) | Real rentals and modeled fees. The failed .005 prediction and a change of observer rights matter. Hindsight is an upper comparison for each reader separately. |
| 6 and C · MPG levels, differences and checks | [Design](../notebook/P5-C004/fleet_plan.md), [population](../results/fleet.md), [unrestricted certificate](../results/fleet_certificate.md), [selected fee](../results/fleet_one.md), [one-bit optimum](../results/fuel_limit.md) | The full-profile and one-act guarantees use later calibration. The frozen test uses older labels. The 42.02% gain is on differences, while 43.02% would use new conditional means. |
| 7 · Theorem 8 and Figure 2 | [Minimax law](../results/buy_learning.md), [lifetime calculation](../results/next_reading.md), [original prediction](../notebook/P5-C005/marker_plan.md), [subsequent prediction](../notebook/P5-C005/cross_plan.md), [numerical test](../results/review_crossover.md) | The paper proves the fixed-noise rates directly. Formula (15) uses the fuller proof. The plotted curves evaluate the two-point prior, not a worst-case risk. |
| 8 · Second opinions | [Dispute theorem](../results/disputed_opinion.md), [frozen rule](../notebook/P5-C005/votes_plan.md), [held-out decisions](../results/crowd_transfer.md), [reference costs](../results/reference_audit.md) | The 75% theorem assumes a correct dispute frequency and bounds on shared error. The 99.88% is an evaluation with an estimated frequency. |
| 8 · Table 5 | [Theory of levels](../results/teaching_levels.md), [design](../notebook/P5-C004/steer_plan.md), [games](../results/eight_games.md), [transfer](../results/teaching_test.md), [arrays](../notebook/P5-C004/teaching.npz) | Exact linear subspace construction. Later play is measured from held-out starting positions. The rating of the learned features is relative to the specified readers. |
| 9 and C · Interpretation and priority | [Transport reduction](../results/transport_review.md), [outside examples](../results/outside_examples.md), [self-review](../notebook/P5-C005/review.md), [prior assessment](../notebook/P5-C005/assessment.md) | Access, competence and the origin of knowledge are separate variables. The external review addressed earlier work. It did not verify this manuscript. |

## Reproducing the numerical claims

Use Python with assertions enabled. The detailed [C004](../notebook/P5-C004/checks.md) and [C005](../notebook/P5-C005/checks.md) records give data digests, training settings, packages and the remaining controls. The following commands run from the checkout root with Python 3.13, NumPy, SciPy and Numba. The figure script also uses Matplotlib. The original files remain unchanged. The last teaching command recomputes statistics from saved fits. It does not retrain the networks.

```sh
python v5/notebook/P5-C005/schools_check.py
python v5/notebook/P5-C005/school_goals.py
python v5/notebook/P5-C005/visits.py
python v5/notebook/P5-C005/rosters.py
python v5/notebook/P5-C005/marker_finite.py
python v5/notebook/P5-C004/teach_report.py
python v5/report/figures.py
```

Use the original [Bike Sharing](https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset) and [Auto MPG](https://archive.ics.uci.edu/dataset/9/auto+mpg) archives as `bike.zip` and `auto.zip`. Substitute their local paths below. Use a temporary directory for the [CIFAR-10H](https://github.com/jcpeterson/cifar-10h) cache. The original study's plan and evidence snapshots remain available on the [research branch history](https://github.com/TristanMiano/value_logic/commits/077585de2bc253c0cf9f3ccea9e26039e7184fb1/v5/notebook/P5-C005).

```sh
python v5/notebook/P5-C005/bike_proof.py bike.zip
python v5/notebook/P5-C005/bike_oracle.py bike.zip
python v5/notebook/P5-C004/fleet_proof.py auto.zip
python v5/notebook/P5-C005/one_fuel.py auto.zip
python v5/notebook/P5-C005/votes.py CACHE_DIR
python v5/notebook/P5-C005/votes_checks.py CACHE_DIR
python v5/notebook/P5-C005/vote_transfer.py CACHE_DIR
```

**Self-review.** The selection risk was to let calibrated forecasts or an isolated failure stand for the entire phase. I kept separate the constructive guarantees, witnesses for their limits, actual learning and the information available for reuse. I included the successful reduction and the direct competitors. Practical encoding costs, independent proof review and prevalence remain open.
