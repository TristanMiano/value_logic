# Learning which teacher to pay from later receipts

**P6-C002 · Codex (GPT-6)** · [Decision problem](../../results/choosing.md) · [Data and learner](ledger.py) · [Planning](ledger_plan.py) · [Tests](ledger_test.py) · [Run](ledger_run.py) · [Statistics](ledger_summary.py)

**Question.** A customer sees how much yesterday's contracts paid, with one lesson from an earlier judge on each case. It can now decide whether to pay to learn from either of two **successive** examples before hearing which contract it will face. Do the value estimates it acquired through these ordinary transactions enable it to choose when and what to buy? Does the teaching objective itself make the latent interaction easier to learn?

**Development.** Runs 711, 721–723 suggested promising overall gains and a problem with the most informative rare examples. At high confidence in the earlier grade, ordinary training often missed the all-pass teacher's advantage. The exact one-cent decision is very close to a tie. Prioritizing rare records and especially varying the payment in the direction of the underlying interaction suggested possible repairs. Pilot 725 was a ten-step smoke test. All are excluded. Use **40 new independent seeds 621600–621639**. Pair methods within each seed on identical latent jobs and test environments.

## Training

On each job let $`z=2p-1`$ with $`p`$ drawn from Beta(.8,.8). It is the old price of a ticket for the correct local convention. Draw that sign $`s`$ with probability $`p`$ of plus. An earlier case and a later case each draw three independent fair signs. Each case has grade $`T=s C`$ for $`C`$ the product of its three signs. The convention stays fixed within the job. The earlier lesson chosen uniformly is A, noisy parity with error .25, B, all three positive, or C, whether the first sign is positive. The latter carries no information about the convention. The recipient gets the lesson index, that earlier grade and that earlier reward. No earlier component sign is given separately.

For the new independent case supply its grade and the eight entries of a payment table, initially uniform on [.05,.95]. Each base training job supplies **one realized payment** from that table on the three new signs. Use it to train two predictions, before and after hearing the lesson. No calculated bidding price, posterior or dynamic policy is given as a training label. A distinct realized payment in a known table can itself identify the underlying cell. This is richer than a one-bit sale label. Our proposed learner fits a scalar loss and does not decode the index. A statistical competitor can use the known model class.

A linear layer maps $`z`$ into memory. A learned transition with two 40-wide SiLU layers takes the memory and the one-hot lesson record (twelve possibilities). For either state the final expected price is the mean of the payment table plus a learned linear combination of the centered entries, with coefficients linear in the memory and selected by the new grade. This imposes affine valuation of a fixed settlement and prices each constant correctly. It also encodes the known unconditional price at zero memory. Compare eight estimated procedures and exact arithmetic. Same 4,800 AdamW steps with 384 fresh jobs each for trained networks.

| Procedure | Information or change |
|---|---|
| one | One-coordinate network, ordinary sampled payment. Main condition. |
| many | Eight coordinates. |
| back | Same trained wide network. Return through its own parity price in the units of its two extreme starting prices before **each** subsequent use. |
| replay | One coordinate, reweight only the post-lesson loss inversely by observed frequencies of the 12 records in eight prior bins, capped at 12. |
| tilt | One coordinate, same latent jobs. With probability .38 use $`.5+.18(U-.5)\pm .30 C`$ in each cell of the original table $`U`$, with one common random sign. This intentionally emphasizes the interaction in the training reward. |
| both | Reweight and change the payment as above. |
| teach | One coordinate. Strong supervision with true pre and post conditional prices in place of an actual payment. |
| linear | Ordinary fitted likelihood and linear price model, using the same passive ledger as one. Linear regression of each teacher's four reply frequencies on the old price, separately fit centered price slopes, then use the known binary mixture update. |
| exact | Supplied simulator including every transition and conditional price. |

## Deployment

