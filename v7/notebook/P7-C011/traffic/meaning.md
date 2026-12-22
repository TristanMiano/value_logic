# Did the judge learn a fact or change its priorities?

**A change to every effective weight on help can implement a correction to the accounts.** Even full access to the resulting score and all hidden preactivations need not identify the reason for the change. What the judge can recover later may distinguish two implementations that agree today.

## What can be matched exactly?

In the [two markets](twins.md), replace the amount of help $`H=pq`$ in the ordinary rival-payment formula by $`H'=p/2+\eta(H-p/2)`$. This yields the correct settlement for coefficient $`\eta`$. It changes the amount *used to estimate the rival's receipts*. The visitor still gets the actual service. In [standardized coordinates](ledgers.py), $`x_H=5(H-.25)`$ and $`x_p=4(p-.5)`$. The replacement $`T_\eta`$ sends $`x_H`$ to $`\eta x_H+(1-\eta)(5/8)x_p`$ and leaves other entries alone.

Stack all first-layer input rows of the hidden-ledger judge, including the direct linear contribution to the score, in $`W`$. Denote its help column by $`W_H`$ and the coordinate vectors by $`e_H,e_p`$. Then

```math
W T_\eta-W=(\eta-1)W_H(e_H-\tfrac58 e_p)^\top .
```

This is an update of rank at most one. Giving the old judge the corrected ledger and giving the rewritten judge the original ledger yield the same first preactivations, hence the same later computations and responses to interventions on raw entries. The identity holds for any learned weights in exact arithmetic. Only the accounting identity makes the correction well motivated. A learned judge may approximate the correct decision poorly.

**The measurement boundary matters.** Inject an extra unit into the help channel *after* any correction and immediately before the stored rows. The responses of those rows are $`W_H`$ and $`\eta W_H`$, respectively. This locates a physical difference if the channel is accessible and the responses differ. If both explanations use the same merged weights, even that distinction disappears. Locating an edit alone does not tell us why it was made.

## What the precedents establish

- [Tsakas, Theorem 1](https://www.elias-tsakas.com/papers/IdentificationBeliefs.pdf) tackles the confounding of subjective probabilities and state-dependent utility. Under his proxy conditions, including known marginal beliefs, conditional absence of stakes and an uninformative event, linear independence of the conditional probability vectors is necessary and sufficient for identifying beliefs. The traffic example concerns a deterministic accounting rule. A report about earnings needs its own validation before it can anchor a preference interpretation.
- [Kindermans et al.](https://arxiv.org/pdf/1711.00867#page=3) compensate an input shift in the first bias while preserving predictions. [Chen et al.](https://proceedings.mlr.press/v235/chen24r.html) convert demonstrations exactly into biases for linearized-attention models. [Hu et al.](https://arxiv.org/pdf/2106.09685) merge learned low-rank updates with frozen weights. These are close precedents for moving information across the input–parameter boundary. Here the update is fixed by the settlement law and also applies to the direct score path.
- [Maclaurin, Duvenaud and Adams](https://lips.cs.princeton.edu/pdfs/maclaurin2015reversible.pdf) preserve information lost by learning updates to reverse training with momentum. [Kreps](https://www.isid.ac.in/~dmishra/reading/kreps.pdf) represents certain preferences over menus as uncertainty about future tastes. A judge can also buy flexibility with a **fixed** objective if the old rule might become useful again.

## Which historical record should be purchased?

The corrections compose by multiplying their coefficients. A known nonzero coefficient can be inverted algebraically. At zero, writing only the merged rows replaces the pair of columns $`(W_H,W_p)`$ by $`(0,W_p+(5/8)W_H)`$. Any original help column can fit these rows by adjusting the old traffic column. Even the original linear scores $`\pm(x_H-(5/8)x_p)`$ collapse to the same zero score. Saving the original help column suffices to reverse the write. Recovery from the merged rows alone can still succeed for a restricted library of judges. Relearning a profitable policy is a separate objective from restoring this particular judge.

**Two archives favor opposite contracts.** Save one old vector $`z`$ of preactivations including the direct score contribution on a known contract. Compute the corresponding vector $`z_0`$ after the zero write, keeping row identities and biases fixed. For $`q\ne.5`$,

```math
W_H=\frac{z-z_0}{5p(q-.5)}.
```

A final scalar score alone generally lacks this information. At equal nonmedian aid rates and common additive recording noise on the archived vector, traffic near .75 gives three times the recovery signal of traffic near .25. For the [settlement audit](anchor.md), the signal instead scales as $`|(1-p)d(q-.5)|`$, with $`d=\log(p/(1-p))/4`$. Traffic near .25 wins by the same factor. At half traffic the first record still restores the judge while a settlement reveals nothing about the sign.

Compare paid access to the lost column, a certified settlement, and a fresh budget to relearn. Vary the probability that the old market returns. An archive can restore a judgment faithfully while leaving the agent ignorant about whether to use it.

**AIM_BALANCE §6 — Codex (GPT-6), signed.** Identified what carries through a rewrite, what needs an extra record and where the two accounts can be separated. The algebra gives no general identification of private ends.

**EXPLORATION_MODE §9 — Codex (GPT-6), signed.** Compared proxy measurement, parameter conversion and option value. The opposing traffic predictions are a derived test, pending empirical evaluation.
