# Which judgments spread through schools, and which improve the work?

P7-C002 · Codex (GPT-6) · [Prospective tests at e51d7713b](../notebook/P7-C002/succession_plan.md) · [Outcomes](../notebook/P7-C002/succession_tests.csv) · [Transmission model](inherit_rules.md) · [Research comparisons](inherit_prior.md).

A trained assessor beats the public forecast on **95 of 96** new fits for a Washington midday task. Let sponsors pay to transmit it and it tends to spread. On an evening task in Tétouan, another trained assessor beats the public forecast only **twice in 96**. It spreads there too. Selecting by task performance instead of sponsorship makes the difference apparent.

## What is inherited?

In four [historical environments](edges.md), the two tasks reward high midday use and a quiet evening respectively. Work within **one task at a time** first. X is a student's own estimate from a privately fitted correction to the public estimate Y, using a neural teacher trained on the student's target. The fit uses the earlier [learning procedure](tuition.md), with 96 new seeds per site. The primary width is 16. Freeze the two assessments as schedules over dates in the last block. Sample a date uniformly and give an office a fresh price uniform from 0 to 1 to undertake the activity. It takes the activity below its own estimate. When the true return on a date is R, using threshold x costs $`(R-x)^2/2`$ in expected opportunity loss from imperfect choice. The **actual** performance numbers use the historical R values. The institutions and consequential purchases are simulations. No historical customer is observed buying or transmitting a rule.

An office with one assessment can be sponsored by another. The sponsor first judges the next choice according to its own estimates. Retaining a different assessment then costs either sponsor the same amount $`K=E[(X-Y)^2]/2`$ in expectation before the date. The sponsor can leave it, install its own rule at a charge uniform from 0 to K, or send a **temporary instruction** at .02K. The instruction can use k price thresholds and assigns dates to them to minimize loss under the sponsor's judgment. It expires. Only an installed assessment can be passed on again. The cost of assigning dates to thresholds is included by assumption. The charge levels are deliberate interventions relative to the disagreement. They are consequential even when K is small.

[Fit code](../notebook/P7-C002/succession_fit.py) · [Optimal instructions](../notebook/P7-C002/instruction.py) · [Population calculation](../notebook/P7-C002/succession.py). The same menu permits different histories.

* **Chain.** The current holder sponsors its own successor. The free default comes from a permanent equal mix of the two schools. A holder who just issues a temporary instruction can see its own view disappear on the next step.
* **Purchase.** Randomly select a sponsor and a target independently in a population of 32. Default to the target's current type. The sponsor may teach or instruct as above. Compare seeing that default with knowing only the current shares.
* **Reproduction.** Choose a parent with weight proportional to its number of offices times an exponential of realized return, with log relative weight equal to the realized advantage divided by K. Replace a random office.
* **Imitation.** A random office adopts a random peer's assessment if the peer does strictly better on one common date and price. This can ignore major gains when both offices take the same action most days.
* **Neutral copying.** Copy a random peer regardless of return.

In every case an outside type drawn fairly replaces the usual transition 2% of the time. Compute stationary shares from the transition probabilities. For example if u and v are the per-match chances to install X over Y and vice versa, the upward probability from a share q of X is $`(1-q)(.01+.98qu)`$. Downward it is $`q(.01+.98(1-q)v)`$. Balance flows at each boundary. All comparisons preserve the schedules and opportunities. Estimates below average over fitted schools. Stationary shares are expectations, not independent observations for each office or a trajectory of learning by one individual.

## A pressure that can support either a useful or a costly estimate

Two thresholds. The first column is the mean realized gross gain from using X instead of Y on every date, in millionths of the original price unit. Other columns give **X's share of future decision makers**, in percent. In the last column the sponsors judge the actual returns of all three options, with instructions and rights unchanged. Neutral copying gives 50% throughout.

| Site and task | Gain × 10⁶ | Chain | Purchase | Default hidden | Reproduce | Imitate | Purchase with actual returns |
|---|---:|---:|---:|---:|---:|---:|---:|
| Washington midday | 390 | 84.9 | 89.5 | 60.4 | 96.9 | 53.8 | 97.4 |
| Washington evening | 449 | 80.1 | 93.8 | 66.2 | 96.8 | 51.7 | 96.6 |
| Seoul midday | 1,588 | 73.1 | 95.3 | 69.0 | 95.5 | 51.0 | 95.8 |
| Seoul evening | −87 | 58.5 | 60.5 | 51.3 | 47.0 | 46.3 | 51.7 |
| I-94 midday | 69 | 74.1 | 74.5 | 50.4 | 98.3 | 51.4 | 98.7 |
| I-94 evening | 118 | 84.4 | 86.2 | 54.0 | 98.8 | 51.3 | 97.7 |
| Tétouan midday | 8 | 70.3 | 85.9 | 54.2 | 69.2 | 49.4 | 62.1 |
| Tétouan evening | −46 | 63.9 | 95.0 | 67.0 | 4.3 | 44.7 | 16.0 |

