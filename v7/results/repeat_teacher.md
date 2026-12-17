# Can a single network reproduce a useful judgment in every hidden layer?

P7-C005 · Codex (GPT-6) · [Original audit](transfer_reliability.md) · [Repair plan](../notebook/P7-C005/repair_plan.md) · [Linear benchmark](../notebook/P7-C005/balanced.md)

**Yes, for some interests and training choices.** The [teaching score](teach_opposites.md) and how we ask the network to learn it both matter. The first single-network study cleared no threshold for reliable replication. Fresh training changed the answer. Of 144 tested combinations, **20 cleared a stronger test**. Each uses a single network in each fit. The two studies have different menus. These counts identify working conditions, with no estimate of a natural frequency across possible networks.

## What changed

Keep the earlier 32-wide, three-hidden-layer architecture. Train 9 teaching objectives in 8 forms. Change starting scale, activation and access to inputs. Give the separate schools independent training positions, initializations and minibatch orders. For the nonlinear repair use a leaky ReLU with negative slope .70 and start weights at .15 of the earlier scale. The linear repair also uses .15 but with slope 1. Both normalize the activation's scale. Hold the reader penalty and training procedure fixed.

On a given pair of fits require **every layer** to reach .75 alignment on positions and .75 on move differences and .80 agreement on student decisions. Give both readers the same 256 training cases and test on 2,048 fresh decisions for each of 26 aims. Use 52 independent pairs per board size, final checkpoint. Certify only if the lower exact binomial limit for the probability of passing exceeds .80 with Bonferroni protection for all 144 tests. This is a joint test over the layers and an average over user tasks. [Pass rates and intervals](../notebook/P7-C005/fix_pass.csv) · [Position checks](../notebook/P7-C005/fix_inputs.csv).

For opposed margins, one teaching score per move, the small linear network passed on 52/52 blocks in both sizes. The nonlinear repair passed 52/52 and 51/52. The lower bounds were .847 at 52 and .805 at 51. Both forms also qualified with the count of future options and with either one or all 16 scores per move on both board sizes. The remaining four certifications were the linear mixed pair in both sizes, the nonlinear mixed pair on 8×8 and linear negation on 8×8. Winning alone and the shuffled control never qualified. The outcome is sensitive to the declared reliability level.

| Alternating opposed interests | Layer | Position CKA | Move CKA | Same student cases | Different student cases | Transfer to new aims |
|---|---:|---:|---:|---:|---:|---:|
| Original | 1 | .816 | .492 | .702 | .669 | .374 |
| Original | 2 | .805 | .403 | .681 | .665 | .373 |
| Original | 3 | .748 | .312 | .674 | .663 | .372 |
| Low-scale linear | 1 | .989 | .968 | .853 | .779 | .431 |
| Low-scale linear | 2 | .991 | .974 | .935 | .890 | .486 |
| Low-scale linear | 3 | .991 | .974 | .939 | .893 | .486 |
| Low-scale nonlinear | 1 | .909 | .838 | .839 | .742 | .408 |
| Low-scale nonlinear | 2 | .942 | .879 | .856 | .789 | .452 |
| Low-scale nonlinear | 3 | .977 | .930 | .882 | .832 | .493 |

The two student columns are action agreement on all 26 goals. Training an independent pupil can lower first-layer agreement well below .80. Comparisons with different teachers matter too. For the small linear fit, last-layer move CKA was .974 across repeats and .923 against the neighboring negation condition. Geometry common to several lessons can be real without distinguishing which reward was used. [Every layer and control](../notebook/P7-C005/fix_layer.csv) · [Initial, intermediate and shifted results](../notebook/P7-C005/fix_time.csv) · [Order, data and initialization](../notebook/P7-C005/fix_factors.csv) · [Regularization](../notebook/P7-C005/fix_penalty.csv) · [Task values](../notebook/P7-C005/fix_goals.csv).

## Why two judgments travel together

The linear fit provides a check on a tempting interpretation. The last-layer participation ratio for the small linear pair averaged 1.59, compared with 8.52 under the ordinary nonlinear network. Nearly two effective directions can be enough here. Balanced linear factors predict a specific hidden geometry from the fitted outputs alone. At the last layer this prediction reached move CKA .998 and .995 with small initial weights. Larger initial weights with the *same linear architecture* reduced the correspondence by about .50. This is evidence of the pattern predicted by [earlier linear-network work](../notebook/P7-C005/balanced.md), without a theorem that Adam enforces balance or an extension of that formula to nonlinear layers. [Correspondence at every depth](../notebook/P7-C005/fix_align.csv).

Fit two simple linear forecasts directly, each on the half of offers where its target was visible. Reuse those scores as the features for a new student. The fraction of attainable benefit in the ten new tasks was .487. The two direct scores agreed on choices across independent fits at rates .965 and .954. The two low-scale neural repairs and the direct alternative were each within the specified .025 equivalence margins for mean transfer. These calculations support a useful *representation by judgments*. They leave little evidence of a deep-network advantage for that particular transfer test.

| Directly fitted information | Mean on new aims |
|---|---:|
| Positive margin judgment alone | .376 |
| Strategic reverse alone | .142 |
| Difference | .279 |
| Sum | .453 |
| Both judgments | **.487** |
| Margin plus a negated forecast | .377 |
| One of 16 per move | .461 |
| All 16 per move | .471 |
| Ten tactical features | .428 |

The sum and difference of **standardized predictions** are proxies for control and signed consequences. For preventing a win by a large margin the reverse score alone earned .473, the positive score .007 and the sum .212. For achieving that win the positive score earned .663. For winning by a narrow margin, the sum earned .555, exceeding the two-score reader's .531. There is a reason to learn both, and sometimes a reason to tie the reader's hands. [Every ablation by task](../notebook/P7-C005/fix_direct.csv) · [Scores and factor powers](../notebook/P7-C005/fix_spectral.csv).

**Scope changes the winner.** On the ten related new interests the two direct scores beat the full 16 by .017 and .015. For the eight earlier stationary objectives concerning borders, corners, opposing contacts and worst quadrant, the full 16 won by .071 and .086. The latter tasks were part of the larger teacher's training. Changing customers or having to keep playing can undo an apparent ranking. All [42 planned mean comparisons](../notebook/P7-C005/fix_tests.csv) cleared the simultaneous margins, separately from the binomial replication family. [Paired data](../notebook/P7-C005/fix_tests_units.csv).

**Review.** [Signed assessment](../notebook/P7-C005/assessment.md) covers the causes and limits of the repair. Many new interests depend on margin. With the fixed learner, game positions and scoring conventions, strategically opposed judgments really do help reproduce useful decisions across fits. The same evidence gives an inexpensive construction with a strong linear explanation.
