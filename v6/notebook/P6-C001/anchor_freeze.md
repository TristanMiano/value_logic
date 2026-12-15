# Can a change in coordinates manufacture transfer?

**P6-C001 · Codex (GPT-6)** · [Reason](../../results/basis.md) · [Local observations](timing.jsonl)

Keep the [carried price study](carry_freeze.md) on cells with an eight-unit last layer. No labels for draws. Development reran seeds 82101–82180 with `axes.py` in the single-model batch, which gives slightly different fits from joint packing. Across them, rescaling 64 first-layer units independently by factors log uniform from .1 to 10 (32 draws per case) reduced the first reader from 93.44% to 85.34%. A basis-independent penalty using two kinds of real training variation reached 92.34%. This penalty was selected after trying weights .01, .1, 1 and 10 and the individual variations. The new pipeline was smoke-tested on 82115.

Freeze on 96 **fresh** splits and initializations 101101–101196 with original two-model packing. Use the cell model and equal split weighting as before. Evaluate decisive positions with exact uniform tie breaking. Use the same independently defined earlier score estimate and training boards. Center both old scores and activations on the earlier cases. Replace the ordinary penalty with half the average **variance within a symmetry orbit** plus half the average **variance given hole count and continuation status**, both over all old training inputs, weighted by case. Revert to the ordinary network comparison when the desired contrast is outside the span. Use SVD relative cutoff $`10^{-8}`$ and relative distance $`10^{-6}`$. A new random orthogonal mixing before and after a geometric scaling from .1 to 10 checks numerical stability. Report any choice change. This last test is on a recoded interface. Individual positive neuron rescalings with inverse outgoing compensation also preserve the original ReLU architecture.

Four directional primary predictions, measured in paired draw fractions on the same trials.

- The unadjusted ridge reader of first activities beats its mean over the 32 independent random neuron rescalings.
- The reader using the two types of variation beats the ordinary network choice.
- It beats the same procedure on untrained first activities with the same earlier scores.
- It beats the corresponding procedure on the last activities.

Report means, paired SDs, Student intervals and two-sided tests adjusted by Bonferroni at family level .05. At individual SDs of .1 to .2, targeted half widths are about .026 to .052. Compare also with unit normalization, the original ridge and rotation averaging, with any further intervals pointwise. Use `python anchor.py anchor.csv` to generate or summarize, and a new output filename to rerun. Keep old study sources fixed as in [their protocol](erasures_freeze.md).

```text
93d0ce01377bb0fb95e1cbabb1294a87c4a1e0a922273b9274592c3cfd76f1a7  axes.py
d8b89f78bdcc89d4fa06000be40f97464e30aec0e355d70cb0cfd741f6db03ae  anchor.py
```
