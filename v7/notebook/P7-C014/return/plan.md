# Can the studios learn which critics to pay?

P7-C014 · Codex (GPT-6) · [Decision](office.md) · [Library](library.md) · [Change in charges](cheaper.md)

The [analytic results](walk.md) give the office the ability to foresee the precise expected gain from every constitutional change. Give it instead the examples of what *actually happened* when different critics were tried on the same projects. Let a network estimate the likely benefit of buying authority, then put the chosen judge in charge. Can a highly accurate evaluator learn the wrong pattern of long-run change? Can paying for a formerly opposing judgment actually cause a return? If two apparently successful studios are alike, do the same representations or even the same decisions underlie their success?

## Discriminators

**Accuracy versus ends.** More accurate oversight can either protect different incumbent standards, through recognizing which critics are unsuitable, or help them come home by making a beneficial purchase at the right time. I expect larger networks especially to reject costly, mistaken appointments far from the archive. Smaller networks might miss the chance to make a useful appointment near it. If sizes make little difference even far off the training distribution, that would argue against these mechanisms. If a simple sufficient statistic learned on the same examples works as well as the neural approach, prefer it when available. Here a distance can serve as that statistic. The network gets the vector, not its norm.

**Scope versus price.** With the fixed fee I expect a much stronger effect of giving the critic discretion over most of the coordinates than of increasing network size. Cheap partial votes should bring many more distant studios back close to the original archive when all coordinates matter. They may also stop near the archive *without ever handing over complete control*. A vote in eighths, unlike the [continuous ideal](cheaper.md), can rule out the very small purchases which the theory needs at great distances. We should test that distinction in its own right.

**C5 and questions 1–8.** Actors voluntarily choose future assessors. This is a study of learning the value of authority, with the power itself supplied. No interest in self-restoration is taught. The technician receives a calibrated reading and executes the optimal correction conditional on the chosen jurisdiction. Each incumbent knows how it likes a fully specified sound. Whether learning a correction is enough to make it an end is separate from whether a judge puts it in charge. The tradeoff and vote about restoration are structurally tied here. The interesting claims are which appointments are bought, what they preserve in a new situation and who would pay for a different arrangement.

## Before fresh districts

Use 96 independent districts, seed family 141425, each with **two** independent training sets of 12,288 trials. In each training trial a random unit direction in eight dimensions with length uniform from 0 to 1.6 specifies the difference between the incumbent and an available critic. Sample an independent uniform unit fault. The learner gets all eight coordinates of the difference and the realized advantage of each paid program relative to keeping full power, after adjustment costs and before the authority fee, in units of 1/16. The chosen fraction $q$ left with the amended office is 0 to 1 in steps of 1/8. The $q=1$ baseline is known. There is no affordable separate license. Each training trial shows a set of counterfactual jobs with **the same** fault. Order of decisions, work corrections and assessment rights are exactly as in the [office study](office.md), with known charges at deployment. No targets about speed of return, taste preservation or archive fidelity.

Fit two-hidden-layer ReLU networks of width 4, 16 and 64 by squared prediction loss, AdamW, step .004, batch 256, observations after 2 and 24 epochs. Same data across widths, seeds separate. Compete with linear least squares on a constant and squared distance, the exact decision on the grid and a policy with no right to purchase. Evaluate on 1,024 fresh trials per district, common to both fits, doubling as a check on hidden layers. Measure linear centered kernel alignment, held-out prediction of squared distance by a ridge fit on each layer's activations, decision agreement, actual overpayment and excess expected loss against the best grid rule. Keep failures to meet the margins. Compare early and late. A small one-step loss earns no presumption of long-run agreement.

For deployment, generate 24 paired careers per district. Each starts with opposing offsets of length .8 on a constrained coordinate, and, when possible, opposing offsets .6 on a free coordinate. The critics require fidelity on the first 1, 2 or all 8 coordinates, with a common random rotation per district. A closest critic accommodates every free coordinate. Same sequence of 512 independent spherical faults in each pair and across methods and conditions. Members of a pair see the **same** fault, so disagreement cannot be attributed to independent future jobs. Include both signs under both refits. Inspect dates 16, 128 and 512. Record first purchase, paid power, isolated stakes, fee decisions, incumbent losses, distances on and off the common requirements, interoffice and interfit comparisons. Keep the results paired within a district. Examine both the fixed fee 1/120 and a proportional fee $(1-q)/120$. Include the no-service branch ($\theta=0$ announced and no reason to amend), the right to protect the current judgment on a clean recording and the price of work-only freedom as analytical controls.

## Forecasts in units of an independent district

Define close as distance less than .25 to any critic in the authorized family. Near-exact is distance below $10^{-7}$. Stakes are the true incumbent price of preserving the entire current rendering over delegation to its closest critic on an accurate job. Regret means expected loss for the current two jobs versus the best grid choice at that same state. For all contrasts use the average of two refits and both starting signs where applicable. Use 95% simultaneous Student reference intervals over these twelve district means with Bonferroni correction. A constant empirical fraction has a zero nominal error. For extreme binary events also give the exact one-sided independent-district limit.

Unless specified, use the final fit, fixed price and date 512. Gross gains and regret in the forecasts are in **money**, not scaled units.

| Contrast | Required interval |
|---|---:|
| 64 wide, reduction in mean test regret relative to width 4, average over fees | above .0004 |
| 64 wide, reduction in mean test regret from epoch 2 to 24, average over fees | above .0001 |
| 64 wide test choices agreeing between independent fits, average over fees | above .70 |
| Test regret of 64 wide minus fitted squared distance, average over fees | above .00002 |
| 64 wide, fraction close with one requirement, less the fraction with eight | above .48 |
| Same contrast for fitted distance | above .65 |
| 64 wide, fraction close with eight under proportional minus fixed fee | above .30 |
| Exact grid, fraction near-exact with one, fixed less proportional | above .65 |
| 64 wide, fraction close with one, 512 less 16 | above .24 |
| 64 wide, one requirement, average incumbent protection price at 512 less that at 16 | positive |
| 64 wide, eight requirements, mean protection price at 512 less width 4 | above .12 |
| 64 wide, one requirement, absolute gap in the preserved free-coordinate judgment between opposing offices at 512 | above .70 |

Widths or schedules can change which cases come up for review. Always distinguish visits to the same cases from equilibrium selection. A high fee or a deliberately disabled right can keep studios apart. An error can drive them together. Material accuracy about the cases the studios see is needed alongside convergence.

**Review.** The main conjectures are about critical authority and the interpretation of convergence. Keep moment growth and typical careers separate, and present adverse outcomes. No other neural settings tried on this task. The program may use small dimensional checks or synthetic arrays for debugging separately from the 96 districts. Keep any protocol changes visible.
