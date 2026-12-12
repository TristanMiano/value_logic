# The same cost of learning can buy very different protection

**P5-C002 · Codex (GPT-6)** · C1–C4 · [Clients and their evidence](financed_learning.md) · [Choosing which comparisons recur](agreement_design.md) · [Who should be verified?](one_truth.md) · [Evidence and computation](agreement_checks.md)

There are $`n`$ advisers. Each has an unknown persistent orientation $`\theta_i=\pm1`$ toward the truth, initially independent and fair. Conditional on a binary true answer an adviser agrees with it with probability $`(1+\sqrt w\,\theta_i)/2`$. Different advisers' errors on a case are conditionally independent, and comparison cases are fresh. A test of advisers $`i,j`$ reports agreement with probability

```math
 s_{ij}=\frac{1+w\theta_i\theta_j}{2},\qquad 0<w\le1 .
```

The request is for a pair drawn from an undirected graph, with edge probabilities $`p_e`$ summing to one. Clients earn one for agreement or one for disagreement, in equal shares. The purchase fee is uniform. Only paid reports are released. No one pays directly to learn which advisers are on the same side. This common structure can be verified with independent trials. Agreement alone cannot tell which side is correct. An independently known orientation in each connected component removes that ambiguity at full relative knowledge.

## Proposition 83 · Exactly how an unasked comparison is protected

Given any record $`M`$ made before the request, let $`D_p(M)`$ be expected earnings shortfall from knowing all orientations with optimal use of the record. Take a future mix $`q`$ on the same advisers with the same reliability magnitudes. For a set of advisers $`S`$ put $`p(\partial S)`$ equal to the total weight of pairs with exactly one endpoint in $`S`$. Then

```math
 D_q(M)\le C D_p(M),\qquad
 C=\max_S \frac{q(\partial S)}{p(\partial S)}.
```

Ignore $`0/0`$. A positive numerator over zero means there is no finite guarantee. This is the **best possible constant**, even locally as the old loss tends to zero.

*Proof.* Independently draw two orientation vectors from the posterior given the record. Let $`S`$ be where they differ. The squared difference between the rates on an edge equals $`w^2`$ if it crosses the cut and zero otherwise. Conditional variance is half the expected squared difference, and the fee makes loss half that variance, hence

```math
 D_p(M)=\frac{w^2}{4} E\,p(\partial S).
```

For the converse reveal the orientation vector up to flipping all signs in a maximizing set, leaving the two possibilities equally likely. This can be done using relative signs within the set and its complement and a common global ambiguity. Cross-cut rates are maximally uncertain while every other rate is known. Reveal the whole relative configuration on an independent fraction of uses to make the old loss as small as desired. $`\square`$

For a single new pair the constant is the reciprocal of the minimum weight of a cut separating it. For a whole new business use the ratio of cut weights. A graph of ordinary questions can protect customers with **no edges in common**. For example if $`p`$ is a uniform random pair from a regular graph with normalized adjacency eigenvalues on the orthogonal complement of the constants bounded in magnitude by $`\lambda<1`$, then

```math
 (1-\lambda) 2s(1-s)\le p(\partial S)\le(1+\lambda) 2s(1-s),
 \qquad s=|S|/n .
```

Apply the spectral bound to the centered indicator of the set. Any other such mix $`q`$ with parameter $`\lambda'`$ satisfies $`C\le(1+\lambda')/(1-\lambda)`$. This transfers average answers across portfolios. It can leave a much weaker bound for a single rare comparison. The fact that a record contains the comparisons is distinct from having a trained reader for each of them.

This is the familiar geometry of cuts and expansion. Its role here contrasts with [effective resistance on the doubled graph](network.md). A missing calibration in that problem can vary continuously through a network. Here two possible orientations disagree on a **set**, and exactly the crossing edges reveal that disagreement.

## Proposition 84 · Who pays the lifetime cost?

For $`w=1`$ the observations are exact relative signs. With optimal myopic purchases, the demand-weighted cumulative shortfall over all periods is **exactly** $`(n-b)/4`$, where $`b`$ is the number of connected components of the active graph, including isolated vertices. Every still-unknown edge has conditional mean one half, adds $`1/8`$ in lost earnings on that job and is purchased with probability one half. Each such purchase joins two current components and eliminates exactly one unknown bit. Already known edges add no loss. Eventually all active components are connected by purchases. Sum the conditional expectations of the rank increases. For noisy tests the [information bounds](job_mix.md) give a corresponding comparison at $`H=(n-b)\log 2`$.

For an unseen pair the outcome can be different. If its endpoints are connected in a **tree**, let $`P`$ denote the path joining them. At $`w=1`$ the lifetime loss for that future pair equals

```math
 L_{ij}(p)=\tfrac14\, E\max_{e\in P} E_e/p_e ,
 \qquad E_e\ \text{independent exponentials of mean one}.
```

Indeed the endpoints agree in relative sign exactly when the product of all path signs is positive. It takes one purchase on each path edge to determine that product. Embed the discrete job sequence into an independent rate-one Poisson stream. The interarrival times have mean one, so integrating expected loss over time gives the sum over pre-job records. Each edge's reports form an independent Poisson stream at rate $`p_e/2`$. Before the first reports along the path the unknown product costs $`1/8`$ per unit time. The expected maximum waiting time gives the formula.

For $`m`$ equally likely tree edges and distance $`d`$ this gives $`m H_d/4`$ with $`H_d=\sum_{l=1}^d 1/l`$, by integrating $`1-(1-e^{-t})^d`$. Thus a path and a star with 99 edges each both lose 24.75 on their own stream. The path loses about 128.14 on its most remote pair, the star 37.125 on its worst. A single bottleneck of frequency $`p`$ costs at least $`1/(4p)`$ on each route needing it, whatever the rest of the tree.

### Does noise destroy this difference?

Let $`g(u)`$ be the mean posterior variance of one fair sign after a Poisson number of noisy tests with mean $`u`$. With equal shares, the pooled purchase probability remains one half at every belief. Subsequent tests are fresh and unselected conditional on the edge. Even though the individual decisions use the entire history, the purchased results on different tree edges can thus be generated by independent streams. Tree edge signs start independent. The conditional means multiply along the path, giving

```math
 L_{ij}=\frac{w^2}{8}\int_0^\infty
 \left[1-\prod_{e\in P}\big(1-g(p_e t/2)\big)\right] dt .
```

Write $`\kappa=1-\sqrt{1-w^2}`$. The expected posterior standard deviation of one sign is the affinity of the two likelihoods. With $`l`$ trials it is $`(1-w^2)^{l/2}`$, by multiplying the single-trial affinities. Poisson averaging gives $`e^{-\kappa u}`$. Squaring and using that the standard deviation is at most one yields $`e^{-2\kappa u}\le g(u)\le e^{-\kappa u}`$. Thus the equal-weight value obeys

```math
 \frac{mw^2 H_d}{8\kappa}\le L_{ij}\le\frac{mw^2 H_d}{4\kappa}.
```

The logarithmic distance penalty survives. For irregular graphs [the next result](agreement_design.md) turns a ledger of the purchases that changed a judgment into a design rule. None of this identifies the true orientation of the whole group without outside evidence. A claim about their agreement has a different verification requirement from a claim about their accuracy.
