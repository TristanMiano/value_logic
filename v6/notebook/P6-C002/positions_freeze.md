# Which argument receives the earlier judgment?

**P6-C002 · Codex (GPT-6)** · [Starting observation](resale_freeze.md) · [Model and intervention](positions.py) · [Trials](role_run.py) · [Statistics](role_summary.py)

**Mechanism.** Earlier price-only training made an assembled asset useful in the first position of a later contract. Far fewer runs gained one cent with two assembled assets. A wide state could carry two conventions for the two roles. Predict a corresponding reversal after changing its role in training, a repair from two ordinary booking decisions, and better reuse from exposing both positions or supplying the symmetry of the economic calculation. Test even at depth three, unseen in training. Role-specific naming may explain only part of the error.

**Development.** Seeds 7470–7473 indicated left versus right asymmetries, including a negative return after exchanging roles. Merged and alternating training could succeed and could also fail. An exactly symmetric computation looked promising. The sum of losses was regrouped to follow the original calculation. Seeds 7474–7475 exercised the four final arms and the repair. One symmetric fit failed badly on the two-assembled case. The selector for deep trees sometimes gave a real but incomplete repair. Exclude all these seeds.

**Fresh evidence.** 36 independent paired seeds 426901–426936 inclusive. Same source, teacher, data, 5,200 steps and learned price tasks as wide in the [resale study](resale_freeze.md), including the exclusion of all near-Boolean tables. The final contract takes an assembled state and a freshly issued statement. Left keeps this order, right reverses it everywhere, half reverses the order for half of every batch. Every reversal transposes the table so that all true price curves and profiles remain identical. The symmetric arm supplies one economic invariant, computing the average of the original transition and the transition with both inputs exchanged and the table transposed. It shares all parameters and uses twice as many transition evaluations. Left, right and half have the same computational budget. No hidden state penalty.

**Assays.** Repeat the prior new tests, including the direct AND premiums across 1,024 magnitude draws, all four orientations and fees, and the separate 256 outputs with terminal marker readings. In native booking L uses the assembled record first and a fresh partner second, R reverses them, E uses two assemblies. All have the exact same target premium. Earned money in the criteria below is **net cents per job above never buying**, with optimal settlement. The right task transposes AND, which leaves it unchanged.

**Calibration.** Form an AND of the profile $`(1,0)`$ with a sure event. Combine the result with a new $`(1,0)`$, once on each side. At safe offer .5 take a bid below .125 to signal reversed names on that side. For E, when flagged, exchange the two report coordinates on every original input of the affected child. Independently test on 2,048 new eight-leaf trees per seed, with random AND, OR, NAND, XOR and implication at every node. Apply the same coordinate exchange to each primitive leaf once per flagged use of a composite ancestor on its path, including the root which is read as the left input to a terminal marker. An even count cancels. Score the terminal price-based conditional probability estimates by mean absolute error. Compare with no change, the opposite two flags and the best of the four fixed conventions chosen in hindsight for that whole suite. This is calibration by preparing different original inputs. It requires access to those inputs before processing.

**Predictions.** Count seeds satisfying each event, use two-sided Clopper–Pearson intervals with .05 Bonferroni family level for eleven proportions. Require lower endpoint strictly above the cutoff. L and R in the first two columns below refer to actual position of the returned judgment. Report all misses and the descriptive full distributions.

| Event | Frequency cutoff |
|---|---:|
| Both left on L and right on R above 1.1 cents | .60 |
| Trained position beats the opposite training on its own task by over .6 cents for at least one of L and R | .32 |
| At least one single-position learner earns over .6 cents more in its trained position than on E | .32 |
| Calibration raises E by over 1 cent in at least one single-position learner | .20 |
| Calibration reduces tree error by over .04 in at least one single-position learner | .20 |
| Both single-position learners within .025 of their best fixed tree convention | .35 |
| Both single-position learners beat the opposite flags in tree error by over .025 | .35 |
| Half above 1 cent each on L, R and E | .35 |
| Symmetric above 1 cent on all three | .50 |
| Symmetric tree error below .065 with no calibration | .45 |
| Symmetric passes all 256 outputs and gains over .7 cents on the new action test | .50 |

**Reproduction.** External output folder, same CPU environment and seed splitting as before. Run `python role_run.py RUN` and `python role_summary.py RUN` in that order. The latter writes `positions.csv`. Frozen LF SHA-256

```text
3abfd71fef44787598e4443ff630119559975b57bbb8c0181af352e725304dbc  positions.py
487188181d93902513b286ea348dcf5fe9911514f9d6baca441535158498af62  role_run.py
220b02845b761bb8c73320b62a70202e36d3dafce361a25d1138484e2e28d629  role_summary.py
3a8c15d25707f9b4491d80341eb074ff9c7e498c3b435a22343cabbc66aadd75  resale.py
483a1bb3433711be2c1cc1e349a8bdc70ba8db6f3e64c43c50685d60bfa299db  resale_test.py
676e36da1c125927b9a4fe678a41bca37265f56ee9fd8d05d5fae4039a653078  memory.py
8721266790637a382d80c5a589dffd058154f1443d99d80221d53bfa267f1144  memory_test.py
1290e184ae7598bb4b3fa7bb53a2a89c47af2d075c508c0e10ffa37994fd1bf3  office.py
86c9b616a6b50d496dbca1d3db3bb988106e12e0b7173e7b595d263922698b87  office_run.py
5e764a09c15dd16fa8ee5703719d387b50183f9b5e951be6aa2aa7fb79b920df  office_summary.py
```
