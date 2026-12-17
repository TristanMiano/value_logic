# Can a teacher be accurate in expectation and useful on the next job?

P7-C005 · Codex (GPT-6) · [Benchmarks](disclosure_prior.md) · [Calculation](../notebook/P7-C005/price_code.md) · [Prospective design](../notebook/P7-C005/quote_plan.md) · [Estimator](../notebook/P7-C005/quotient.py) · [Checks](../notebook/P7-C005/price_test.py)

**Yes. Let the pupil know the price, and choose prices using what is already visible on the board.** One-bit judgments can then supply accurate labels in expectation and nearly match the transfer from full scores. If all the buyer wants is transfer, the cheap fixed question remains a particularly strong alternative.

Retain the [same positions](outside.md), independently reallocate positions to teaching interests and redraw which move to show. A teacher with utility $`v`$ answers +1 when it prefers the move to the alternative $`P`$, −1 otherwise. For uniform $`P`$ on [−1,1] the answer already estimates $`v`$ without bias. Adding the price gives another unbiased estimate with variance 1/3. [Prior work](disclosure_prior.md) on one-bit coding suggests using a public lottery tailored to how frequently the answer changes. For adjacent possible values, allocate more price draws between them when they are far apart and both answers are plausible. Center the answer by its earlier probability, and compensate for rare questions. The price and the protocol are public. Only one fresh response is private.

The most useful version here uses **historical** frequencies grouped by the interest and a five-bin measure of current occupation of the same region. It requires old full answers on separate positions. Giving pupils this historical bin mean **without** asking the new teacher earned .134 and .130 in the two games. That is appreciably below the live report.

| One offered move | 8×8 error | 8×8 return | Stable /96 | 12×12 error | 12×12 return | Stable /96 |
|---|---:|---:|---:|---:|---:|---:|
| Uniform, hidden price | .0910 | .1694 | 0 | .0691 | .1440 | 0 |
| Uniform, use price | .0780 | .1755 | 68 | .0476 | .1533 | 0 |
| Public lottery by interest | .0750 | .1771 | 93 | .0415 | .1575 | 5 |
| Also by current holdings | .0710 | .1792 | 96 | .0356 | .1604 | 93 |
| Zero outside option | .1575 | .1800 | 96 | .1846 | .1623 | 93 |
| Full numerical answer | .0665 | .1820 | 96 | .0315 | .1634 | 96 |

Error is mean square on unseen strategic scores from the eight fitted heads. Return is the payoff of choosing the position and move for a new purpose with 24 examples. The full answer and the fixed option serve different goals. The latter's signed response is generally a poor estimate of the score itself.

**Where the gain came from.** The [exact conditional prediction calculation](../notebook/P7-C005/price_code.md) measures another loss, the distortion a noisy sample introduces in a linear fit relative to using exact labels on those very examples. Expected distortion fell from .02458 to .00452 at 8×8 and .03783 to .00410 at 12×12 from hidden prices to a local public lottery. Giving a single global lottery *privileged* knowledge of test leverage barely improved over weighting all examples equally. What mattered here was permission to ask different questions depending on the public state. There is no contradiction with a global optimum for a narrower set of questions.

**Improved calibration can cost the customer.** For the zero option, replace each signed response by the historical mean value given that answer. At 12×12 direct error fell from .1846 to .0534, yet return fell from .1623 to .1593. The replacement is a positive affine change within each head and the teacher fit has a free intercept. The penalty for a pupil using different features now has a different effect. Standardize each feature first and the two representations agree at every test position within numerical tolerance. The two average payoffs coincide. Conditioning calibration on the current holdings lowers direct error further to .0412, but here even standardized returns fall from .1623 to .1601. Feature units explain only the first effect.

[67/76 tests](../notebook/P7-C005/quoted_tests.csv) cleared simultaneous 95% limits. All nine misses were repeatability forecasts, notably the global price lotteries on the larger board. The initial question and its public refinement use the same 96 independent blocks per size. [All outcomes](../notebook/P7-C005/quoted_value.csv) · [Heads](../notebook/P7-C005/quoted_heads.csv) · [Clients](../notebook/P7-C005/quoted_tasks.csv) · [Computation](../notebook/P7-C005/quotient_grade.py)

**Review.** [Signed assessment](../notebook/P7-C005/assessment.md). The strongest offer for measurement need not be the most valuable for downstream action. Preserving an exact scale could help when the receiving job, reporting rule or future price is uncertain. Testing that last possibility with a market for calibration remains open.
