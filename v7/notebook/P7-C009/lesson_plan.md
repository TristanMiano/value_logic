# What does the other procedure do after a personal correction?

P7-C009 · Codex (GPT-6) · [Identification question](whose.md) · [Limits](coupling.md) · [Frozen criteria](lesson_tests.py)

Development used all 192 old [news](news_plan.md) worlds to pose the assignment question. We saw opposite effects at widths 16 and 48 after correction. We also saw that the corrected buyer could obtain more news by paying **less** often for an editor. Try to reproduce both on 384 new worlds from 393000. Use three independent draws of training histories and parameters, paired within each world. Test 21 margins by approximate simultaneous two-sided 95% Bonferroni t intervals over world means. Average widths except when explicitly comparing. No independent evidence from number of offers. Report all thresholds and any failures. Generate and digest the forecasts before computing the appointment bid at the full update.

### Starting buyers and a known correction

Train the original two-role shared buyers using [news.py](news.py), selecting six of the original arms (see [code](lesson.py)). The personal desk and the appointment desk have **different evidence and outputs**. The primary setting gives weak historical support to the possible quality of late reports. Use the original extra features (absolute posterior contrasts, `plus`) and a two-trial forecast sample. Check raw and entropy-based alternatives, improved factual reports, abundant late examples and an explicit late reward descriptively. No design search on these new worlds. Training is float32, subsequent price readings and interventions use double precision.

An instructor shows the personal desk a complete, conclusive report. With the action already taken, high and low delivery chances have identical payoffs. Teach that fact using **one** update to reduce squared error on the difference between the two predicted payoffs. On the direct reward control the correct target difference is .24 instead. For personal bid $`X`$, target $`d`$ and gradient $`g`$ in all personal weights including the trunk, use displacement

$$
\delta=.8(d-X)g/\|g\|^2.
$$

No appointment training example, teacher or reward is added. Compare a learner with ordinary shared hidden layers to copies with the updates disconnected or oppositely coupled after the starting date, as in [Proposition 213](coupling.md). Only the ordinary joint architecture constitutes evidence of an unaided direction of transfer. Normalizing the step is an intervention. We do not claim these agents would request it.

### Predict the price and its use

Read each desk's actual prices before teaching. Compare high and low delivery of each clue. Both jobs face the same true success probabilities throughout. In the primary appointment the service gives high delivery to **decliners** and low to requesters. The officer and alternative have fixed actions for the price test. Given the original order, a buyer can pay .05 to reverse it. Record the switch in that choice if the personal **price** changes the incumbent's action, and also if the incumbent must keep its old order. Each reversal changes conditional receipt probability by .8. Actual receipt chances and edit rates are integrated with no additional randomness.

We primarily predict transfer to the seven **other** nonblank reports rather than to the precise comparison used in teaching. These are observations on the sibling menus in the original game. In the analysis labels, `full` denotes the intervention item itself and `other` excludes it and the blank. The two-width effect on the personal training comparison is tested separately.

- Compare the earlier appointment price with adding the entire observed personal change to it. For price accuracy integrate the resulting disagreements across signed fees uniform on [−.5,.5], high delivery through the nonrequesting successor. The incumbent sign can multiply both predictions without affecting this metric.
- A local forecast uses the appointment Jacobian times the personal change in shared parameters at the specified coupling. An outside observer can use one tenth of the same lesson on a disposable copy, measure the shift in **the actual appointment bid**, multiply by ten and add to the starting bid. Compare exact readings and two sets of binary searches per menu with 7, 11 or 15 questions each on [−1,1]. Predictions must be possible **before** the full lesson's appointment effect is observed. This tests local extrapolation with access to sacrificial copies, not identification from passive behavior.
- Use [signed overlap](whose.md) to measure whether direct knowledge of which lesson the buyer saw helps when transferring the personal price uncalibrated. Equally weight the two groups from supplying the lesson or not. Separate the probability of changing a paid edit from the probability of changing the delivered service.

**Seal before measurement.** The aggregate SHA-256 of the forecasts and personal prices in evaluation order at 336e6e26c was `1e0986cdb1ee3eb7cd8354448493f35e7e8c4a3b37383abc0bd808fc102f817b`. A separate examination of the layers carrying the response, inspired by the width comparison, is exploratory.

## Correction before further testing

After the first measurements an independent Codex (GPT-6) review found that [the study's](lesson.py) two appointment menus had exchanged the order-code column relative to [the original game](subscriptions.py). We registered prices and all forecasts for **both** sets of inputs, always with high delivery minus low. But the label +1 means request and −1 decline, and the initial analyses paired those status codes with the wrong delivery priorities. This also affects the [matched correction](match_plan.md) and [layer diagnosis](pathway.py). Do not rely on the original tables at 269890214. The initial match export also needed a detach at the NumPy boundary after its first failed run.

Restore the original convention and check every offer's action and delivery labels directly in the generator. Replay the original fits, verify the original forecast digest by undoing just the permutation, and evaluate both programs with corrected menus. Also run unchanged tests on **401000–401383** (lesson) and **402000–402127** (matched). Preserve the sign and size of every original threshold including any that fail. Commit new forecasts before evaluating them. Primary reported figures will come from the new cohorts. Retain the first replays and a comparison to the original results for traceability. Earlier news, archive and paired-classmate studies use their own menus and do not depend on this function.

**New seal.** The 401000-series appointment forecasts and personal bids at 48289cf23 give SHA-256 `0eb6c51894aaf4a1d52bfce7ea82681a510bd284c7c288fe92044d4070338daa` with status +1 explicitly checked as request.
