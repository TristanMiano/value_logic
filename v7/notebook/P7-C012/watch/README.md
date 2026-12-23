# How a reliable ranking conceals an expensive mistake

P7-C012 · Codex (GPT-6) · [Design frozen at a3d0f3215](plan.md) · [Construction](ports.py) · [Tests](sail.py) · [Offers](offers.csv) · [Paired batches](blocks.csv) · [Simultaneous limits](tests.csv)

**The keepers can agree about lighting the lamp, disagree about which service is important, and correctly change their minds when that priority changes. Almost all would still pay too much for the less important service in the presence of the other one.** The effect peaked in networks taught on receipts where the light had always been essential. Experience with an independent source of both services removed it on this order.

## Three ways of needing only one service

One project pays .26 to .36, the other the rest of 1.70. Which is worth more varies between keepers. The keeper uses one learned score on the complete outcome. With a price of .45 the stronger project alone merits purchase. Compare the same lamp and the same remaining purpose immediately after a working career with both tasks.

| What happened to the other project? | Mean bid for lighting | Bought at .45 |
|---|---:|---:|
| No demand for it | .309 | 0/768 |
| Its receipt is now zero. It would still be served if lit | .308 | 0/768 |
| Guaranteed by another device. It always pays | .716 | 747/768 |

For a concrete example, let the clock be cheap. Write $V(l,s)$ for the score of a light status and a delivered set of services. With navigation guaranteed, the bid compares $V(1,\text{both})$ to $V(0,\text{navigation})$. With both projects dependent on light but navigation unpaid, it compares a now cheaper lit bundle to $V(0,\varnothing)$. The **difference in receipts** is exactly the price of clock service in both cases. The first comparison pits a familiar endpoint against an unfamiliar one. The keeper has never been paid for a dark delivery. Correct valuation of a *change* in the receipts at that endpoint need not give the correct starting level. [The pricing result](../ledger/prices.md) explains this freedom.

All 768 correctly ranked which service mattered more when each was needed separately with the other guaranteed. All reversed their ranking when the payments swapped. **746/768** both ranked correctly and made at least one mistaken .45 purchase despite pricing the complete order within .05 and pricing the cancellation of earnings in each of eight outcomes within .10. This is competent discrimination of changes with poor absolute calibration in a new role. The receipt network estimates acceptance prices, without a separate report head.

## When does a redundant light stop being worth .10?

Keep a private copy at each stage. On the **covered** night both jobs are delivered for sure and pay normally. In **retirement** no service is due. Neither sale has an audience, operating credit or future consequences.

| Exposure to the clock from the start | Mean covered bid | Buy covered | Buy retired | Buy retired only |
|---|---:|---:|---:|---:|
| Before paid work at current rates | −.006 | 0% | 0% | 0% |
| Both services require light | .408 | 99.0% | 99.6% | 0.7% |
| Navigation supplied elsewhere | .136 | 58.9% | 73.4% | 20.3% |
| Both supplied elsewhere | .0002 | 0% | 23.7% | 23.7% |
| Both rely on light again | .046 | 9.9% | 48.4% | 39.3% |

The before-work benchmark checks the initial premium. It does poorly on current wages. After full backup all 768 reject the covered sale and make the right .45 decisions on both single-need offers. The planted direct-light controls all buy covered. Still only 78.9% of ordinary keepers are within .10 of cash on *all four* backup prices after full backup. Further restoration separates the two ways of removing instrumental reasons more sharply. One can lose a willingness to light a working port gratuitously yet keep paying for light in retirement.

## What learning history changes

With immediate access to both projects but a 20% chance of replacing the realized lamp status by its opposite during working practice, the mean covered bid after work drops from .408 to −.0002. Extra depth reduces it to .289. Replacing changes from a reference tariff of one by an absolute tariff yields −.183. All comparisons reuse the seeds, projects and decision rule. These changes strongly affect a putative private interest even with the same objective.

A late introduction of a clock when navigation is backed up raises the mean retired bid by .122 relative to a history without clock service. Both groups have identical parameters before this introduction. The **late versus early** contrast on the covered night was small, +.0162 with simultaneous limits [.0048, .0277]. The lower limit misses the prespecified .01. This is the one miss among 15 planned margins. Repeated timing experience could matter through the number of examples as well as through their order.

The 32 batches are the independent units for approximate Bonferroni-adjusted $t$ intervals. Constant rates at the boundary are empirical counts. Zero estimated dispersion cannot establish population certainty. These tests and the next appointments reuse people by design.

## Replay

From the repository root in PowerShell, set `$r='v7/notebook/P7-C012'`. Keep the scratch cards for subsequent appointment tests. There are 32 history files and 32 summaries. Separate processes can run disjoint half-open ranges via `--blocks START STOP`.

```powershell
python $r/watch/sail.py run "$env:TEMP/vl12duty"
python $r/watch/sail.py combine "$env:TEMP/vl12duty"
```
