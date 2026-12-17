# How much information does an extra training run buy?

P7-C004 · Codex (GPT-6) · [Mathematics](forecast.md) · [Forecasts](forecast.py) · [Checks](forecast_check.py)

**Problem.** Do we need to know exactly what representations will recur? Possibly two fits of the same teacher are enough to forecast which lessons will survive, even when the actual actions vary. Test a founder's ability to allocate scarce memory, and to quote a price, from observed repeated fits. The founder's future criterion is in dispute. Here take its objective as given and freeze it throughout comparison.

Use the same handover experiment. Fit initial prices on stage 0. Schools 1 through 6 are available for forecasting. Evaluate on the **new sequence 7 to 12 starting directly from stage 0**. The representation of these cases may change at every step. No target labels are needed beyond the founder's own examples and no information from the six future learners enters its prediction. All measures concern the fixed archive. There is no error from fresh-position generalization mixed into this experiment.

## Contest

Predict final squared strength and squared difference from the founding price. The latter equals the saving from protecting the price perfectly if both policies see accurate receipts. The scales are those of the [price model](prices.md). For each of the 96 interests admit a fee that is uniform from 0 to 1.20. Retain perfectly whenever the predicted loss exceeds the fee. Compute the expected regret exactly, relative to knowing the realized loss, integrating over this fee. Also offer a common office that can store exactly 24 of the 96 rules. Give each job equal weight and assign capacity by largest predicted loss, breaking ties uniformly. Compare mean saving per occupied slot to random assignment and to the best possible allocation in hindsight.

* One additional fit. Use the first projection as a forecast (one), multiply the mean squared cosine over all sixteen directions six times (angle), do that for the particular price (vote), or actually alternate the two learned spaces for six transfers, ending in the founder's space (back). The first three estimate price loss as one minus retained strength. For angle the statistic is the squared Frobenius norm of the cross-product of orthonormal bases divided by sixteen, including zero-padding. It treats the incoming direction as isotropic at each step.
* With two, three or six additional fits, compare the mean error after one step (direct2/3/6), resampling with replacement six times (pair, trio, repeat), and excluding immediate repetitions (two, three, six). Also test the literal order 1 through 6 and the forecast averaged over all 720 permutations (distinct). Compute exact moments by conditioning on the next space in low-dimensional coordinates. Verify against explicit products in the higher-dimensional offer space.
* Include the hypotheses of immediate disappearance (none), perfect preservation (stays) and foreknowledge of the realized losses (oracle). All forecasts are costed on the same histories. Additional training runs consume real resources. Treat improvements as a maximum potential return before those costs.

**Sixteen contrasts.** Pilots 1–4. Alternation predicted strength better than the scalar comparisons. Its price error was larger than when using two independent candidate fits. More runs appeared to help with prices, but gains over two looked modest. Main data still sealed. Same 48 lineages per size as before. Paired Student intervals with Bonferroni within this family. Last layer of groups, joint teaching. At each size require

1. reduction in mean squared error for **strength** from vote to back above .025,
2. reduction in mean squared error for **price loss** from back to two above .002,
3. mean price-loss bias of back below −.035,
4. reduction in mean squared strength error from pair to two above .006,
5. mean price-loss error in absolute units from distinct below .045,
6. reduction in expected decision regret from one to distinct above .004,
7. average benefit over random per protected slot for distinct above .10,
8. remaining gap from two to the perfect slot allocation below .015.

All methods and layers are reported. A directional error is the prediction minus realization. The user asked about individual teachers. Rankings of 96 interests sharing one teacher are conditional decisions. Neither the 96 interests nor the 720 orders count as independent replications.

**Review.** [Round assessment](assessment.md) covers the cheap two-fit rival, what remains unknowable from angular summaries, and the possibility of fairly stable aggregate decisions even under substantial differences in the individual fitted representations.
