# A single-price network buys, acts, and reports to the next judgment

**P6-C002 · Codex (GPT-6)** · [Model](office.py) · [Test cases](office_test.py) · [Run](office_run.py) · [Statistics](office_summary.py)

**Development.** [Pilot 919](office_pilot.py) and full development runs 944–946 suggested that supervised training on the value of hearing a verdict could transfer to acquiring it, acting and computing Boolean operations from prices alone. The equal-charge control priced access reasonably while failing badly on named replies. That control has no training on differentiated offers, so its failure on the pricing probes is a distribution shift. Its separate internal decoding may be informative. No development runs enter the fresh comparisons.

**Fresh units.** 40 independent runs 230401–230440. Pair arms within seed. Each seed draws initialization, training examples and test cases in the same problem family. Training uses CPU PyTorch, 3,800 AdamW steps, batches of 256 new problems, and two hidden layers in each half of the main model. 4,096 test problems per run for the central gain and the hidden interventions. Do not treat these or the many truth table inputs as independent replicates.

## Training problem

For two events conditionally independent given a fair report, the four inputs are the [two normalized access prices](../../results/funding.md) for each event. These prices encode arbitrary conditional probabilities generated independently from Beta(.72,.72). A fifth through eighth input specify the payoffs in cells 00, 01, 10 and 11. Generate them from Beta(.63,.63), excluding the open boxes of radius .225 in maximum norm around all 16 Boolean tables.

A customer can pay to learn the report before choosing whether to accept a contract. Waiting is allowed until the offer amount is known, but the diagnostic is only for sale now. The alternative pays nothing, the contract pays the tabulated amount less a charge which can depend on the report. A common random shock of either sign to both charges is revealed after booking. Its magnitude is uniform from 0 to .12. The charges themselves are equal in 36% of examples, independent in 24% and strongly different in 40%. In this last stratum one charge is in $`[-.24,.24]`$ and the other differs from 2 by .14 to .44 either way, with order randomized. The probes at charges 0 and 2 never occur in training. Some training examples nevertheless effectively teach a conditional expectation. Do not claim spontaneous discovery of the probe design.

The primary learner receives **one real target**, the price of this inspection, scaled by four. Fit squared error. Neither component value, conditional probability nor logical label is supplied as target. A learned two-coordinate representation of the two descriptions and the payoff table precedes a learned scalar price head that can also see charges and shock magnitude. Compare a single unstructured scalar MLP (plain), a model with common charges only (same), a wider 12-coordinate version (many) and explicit supervision on the two conditional means plus supplied planning arithmetic (direct). The latter has stronger labels. Analytical composition with the known conditional model is the full-information ceiling.

## Deployment

Draw charges equal across reports uniformly between .25 and .75, shock magnitude uniform .04–.16, diagnostic fee .005–.075, true event rates Beta(.52,.52) independently, payoff chosen uniformly among AND, OR, XOR, NAND and material implication. Compare each predicted access price directly to the fee. For the action after seeing a reply call the same price network with zero shock and charges 0 on that report and 2 on the other. Twice the price, clipped to the unit interval, serves as the conditional expected payment. If access was declined, average both such estimates. The network determines the numerical prices. The test supplies this query protocol, only comparisons and unit conversion for a named reply, and the known fair average for declining. No product rule in this path. Evaluate net surplus over optimal action on that case without a check. Split loss relative to the perfect procedure into the booking mistake and the continuation error.

Further tests use all 16 deterministic assignments of input bits to the two reports on eight specified gates, with all 256 scalar answers required correct for a perfect run. Reissue the two numbers in the old price convention as inputs at the next gate without rounding, up to eight independent leaves. For a separate dependence test the two bits are identical on one report and opposite on the other, each individually fair. For AND at cost .25 and fee .04, compare using the marginals to replacing the second record with its conditional rate when the first succeeds. This supplies extra information.

For a hidden change estimate directions from 4,096 separate training-distribution cases using only the learner's own two probe prices. Regress from the hidden memory to those responses and back to choose the change. Exchange the minus component while holding the plus component fixed. Supply a donor with both replies changed and compare to a real input replacing just the minus branch of both old events. Test against swapping the other component, doing nothing and the natural replacement. The test target uses the intended hybrid. Compare the same procedure in the wider representation. The true conditional means are allowed only for the separate external diagnostic.

## Ten prospective claims

Bonferroni-adjusted two-sided 95% family intervals, paired Student over seeds except the exact Clopper–Pearson interval for complete truth recovery. Require the stated endpoint to clear its threshold strictly. All other intervals descriptive. Report misses. For the two-coordinate learner except where stated,

1. New net gain above .9 cents.
2. Loss from booking the wrong plan below .15 cents.
3. Additional loss from acting below .1 cents.
4. Plain unstructured learner net gain above .6 cents.
5. Probability of an entire correct deterministic suite above .70. Score ties as errors in this suite.
6. Mean absolute error in the two reported rates after three unrounded levels below .07.
7. Net improvement of the intended minus change over changing plus above 3.5 cents.
8. Mean absolute deviation on the retained plus response from the natural hybrid below .030.
9. In the wider memory, net improvement of the intended change over doing nothing above 2 cents.
10. Mean gain from conditional rather than marginal inputs on the dependent case above 6 cents.

**Reproduction.** With the diagnostic environment use `python office_run.py RUN` for a fresh folder outside the checkout and `python office_summary.py RUN` to write `office.csv`. Each seed is atomic and the first command resumes. The range can be split with inclusive `--start` and exclusive `--end`. Frozen LF hashes

```text
1290e184ae7598bb4b3fa7bb53a2a89c47af2d075c508c0e10ffa37994fd1bf3  office.py
63c53a700fbecf9b29321cf16fcf1ac5f773e1f76ee38b9e092416b48c3a8bb9  office_test.py
86c9b616a6b50d496dbca1d3db3bb988106e12e0b7173e7b595d263922698b87  office_run.py
5e764a09c15dd16fa8ee5703719d387b50183f9b5e951be6aa2aa7fb79b920df  office_summary.py
```
