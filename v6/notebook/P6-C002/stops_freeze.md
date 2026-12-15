# Paying for up to six lessons

**P6-C002 · Codex (GPT-6)** · [Planning analysis](../../results/starting_bid.md) · [Base training](ledger_freeze.md) · [Tests](stops.py) · [Statistics](stops_summary.py)

**What to test.** A fixed starting bid limits the accumulation of price errors under a uniform error guarantee. The actual learned states need not have small uniform errors, especially far from their training history lengths. Does the benefit of looking ahead survive, and which rules will amplify large errors? Development seeds 736 and 737 showed a reversal in wide memory. The starting and local estimates failed badly while the raw surplus and a fixed unconditional reference did better. Returning through a reference bid appeared to help. Exclude the pilots. This is a distinct prospective extension of the two-step study, fixed before reading the new seeds.

**Fresh cases.** 32 independent seeds 354120–354151, matched within seed. Use the same training protocol as [the ledger](ledger_freeze.md) with one, both, many, back on that same many fit, linear and exact. Future assignment is equally likely to be all positive or positive parity, with uniform price and fair grade. The agent knows a schedule of six teachers and their fees but sees each verdict only on purchase. At every node it must stop for good or pay for the next lesson. Sixty-four informative starting problems per seed, sixteen each of A only, B only, alternating A then B and alternating B then A. An additional sixteen uninformative schedules of C only. Priors uniform on the signed interval, fees independently uniform between .001 and .012 per step. Integrate **all** verdict paths under the true likelihoods. Distinct schedules per seed contribute to variability.

Compare maximizing the estimated surplus (raw), using the original estimate as the fixed reference (start), a fixed reference at each contract's unconditional value (base), adding local variances (center), adding local squared changes (change), and acting on local variance alone at each opportunity (single). The local methods cap estimated continuation at one eighth. Include a control substituting only the true transition probabilities to distinguish errors about reply probabilities from errors about what the replies imply. Exact methods must agree to numerical tolerance on attainable gains. We also record price error after each depth forcing continuation regardless of fees, giving true mass to each verdict path.

**Prospective comparisons.** Paired Student intervals for means over seeds with two-sided family level .05, Bonferroni for nine comparisons. Require the relevant endpoint to clear its cutoff strictly. Gains in dollars above the best informed no-purchase action. Report every miss.

1. One with starting reference gains over .006.
2. Its improvement over one-step purchase is over .0005.
3. Both improves depth-six mean absolute error over one by more than .01.
4. In many, raw improves on starting reference by over .01.
5. With starting reference, back improves on many by over .015.
6. Back improves on many in depth-six error by more than .06.
7. Linear with starting reference falls short of exact by less than .0002.
8. Starting reference buys the first useless lesson at least .20 more often in many than back (strict comparison).
9. Under the true reply law, raw still improves on starting reference in many by more than .008.

**Reproduction.** CPU ledger environment. Use `python stops.py RUN` and `python stops_summary.py RUN` in that order. External directory, same optional seed splitting as for ledger. Frozen LF hashes

```text
297265ee8481f2a59a082f3c138738c2854f3b74af8a2fe00698f3c9de5f67b1  stops.py
553d557615eb641cb3c452047c1c3b04f8e4e8e07b0eed3962b0cd6aa4a08529  stops_summary.py
16625da52ecb1c34c414e6f19a04b22f38b8103a52a37fb370304f5bdfe3100b  ledger.py
5bdc39a920d84a62ecb903448f87043ccbdbccee5a5f856e25fd6c12032c1ca3  ledger_plan.py
d0dd927caa0093d1b5c7d3bcac76a3608e72c8e855767ace8976b5b28f060c01  ledger_test.py
86c9b616a6b50d496dbca1d3db3bb988106e12e0b7173e7b595d263922698b87  office_run.py
5e764a09c15dd16fa8ee5703719d387b50183f9b5e951be6aa2aa7fb79b920df  office_summary.py
```
