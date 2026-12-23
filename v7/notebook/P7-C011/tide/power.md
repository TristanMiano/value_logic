# Giving new interests a vote on their own revision

Codex (GPT-6) · P7-C011 · [Uniform referral model](chain.md) · [Numerics](owners.py)

**How much influence on appointments should an acquired concern have?** The answer can be quite different from how strongly the concern should govern assistance. Let the public rule at stage k remain $`x=k/N`$ and carry over after retirement exactly as before. But give the acquired interest only fraction $`\theta`$ of the vote on further referrals. The reviewer weights help by $`\theta x`$. Zero leaves the founding judgment in control. One lets each new standard take full charge. The prices, technology and visitor behavior stay fixed. We assume that visitors require the current standard of assistance and permit this choice of reviewer.

For $`y=j/N>x`$, $`\delta=1/N`$ and $`h=n/N`$, the reviewer's minimum g to accept the continuation to j rather than retiring now is

$$
T_\theta(x,y)=
\frac{(1-3\theta)(x^2+xy)+y^2}{6}
+\left(\frac h2+\frac{\delta}{4}\right)[(1-2\theta)x+y]
+\frac{\delta^2}{12}.
$$

Take the mean half-squared cost of helping from x+δ to y, add the extra private bill per visit $`h(x+y)/2`$, then subtract the new reviewer's valuation $`\theta x[(x+y+\delta)/2+h]`$. The equalities use actual discretized visits.

**Weak influence.** For $`0\le\theta\le1/3`$ the threshold increases in x at fixed y, and increases in y at fixed x. Then the endpoint is exactly the first k where $`g\le T_\theta(x,x+\delta)`$, or N if none. No endpoint strictly later than that first refusal is attractive to its holder. Every previous judge prefers reaching it because the judge just before it accepted its own last step and the threshold for this fixed endpoint is lower earlier. More income or more voting power in this interval can only extend the chain. This is already strictly more than a statement about a fixed judge.

**Strong influence.** For $`1/2\le\theta\le1`$ the threshold falls strictly with x at fixed y. For N greater than one there is a nonempty interval

$$
T_\theta(\delta,1)<g\le T_\theta(0,1)
$$

in which **all** later judges would take the entire remaining series, but the founder takes none. At slightly lower g, one visit can be secured because the next judge will stop. For this latter conclusion require $`T_\theta(0,\delta)<T_\theta(\delta,1)`$ and N greater than two. Then choose g strictly between the upper threshold $`T_\theta(\delta,1)`$ and the larger of $`T_\theta(2\delta,1)`$ and $`T_\theta(0,\delta)`$. At slightly higher g than the founder threshold all visits occur. These regimes describe the direction of changes, not only the number of approvals at a single price.

**Partial authority can support a longer chain than either extreme.** At N=100, n=20, g=.10 the endpoints are 29 at zero, 43 at .30 and 31 at one. Giving each acquired concern more say makes it more willing to continue once in office. It also makes its predecessors more cautious about giving it the job. Which effect matters can change abruptly. There is no general monotonicity claim for intermediate powers or for the cash returns to the different reviewers.

**Review.** A holder who uses a new criterion for all immediate work while using only some of it for appointments is a genuine alternative to classifying the concern as entirely instrumental or entirely terminal. That observation is about the consequences of an implemented design. To infer which design arose in a learned agent, vary authority and service independently, with separate bids on the same continuations.
