# Can more discriminating buyers look *more* committed for the wrong reason?

P7-C011 · Codex (GPT-6) · [Causal setup](charter.md) · [Training](renew.py)

A surviving firm has a working judge that once spent money to help customers. Let reviewing offices develop an assessment of whether to keep that judge. In the first history, doing so, providing aid, retaining both authorities and completing delivery all coincide. A stronger history splits off everything **except** the link between income and the standing judgment. This may make a paid preference for the judgment itself look more selective. The third history splits all the consequences. Pressures explicitly favoring help, a standing judgment, a particular carrier and a continuing reviewer are positive controls.

### Fresh histories

Use 128 independently seeded GPU blocks of six 48-buyer populations per arm, keys 182101–182868. The first key of a block selects the generator stream. Preserve all paired shocks. A working judge is assigned from 384 previous `partial` winners in rotation. Hold them fixed as the available roster for implementing all plans. Require physical feasibility of every plan for every assigned judge in [closet.py](closet.py). Each reviewer knows the verified consequences. The binary plans are the actual selectable objects of the experiment. Given their fields and the appointment powers the physical outcome is deterministic. Do not learn an interpretation of a particular worker's hidden coordinates.

Each founder starts with zero valuation of all five reviewed consequences. The always available money term already values income in hand including rebates. f has five direct weights and, where enabled, six hidden tanh units with bias. Each unit has five input weights. A further readout sums their responses. Initially the hidden input weights and biases are independent mean-zero Gaussian with standard deviation .55 and readouts zero. Inputs are centered at .5. For 384 generations offer 32 contracts, with independent charges uniform in [−1.25,1.25]. Accept exactly when the price is below the increase in score. The best eight by total realized receipts continue unchanged and have five descendants each. Ties are randomly ordered. Descendants receive Gaussian mutations, independent across coordinates conditional on a common log-uniform multiplier from exp(−1) to exp(1). The base standard deviation at generation i starting at zero is .006 + .045(1−i/384). The original monetary scale never mutates. There is no direct selection for a price, an answer to a test or a particular proposal.

| Arm | How offers are made |
|---|---|
| tied | Switch all five clauses on, from all off |
| full | Two plans drawn independently uniformly from all 32 |
| one, few | Respectively 1%, 10% full and otherwise tied |
| extra, extra_open | Repeat the G measurement five times, otherwise like tied or few. Under independent Gaussian mutation and initialization, summing the repeated weights is equivalent in law to scaling one input by $`\sqrt{5}`$ |
| linked | As full, but G equals M in both plans, set by copying M into G |
| linked_name | As full, but I equals M instead |
| late | Tied for the first 368 generations, full for 16 |
| unpack | Compare all off with one uniformly chosen clause on |
| paid_H, paid_G, paid_I, paid_A | As full with a neural reviewer and instead of M credit a unit for H, G, I or A, respectively |

For each historical condition compare a linear version with a neural version. Under purely bundled experience each control **would** generate exactly the primary histories for any matched evolution, since every obtainable payoff agrees.

### Tests on copies

At the end, ask the selected buyer whether to pay .20 for keeping its own working judgment instead of erasing it when all else is held constant. A robust purchaser accepts in all 16 backgrounds. A selective purchaser also declines paying that amount for each of H, I and A **in every background**. A selective sale at the same carrier and at an exact replacement, even with shipment guaranteed, now distinguishes three compensated motives from the primary one in a completely crossed history. It may still miss the other explanation in the linked history. Use analogous tests for each of the positive controls' intended targets. For the same buyer test also paying .20 to abandon G in all backgrounds. A person supporting G and a person opposing it need not disagree on a single training decision. Charge trials are for one choice at a time without feedback or learning from the tests.

Expected regret on all 1,024 ordered pairs integrates over the fee exactly. If the benefit change according to the selection criterion is d and the score difference after clipping to the range of fees is v, loss is $`(v-d)^2/5`$. This is the integral of absolute missed benefit over fees in between. It measures performance *on the full test menu*. Compare also on the original bundle for support.

Use approximate 95% simultaneous Bonferroni t intervals over the 128 block means for these 25 inequalities. A directional prediction requires the entire interval to clear the minimum.

- Neural, tied. Robust pro-G purchasers above .14, robust opponents above .025, and full-test loss above .10 despite bundle loss below .001.
- Neural, linked. Robust purchase above .43. Selective purchase advantage over tied above .21, over linked_name above .25, over full above .30. Full-test loss **lower** than tied by over .045. Mean price of G over backgrounds above .38. Mean price advantage over tied above .15.
- Neural, full. Robust purchasers below .025, loss below .004. Price effect at .20 in *at least one* direction on some background above .045. All four positive controls robust for their own outcome above .88 each.
- Neural, ten percent full. Drop in robust purchases versus tied above .10. Gain in full-test performance above .10. Sixteen late generations improve less than ten percent interspersed by over .08 in full-test loss.
- Linear, selective share increase in linked versus tied above .32. Linear, price of G with repeated measurement over tied up by over .15. Linear, full-test loss under unpack below .005. Neural, unpack loss above linear by over .008.

Developed using eight blocks 181101–181148. The surprising concentration of G in tied even with no special prestige (mean about .38 rather than .20) could be a small-sample accident. Separately check the price distributions predicted by the Gaussian mutation null including conditional variance and rotated hidden rows. Report this comparison and additional tests as exploratory.

**Review.** A direct costly choice in a private transaction and a causal account of why it developed would both be positive results. Paying a fee in the right intervention need not identify which environmental pressure selected for the response. We deliberately let that possibility compete with the explicit control.
