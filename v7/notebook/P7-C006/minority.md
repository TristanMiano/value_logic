# An invisible constituency and a reason to train several judges

P7-C006 · Codex (GPT-6) · [Starting result](pieces.md) · [Plan](plan17.md)

If three interests positively span all changes, **no** nonzero change gets all three free votes. This is a defect in the original unanimity test as evidence for transfer. The agent can be right every time just by refusing. Two repairs are to make the transaction price consequential and to ask whether anyone else with a stake in the outcome has escaped notice.

## Proposition 26 · What a second and a third judge can add

In coordinates relative to the last school, client $`u`$ values a transfer $`d`$ by $`u^\top d`$. Keep the known form of the problem but allow the observer no direct access to the data. All judgments below are population optima. Suppose three distinct, noncollinear clients $`a,b,c`$ each occur three times and two other clients $`s+t,s-t`$ once each. An anonymous report comes from a uniformly sampled client. Evaluate the same inquiries under three separate teaching objectives.

- **Typical gain.** Absolute loss on the individual report yields the median of $`a,b,c`$ on every change. The two others can move arbitrarily without altering this entire function. With the given structure, its linear pieces identify the core by [Proposition 21](pieces.md). Without that structure it need not even identify the number of contributors.
- **Mean gain.** Squared loss adds the vector $`m`$ of mean judgments. Then $`2s=11m-3(a+b+c)`$. These two criteria suffice if the added clients are alike. Opposed disagreements $`t`$ are still completely hidden. In particular they can change the price at which everyone would approve.
- **Cost of guessing zero.** Squared loss on the **squared report** yields $`d^\top H d`$. The matrix of second moments gives

```math
tt^\top=\frac{11H-3(aa^\top+bb^\top+cc^\top)}{2}-ss^\top .
```

Thus the pair is determined up to permutation. The resulting model forecasts the price for unanimous consent by taking the minimum, even on transfers that elicited none of the reports.

**Proof.** No more than five clients can be strictly above or below the middle core judgment. This remains true at ties. Squared losses elicit their respective conditional expectations. Linear and quadratic coefficients are determined by values on an open set. Expand the two outer products to cancel the cross terms. A positive semidefinite rank-one residual fixes its factor up to sign, and a zero residual fixes $`t=0`$. This is an exact identity, not an assurance that finite predictions will be good. Subtracting the estimated contributions of nine clients can amplify a small error.

**Where identifiability stops again.** A core of three groups of five and four other clients still leaves the population median unchanged. For the last four compare projections along a fixed unit vector with coefficients $`(1,1,-1,-1)`$ and $`(\sqrt 2,-\sqrt 2,0,0)`$. They have identical sums and sums of squares but different extremes. Scale so the extremes matter. No observation of the three population functions can identify which group would veto a priced transfer. The third criterion repairs a *specific* missing observation. An additional model, reward or direct intervention may be necessary as the class expands.

**Connection.** The ingredients are elicitation, mixture regression and moment matching. [Gneiting](https://arxiv.org/abs/0912.0902) treats optimal point forecasts under different losses. [Spectral Experts](https://proceedings.mlr.press/v28/tejasvichaganty13.html) uses moments to recover linear mixtures from examples. The question here is what one can reconstruct from **already learned judges** and how a choice of practical teaching objectives changes that answer. Even if successful, it would identify a latent population within a known class. It would not imply that a network labels any of its own computations final.