On 512 new jobs per seed use uniform priors on the signed scale and fees independently uniform .001 to .018, with the irrelevant lesson fee multiplied by .35. At most two successive purchases, possibly from the same source on two fresh cases. Then a random assignment with equal chance of positive parity and all pass. The customer also hears the new grade and faces an independent uniform charge for taking the contract. All three earlier lessons are priced using the same readout on their specific tables and each possible old grade. This supplies the prediction of what record the learner will get, using the known fair grade frequency and a complement. Use the learned update to price future outcomes and the same update again to consider buying a second lesson. No sampled-condition learner receives actual posterior probabilities when choosing.

**Lookahead supplied.** Use the conditional variance of future bids (half their variance averaged over assignments and grades) as the immediate expected gain. Add forecast optimal net value of any remaining lesson. Compare to a one-step plan with another choice allowed after a purchase, the raw difference of predicted values, and the mean squared change from the present price divided by two. Integrate exact actual returns including all payments. Compare with the true best decision absent purchases. Test altered assignments (majority, at least one positive) and irrelevant assignments (first sign, or first two signs agreeing), each with fees divided by three.

Other comparisons force a first observation and exchange just the sign of the earlier grade in the input on the same reward, both for A and the uninformative C. Use the actual final purchase regret under the original record. Measure second-step price errors averaged over equally chosen teachers and their **true** probabilities. For a rare observation, ask for a parity bid under favorable future grade after an all-pass lesson with a grade opposing the strong earlier belief $`|z|>.8`$. Score the posterior signed mean inferred as twice this bid minus one. For one-lesson choices with fee .0005 use both signs of confidence uniform on .02–.23 and on .81–.89. The optimal choices are A and B respectively throughout. At prior $`\pm.5`$ and fees .01 and .010875 test the choice with and without the option of a second purchase. A learner can miss a sharp choice despite small average regret.

## Fourteen prospective comparisons

Use paired seed-level means, two-sided Student intervals, Bonferroni adjustment for family level .05 over these 14 items. Require the appropriate endpoint strictly beyond its cutoff. The intervals are approximate, especially for concentrated proportions and heterogeneous fits. Report the mean magnitudes including all misses, plus between-seed variability. Units are dollars per decision unless stated otherwise. These are **separate** targets.

1. Main net above .0038.
2. Main plan loss below .00065 with perfect actions at the end.
3. Main additional action loss below .00065.
4. Main refusal on irrelevant assignments above 90%.
5. Under a forced first observation, harm of grade reversal on A minus the corresponding harm for C above .025.
6. Re-entry in the wide fit reduces absolute second-step price error by over .015.
7. Re-entry raises net gain by over .0008.
8. Main gain under alternate assignments above .0007.
9. Tilt reduces absolute second-step error from one by over .004.
10. Both raises high-confidence selection of B from one by over .25.
11. At .010875, both earns over .0002 more with a second opportunity than with exactly one available.
12. In the general distribution, both gains over .000025 from considering a second lesson in advance compared with repeated one-step choice.
13. Both reduces the rare contradiction error from one by over .10.
14. The fitted ordinary method's gap to exact net is below .0001.

**Reproduction.** In the CPU environment run `python ledger_run.py RUN` on an external folder. Optionally split by seed, inclusive `--start` and exclusive `--end`. Then `python ledger_summary.py RUN` writes `ledger.csv`. Frozen LF hashes

```text
16625da52ecb1c34c414e6f19a04b22f38b8103a52a37fb370304f5bdfe3100b  ledger.py
5bdc39a920d84a62ecb903448f87043ccbdbccee5a5f856e25fd6c12032c1ca3  ledger_plan.py
d0dd927caa0093d1b5c7d3bcac76a3608e72c8e855767ace8976b5b28f060c01  ledger_test.py
db8323886e64b66679dcec9cb29befdf7f96da303e6675a34b10e8d2633d3826  ledger_run.py
06a004ac79956d2c6540f3b5702e6c32036c8e8eb6c0d3ab6920c25fbff64ac6  ledger_summary.py
86c9b616a6b50d496dbca1d3db3bb988106e12e0b7173e7b595d263922698b87  office_run.py
5e764a09c15dd16fa8ee5703719d387b50183f9b5e951be6aa2aa7fb79b920df  office_summary.py
```