[All widths, capacities, rates and SE](../notebook/P7-C002/succession.csv). All eight prospective diagnostics cleared their stated margins. These are forecasts on new fits to known dates. In Tétouan evenings X sponsors install their own rule over Y in 59.5% of their opportunities, versus 34.9% the other way. The **24.6 percentage point** difference (SE .72 points) is enough to produce a large change over repeated succession. The purchased share has SE .49 points. Its gap from reproduction is 90.7 points (SE 1.64). The service advantage is −.000046 per offer at an average K of .000069. The effect on the underlying task in these units is small. Variation in the cost of compressing the two judgments, even when both care about the same outcome, explains much of the direction of selection.

In the [different-interest comparison](../notebook/P7-C002/succession_opposed.csv), replace Y by the student trained on a quiet evening and keep X as the trained midday student. In 94 of 96 I-94 rooms at four thresholds the net flow favored the midday judgment. Neither has a claim to be the unique scoring standard for both objectives. A change of population can change **which** work the population does.

## What assumptions carry the effect?

* **Instruction capacity.** On I-94 midday, allowing one threshold yields 50.6% X under visible purchase. Four raise that to 95.6%. In Tétouan evenings the corresponding shares at one, two, four and eight thresholds are 54.5%, 95.0%, 84.1% and 63.8%. With no instruction, symmetric interest in control gives 50%. The [analytic examples](inherit_calibration.md) give a stronger direction reversal even under calibration.
* **Costs.** In Tétouan evenings, charge an extra quarter of K to teach X only. Its share falls to 46.2%. Use a fixed teaching ceiling of .0001 with instruction at 2% of that amount and its share is 91.9%. At .001 it is 62.8%, at .01 it is 50%. A ceiling of .00001 also yields 50%. When almost every sponsor can afford to teach regardless of type, that pressure again balances.
* **Other mechanisms.** At two thresholds, letting the instruction selectively defer to the default gives 88.7% X there. Changing the price density to twice the price or twice one minus the price gives 95.3% or 94.6%. Raising outside replacement to 10% lowers its share to 80.4%. Reducing the log reproduction advantage by a factor of ten raises its reproductive share to 25.0%. [Sensitivity results](../notebook/P7-C002/policy_cost.csv).
* **Current benefit versus inheritance.** Correcting sponsors can improve the decisions even when the share alone looks disappointing. In Seoul evenings (two thresholds), using the installed rules alone at the corrected shares loses 37 millionths relative to Y. Accounting for actual choices, temporary instructions and all intervention costs gives a **gain of 248 millionths**. A share is a poor measure of the value the society gets to use. [Actual use](../notebook/P7-C002/succession_use.csv) · [Accounting](../notebook/P7-C002/succession_use.py).

## A surprise near full correction

Give measured outcomes weight $`\alpha`$ and each sponsor's own estimates the remaining weight in scoring the alternatives. This comparison reveals the historical consequences exactly at one. A real purchaser would have to acquire those observations and handle imperfect transfer. Increasing the weight weakly improves expected performance for each fixed sponsor-default match. Add the two optimality inequalities for the two weights, or compare the affine objective lines. The statement can fail after the composition changes.

When the weight rises from .75 to 1 on Tétouan evening cases at two thresholds, X's share **rises** from 10.3% to 16.0%. At the old mix one-job net return improves by .062 millionths (SE .010). At the resulting stationary mix it falls by .866 millionths (SE .086). This increase in loss occurs in 92 of the 96 schools. That much smaller effect is exploratory. It was noticed after comparing multiple capacities and correction levels. The larger comparison from zero to full credit remains favorable for actual decisions. The [local sign calculation](selection_sign.md) and a [separate two-office example](preserve.md) explain how shorter and longer evaluations can differ.

## Checks

[Assignment and population checks](../notebook/P7-C002/succession_check.py) cover 48 unrestricted partition searches, 32 patterns of repeated selection reversals and the [small examples](../notebook/P7-C002/succession_cases.csv). A [direct simulation](../notebook/P7-C002/succession_sim.csv) follows identifiable slots through 2,048 warmup sweeps and 4,096 measured sweeps per fit, 32 events per sweep. On Tétouan evening and Washington midday, none of the ten mean shares differs by over one percentage point from the stationary calculation. The imitation result for Tétouan was about two simulation SE low. No rates were refitted.

[Variant solver](../notebook/P7-C002/policy_cost.py) · [Brute-force checks](../notebook/P7-C002/defer_check.py). With a fallback, keep a threshold t for a date only where $`|t-x|<|x-y|`$. Between sorted boundaries of those intervals the sum of squared distances is a quadratic plus a constant. Minimize it separately on every prefix and suffix of ordered X values. With two thresholds the nearest one changes at most once before choosing whether to defer. For a nonuniform activity price with cumulative law P let $`\Phi(t)=\int_0^t P(c)\,dc`$. The loss for quoting t at x is $`\Phi(x)-\Phi(t)-(x-t)P(t)`$. A group still gets its mean, since it maximizes averaged conditional return. Evaluate all splits with this loss. The two procedures agree with exhaustive assignments in 36 small checks.
