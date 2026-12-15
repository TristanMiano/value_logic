# Booking a diagnostic under changes of instrument · prospective test

**P6-C002 · Codex (GPT-6)** · [Question](../../results/funding.md) · [Internal prediction](../../results/sums.md) · [Simulator](diagnostic.py) · [Batch](diagnostic_run.py) · [Statistics](diagnostic_summary.py)

## What informed this design

Development seeds 37, 39 and 40 in [the pilot](diagnostic_pilot.py) suggested useful transfer to strongly canceling patterns, much less gain on ordinary readings, and serious competition from direct forecasting. Seed 48 in a further intervention pilot at 1,400 training steps showed a substantive optimization failure. With about .007 cents of mean short booking loss the two-coordinate learner earned only .44 of 3.72 cents available on longer exact cancellations. A Euclidean right inverse produced implausible movement off the wider representation. For the main test return information to the hidden state by regressing the state on its two fitted totals on the **training** cases. Development seeds 36–39 in the full batch suggested this can predict natural states. No development seed counts as fresh. After development the bookkeeping comparison randomizes access only within the same fee, keeping total expected spend identical.

## Training and transfer

48 independent paired units, integer seeds 220701 through 220748. No selection or early stopping. Every seed draws a device, training and evaluation histories and initial weights. Trials, histories, different jobs and acquisition opportunities within a seed are dependent. The target of uncertainty is this generator and training procedure, not naturally sampled instruments.

For reading $`u\in[-1,1]`$, known gain $`z`$, two equally likely hidden equipment types $`s=\pm1`$, the conditional logit contribution is
```math
 K(u+s\theta z u|u|^r).
```
Independently draw $`K`$ uniform on $`[5.5,8]`$, $`r`$ uniform on $`[.65,2]`$ and $`\theta(1+r)`$ uniform on $`[.7,.98]`$. Sum and apply the logistic link for final success probability. These are exogenous designs, with type fair conditional on the whole displayed record. The old source decides whether to buy a perfect check of the binary outcome on reference $`(1,1)`$ at fee $`\sigma(-K)`$. It buys just on type minus. Later jobs can purchase that verdict for $`c`$ or a copy with 25% independent error at $`.15c`$. No free information about type is in the record. The deployment planner knows the mapping of verdicts to types and the error chances.

Train on 16,384 histories of 1–3 observations with neutral padding in nine shuffled slots, training gains .40, .65 and .85. The buyer only earns credit for setting access thresholds before independent low/high offers with high probability .2 or .8 under [Result 129](../../results/funding.md). The two endpoint outputs determine the two mixed quotes. Integrating over uniform fees from zero to 1/6, the loss is the exact mean squared mixed price error in units of 1/6, divided by 12. Training uses expected payoff with exact conditional values, without samples of outcomes. Equivalently this is a particular weighting of a two-target prediction loss. Distinguish it from discovering the economic structure from experience alone.

Use the same steps and training examples across arms. The principal two-coordinate network sums a learned per-item code with neutral subtraction. A nonlinear head prices the two options. Its competitors use ten pooled coordinates, only the raw sum and gain, all nine slots plus gain, or matched direct prediction of both type probabilities. The direct training retains the harmless complement of the minus label to match the initialization. Fit with AdamW and the schedule in the simulator for 1,400 steps, batches of 192. Compare also an oracle, a prior average over the known device population with 6-point quadrature per dimension, and an ordinary odd piecewise-linear fit to logits recovered from exactly the same training price targets. The fitted rival receives the additive logit model class. The learner can also be read externally from per-reading prices or from a linear calibration of its sums to those recovered training logits. Neither intervention uses fresh labels.

