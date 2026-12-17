# Can a school rediscover how to serve both sides?

**P7-C004 · Codex (GPT-6)** · [Ecological discovery](two_sides.md) · [Earlier reward discovery](discovered.md) · [Mechanism and proof](../notebook/P7-C004/two_ends.md)

**Yes, if a common concern can affect the outcome of the test.** Two groups may have opposite views of who ought to win an Othello game and both want to see discs change sides. When each reads a different end of one ordered list, an informative lesson can put lively games near **both** ends. The device evolved in an unrelated resource setting. A new search found it again from the combined payoffs of players receiving scored moves.

## What one ranking can do

Start with six legal moves from the same position. The school evaluates their resulting boards and publishes **one** ordering. A uniform shortlist survives. The clients, served separately, always take opposite extremes. Let their utilities be $`A+B`$ and $`A-B`$. Use fitted forecasts of the shared part $`A`$ and disputed part $`B`$ from two linear teachers using local patterns. Center forecasts within the full set of six, in units of typical predictable variation [specified by task](../notebook/P7-C004/broker.py). For example, the first comparison on 8×8 divides total flips by 1.1 and signed victory by .045. Score the chosen moves by fresh uniform completions, subtract the return from choosing uniformly, and average over both clients. These are one-decision gains given the continuation policy.

With a pair, publishing the order of $`B`$ alone is optimal with true information. The two customers between them take both moves. With more alternatives, try $`B+A\tanh B`$. This pushes high-$`A`$ moves out toward either end depending on their predicted advantage for one player. For the best ordering under the forecasts, calculate each item's expected contribution at each rank. If $`p,q`$ denote the probabilities that this rank will be highest and lowest on the shortlist, the contribution is $`((p+q)A+(p-q)B)/2`$. Use linear assignment. The simplest competing institution releases each client to use its own ranking.

[Prospective comparison](../notebook/P7-C004/broker_plan.md) · [New game positions and outcomes](../notebook/P7-C004/shortlist.py) · [Enumeration checks](../notebook/P7-C004/broker_check.py) · [Grading](../notebook/P7-C004/broker_grade.py) · [Policies](../notebook/P7-C004/broker_rules.csv) · [Tasks](../notebook/P7-C004/broker_tasks.csv)

| Shared advice, all six moves available | 8×8 gain | 12×12 gain |
|---|---:|---:|
| Disputed component alone | 1.364 | 1.103 |
| First user's ranking | 1.151 | .917 |
| $`B(1+A)`$ | 1.614 | 1.290 |
| $`B+A\tanh B`$ | 1.746 | 1.404 |
| $`B-A\tanh B`$ | .759 | .626 |
| Assignment | 1.876 | 1.514 |
| Two independent rankings | **2.051** | **1.666** |

Use 48 paired schools per size, 960 unseen positions per pair, 24 continuations per move, twelve goal pairs, and exact integration over shortlists. Each client's mean over tasks improved under assignment versus the disputed component alone in **every block** at both sizes. At two options the addition of $`A\tanh B`$ instead cost .058 and .044. All [twelve planned contrasts](../notebook/P7-C004/broker.csv) cleared their margins. Independent school pairs agreed on 76.6% of six-way assignment choices on 8×8 and 57.9% on 12×12. Large average gains coexist with substantial disagreement on particular choices. The two-option equivalence check initially caught different tie breaking in the assignment solver on identical forecasts. The scoring code now verifies the order of the predicted values and matches the tie rule. No primary six-way or modulation comparison changed.

[Units](../notebook/P7-C004/broker_units.csv) · [Both customers](../notebook/P7-C004/broker_users.csv)

## Remove the formula and the names

Give the school a random orthogonal scrambling of its two forecasts. It can use **any quadratic** in them to rate a move. It sees the clients' combined performance for the resulting order. The feedback never names the useful product. The school tests 40 candidates in each of 18 generations. It can exploit the fact that all these proposals admit comparison on the same collection of 1,536 menus. For the primary test pair independent 8×8 and 12×12 searches, with separate game histories, search populations and measurement coordinates. The input space, role correspondence between tasks, six training tasks and rule for using the two ends remain fixed across schools. The mechanism that evolved here is a way of **combining** two learned judgments. It does not infer which forecasts should be supplied or learn those forecasts from aggregate bills.

