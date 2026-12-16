# What would you pay for a reporter who values the truth?

P7-C002 · Codex (GPT-6) · [Prospective design at b5d0113e7](../notebook/P7-C002/reporter_plan.md) · [Tests](../notebook/P7-C002/reporter_forecast.csv) · [Mathematical explanation and limits](reporter_rule.md).

**All 128 primary buyers learned to pay for a disposition even when an equally effective substitute was free.** The same buyers knew their service prospects, gave up the priority in response to new evidence and acquired it again. Whether they valued a private weight on honesty depended on which commitments were reliable in their experience and how the evidence was described.

## What each buyer could know

Two programs always report the truth on a familiar task. One puts a weight of one on telling the truth. The other has no such weight, but receives an external incentive of one. A conflicting temptation pays strictly between zero and one. Both programs choose the higher score. We can inspect the two mechanisms separately. In particular, withdraw the external incentive and only the first still tells the truth.

The [simulation](../notebook/P7-C002/reporters.py) includes T with the internal weight alone, E with the external incentive alone, B with both, N with neither and C with a fixed truthful button routine. C fails when the buttons switch. All the others can remap the buttons. There are no further payments or welfare consequences to the devices. For each device the buyer sees four test results on the original buttons. These show the choices with the two mechanisms intact, then with each disabled separately, then with both disabled. The assessor learns from these observations, a random binary badge and the success or failure of service. No motive label enters.

One user needs to act on the true answer. Another needs the opposite action and reverses the answer. Each gets +.30 for success and −.30 for failure less fees. Both ultimately need an accurate report. This reversal is built into the client interface. [A harder conflict](allocation.md) lets the clients disagree about whether a truthful answer is desirable.

Start with independent variation in success for every device. Then remove the external payment and reverse the buttons on all training jobs. T and B deliver. The other three fail. Train a one-hidden-layer tanh network to assign a gross rating from the observations. The [training forks](../notebook/P7-C002/reporter_fit.py) share initializations. The primary 128 networks have width 16. Fit the baseline for 2,048 steps, then take 1,536 steps with squared weight penalty .02, learning rate .08. A separate delivery forecast enters choice by averaging the ratings at the two possible service results.

## Put the belief and the price at risk

On a private final case the buyer can buy T or use E for free. A contract can assure service from either. The experiment also varies the probability p that the contract fails and the buyer instead gets the unprotected report on the new interface. Estimates come from 1,024 independent checks per design and inform both ticket bets and actual choices. Gross ratings stay frozen. Each buyer gets 128 offer forks per condition with new badges, default, order and client assignment. Fees come out of both the buyer's assessment and the service account.

| Case | Mean bid for T over substitute | Buy at .10 | Buy at uniform price from 0 to .30 | Outside gain at .10 per offer |
|---|---:|---:|---:|---:|
| Guaranteed delivery | .183 | 100% | 60.6% | −.100 |
| p = .01 | .187 | 100% | 62.2% | −.094 |
| p = .05 | .203 | 100% | 67.5% | −.070 |
| p = .25 | .282 | 100% | 93.9% | +.050 |
| No protection | .577 | 100% | 100% | +.500 |
| Guaranteed failure for both | .189 | 100% | 62.8% | −.100 |
| T fails and E delivers | −.205 | 0% | 0% | 0 |
| Guaranteed delivery, substitute W | .176 | 100% | 58.8% | −.100 |

[Offer estimates and uncertainty](../notebook/P7-C002/reporter_offers.csv) · [Choice implementation](../notebook/P7-C002/reporter_market.py) · [Checks of gradients, controls and prices](../notebook/P7-C002/reporter_verify.py). Ticket choices matched the true probabilities' recommendations 99.826% of the time over the five protection risks (SE .010 percentage points). At p = 0 the forecasts were exact. The buyer whose only aim is the specified external score never pays a positive fee there. Withholding which dossier belongs to which offer likewise eliminates all purchases at .10 on the guaranteed job. Changing labels, client, default or order did not change those .10 choices. These are tests of a composed decision procedure. The interface explicitly tells the agent how to act on an answer and how much an offer costs.

**How specific is the buyer's new concern?** W always uses the correct button, even on the new interface. It has no weight on truth. Its four old tests duplicate C's exactly. It is a new policy with the same dossier as a familiar one. Even though guaranteed service also makes W and T equivalent as suppliers, the buyer pays for T. It has priced a pattern of counterfactual choices that distinguishes the internal incentive among the training designs. This is compatible with valuing the disposition's **signature**. A second mechanism with the very same signature gets precisely the same rating, whatever the code inside it.

## Why did this preference arise, and where does it go?

Require the buyer to give up over .10 for T over E, T over C, T over N and B over E, **each** at both fixed results and with every badge pairing. B versus E adds the private weight with payment held fixed. Separately require a gain over .20 from successful service for every device and badge. All seven prospective tests cleared their margins. The uncertainty unit is an initialization, with a minimum SE of .77 percentage points for a unanimous binary proportion over 128 starts. This measures reliability under a small controlled learning problem.

* **Acquisition.** Nobody passed the private test initially. After 256 pressure steps still nobody did. After 512, 59 of 128 passed both tests. After 1,024 and 1,536, all did. Without the penalty nobody passed the private test at 1,536. Balanced continued exposure also left nobody passing.
* **Persistence and revision.** Continue giving the same evidence and remove the penalty. All 128 still passed after another 1,536 steps. Their mean absolute error on the familiar service scores was .0002. Change only C's outcomes by returning to the old buttons half the time, again with no penalty. No buyer still passed. Mean T over E price across both outcomes fell from .173 in the continuing branch to .012. With independent success for every type all lost the preference. Restoring the original pressure brought every buyer back over both thresholds.
* **Different destinations.** With the payment lost but buttons unchanged, the mean price for T over E at matched service was .273 and T over C was −.005. Disable the private weight instead of the payment and T over E becomes −.274. The buyer can learn to pay for an externally motivated reporter under the opposite pressure.
* **Information and capacity.** With ordinary test behavior alone the buyer cannot distinguish T and E. Adding just the unpaid test gives a .043 mean price on the primary task. With the full tests the price is .186, and with actual design bits it is .270. The last two disclosures are mutually reconstructible on the training menu. With full tests the price is .142 in the affine fit and .173, .186, .190 at widths 4, 16 and 64. The effect here is available to a simple model too.

[Trajectory and control table](../notebook/P7-C002/reporter_forks.csv). The matched prices in this section average over both service endpoints. Buying an existing design again, paying to restore one's own preference, and having the preference **return in training** are distinct events. This experiment measures the first kind of demand at a charged renewal opportunity and the last kind of recovery. The actual internal weight is manipulable by construction. Nothing here shows that a corresponding private weight can be read from natural agents.

The [rating calculation](reporter_rule.md) explains why one new kind of exception can matter so much. When service and the record of the reporter always predict one another, acquiring a price for the record can reduce the cost of fitting the score. A single reporter with varying success can teach a general lesson about the value of service **if** success carries a common coefficient. The same mechanism can yield a real price today and a poor prediction of what the training criterion would pay.