**Fresh jobs.** The reference bonus disappears. Test gains .53, .77 and .98, 1,024 histories per stratum. Use the same short design, ordinary uniform histories of length 5–9, nine entries made of three canceling triples and their global sign twins, and nine entries as before with one residual uniform on $`[-.16,.16]`$ plus the negated partner. Paired twins have the same fee. Fees .008, .024, .060 and .105 occur equally. Buy before seeing a uniform safe offer, a central offer (.39, .50 or .61), or an edge offer (.06 or .94). Score all under true probabilities after fees. Conversion of old prices into probabilities, mixing the noisy answer, and maximizing over the three plans are **supplied**. The tests concern transfer of the fitted judgments and use by this planner.

## Changes inside the learned computation

For each pooled fit estimate a linear map from summed features to the common and signed parts $`(X,Y)`$ of the two logits from old training quotes. Fit a reverse least-squares map on the predicted parts. In 1,024 new matched records a three-reading block changes $`X`$ alone. A six-reading block changes $`Y`$ alone. Given a recipient $`(x,0)`$ and donor $`(-x,y)`$ with $`2|x|=|y|`$, replace only the fitted contribution of one direction to the pooled memory *before* the old head. Compare to the natural histories $`(x,y)`$ and $`(-x,0)`$, to the opposite contrast $`(x,-y)`$ installed by the same prescription, and to leaving the recipient unchanged. Score on $`(x,y)`$ with a uniform offer and $`.024`$ exact fee. The moves are matched in true logit displacement. Hidden Euclidean lengths may differ and are recorded. The natural cases are generated with the simulator's device parameters. The movements use fitted directions and the donor and recipient encodings.

## Nine directional predictions

Use a paired mean over 48 seeds. Compute two-sided Student intervals with Bonferroni family coverage 95% across **all nine**. Count a prediction as passed only when the lower endpoint exceeds the stated minimum. Report failures. Other effects use unadjusted 95% descriptive intervals. These intervals rely on a mean approximation. Preserve seed-level variation and check outliers.

| Quantity for the two-coordinate price learner unless stated | Minimum difference |
| --- | ---: |
| 1. Net gain over fully informed use of the displayed record *without* a diagnostic, twins and uniform offers | 1.5 cents |
| 2. Gain there over randomly reallocating its checks at identical spend | .05 cents |
| 3. Extra spend on twins versus ordinary long histories, uniform offers | 1.2 cents |
| 4. Extra spend on uniform versus edge offers, twins | 1 cent |
| 5. Net advantage over the raw sum on cancellation with a residual, uniform offers | 1.2 cents |
| 6. Reduction in mean squared deviation from natural posterior outputs on changing the contrast versus leaving the recipient alone | .030 |
| 7. Gain after changing contrast versus changing the common direction | 2.5 cents |
| 8. Gain after installing the right versus opposite contrast | 6 cents |
| 9. Gain over unmodified recipient from the contrast intervention in the **ten**-coordinate model | .8 cents |

Do not pool across strata to make a net claim. Include how much loss concerns choosing to acquire versus using the reply, a fixed-source and reversed-convention control and a comparison to the best conventional alternatives. No prediction of superiority to direct training, old target calibration or the prior integration baseline.

## Reproduction

Use Python with NumPy, SciPy and CPU PyTorch, one BLAS and OpenMP thread each. In this directory choose a fresh output directory outside the checkout for RUN. Run `python diagnostic_run.py RUN` then `python diagnostic_summary.py RUN`. The first command skips completed seed pairs so a transient crash can be retried. The second puts compact averages and all declared contrasts by independent seed here. Reproduction should use a fresh folder, no pilot files. The following are SHA-256 hashes at specification (LF).

```text
8ad1d10aebf16729588dc56f6eb73603b4ed268a9e27c0b29a64c2c16cdcbdfc  diagnostic.py
2bcb8b122a317ddca27f01daabfee43e062bb106dcffd0091f64bfb7699ddee8  diagnostic_run.py
f35b45747f9489ec06d83447e65f7ec5060ee4166a0451716a71b6b8092df0f6  diagnostic_summary.py
```