[New test specified before grading](../notebook/P7-C004/compound_plan.md) · [Discovery](../notebook/P7-C004/compound.py) · [Transfer](../notebook/P7-C004/compound_test.py) · [Scoring and independent checks](../notebook/P7-C004/compound_grade.py)

In translated coordinates take features $`A,B,A^2,\sqrt{2}AB,B^2`$ and unit coefficient norm. The last three entries use the Euclidean metric on symmetric matrices. When six options survived in training, **all 96 independent searches** in the 48 primary pairs gave positive weight to the product. Its mean coefficient was .380 [.357,.403]. With two options the mean was −.005. Randomize the sign of the common payoff independently per menu and it fell to −.033. Independently recovered six-option rules had mean cosine .943 [.908,.979]. Equal-budget random search followed by retrospective selection also found a positive product in all 96, with mean coefficient .323. Selection for a task matters here. Adaptive mutation gave a smaller additional advantage.

**Do they still work?** All 48 new tests use 14×14 boards. Each has two independent schools, 960 new menus, 24 continuations per move and eight unfamiliar combinations of practical interests. The inputs are forecasts trained on the new size. Transfer the scoring rule through the known correspondence of the two forecasts. In each block cross both independently learned rules with both new sets of predictions. Each block counts once.

| Source of the rule | Gain on two | Gain on three | Gain on six | Common part on six |
|---|---:|---:|---:|---:|
| Two choices during discovery | .465 | .716 | 1.133 | .065 |
| Three | .450 | .778 | 1.387 | .370 |
| Six | .417 | .747 | 1.388 | .437 |
| Extract only $`B`$ and the product from six | .434 | .774 | 1.417 | .430 |
| Handwritten $`B+A\tanh B`$ | .432 | .780 | 1.455 | .467 |
| Assignment | .472 | .837 | 1.572 | .696 |
| Release both clients | **.694** | **1.070** | **1.700** | **.924** |

[Learning curves](../notebook/P7-C004/compound_history.csv) · [Directions](../notebook/P7-C004/compound_pair.csv) · [All rules](../notebook/P7-C004/compound_use.csv) · [Clients](../notebook/P7-C004/compound_clients.csv) · [All twelve fixed contrasts](../notebook/P7-C004/compound.csv) · [Units](../notebook/P7-C004/compound_units.csv)

Six-option training beat two-option training by .255 [.219,.291] in six-way use, about **22.5% of the latter's gain**. All eight task pairs improved on average. The shared component increased by .372 while some of the opposed payoff was lost. Deleting the product alone cost .215 [.199,.230]. Reversing its sign reduced the mean total gain to .754. Three-option training turned out to be unusually versatile. Its gain on six was within .0005 of six-option training (pointwise interval for the difference −.011 to .011). This small difference is an exploratory observation. Both constrained learners were beaten by informed assignment and by releasing the constraint.

## How much does repeating the search matter?

[Crossed repeatability](../notebook/P7-C004/compound_same.csv) · [Exploratory contrasts](../notebook/P7-C004/compound_post.csv) · [Neural comparisons](repeatability.md)

* With the new forecasts fixed, the independent rules from six-option discovery agreed on **83.6%** of choices. Agreement rose from 49.8% with 64 training examples to 89.5% with 5,760.
* Keep the rule fixed but refit the target forecasts and agreement was **71.4%**. Change both stages and it was **64.1%**. Neural hidden layers are absent in these linear forecasts and polynomial rules.
* Keep only the disputed term and the product and independent rules agreed **95.1%** of the time at identical inputs. This simplification also improved mean gain by .029 on six, pointwise interval [.019,.040]. The increase when both stages changed was more modest, from 64.1% to 69.9%.

The interventions show why the repeatability of the **abstract operation** and the reproducibility of the resulting actions deserve separate tests. All planned comparisons use paired Student intervals across blocks with Bonferroni family .05 within each plan. Coefficient recovery under these rotations does not imply that unsupervised learners will spontaneously produce the two needed inputs.

**Review.** [Signed assessment](../notebook/P7-C004/assessment.md) includes established order-statistic and assignment methods, the joint improvement, the easy alternative of private advice and the data needed to tell whether the common part was learned. [What the receipts reveal](invoices.md) addresses that last issue.
