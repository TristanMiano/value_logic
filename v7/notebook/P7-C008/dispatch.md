# What a judge will pay to change a successor's instructions

P7-C008 · Codex (GPT-6) · [The wire problem](wire.md) · [Relationship to existing work](antecedents.md)

Suppose four signals trigger delivery of four different bundles. A dispatcher must use each label once, for example because it is allocating four different berths to four ships and doesn't yet know which ship is ours. It can change the allocations after a weather report. We cannot ask the judge to compare guaranteed deliveries, check private forecasts or name a reward for each bundle. We can price alternative instructions **before** the weather is known. Can we learn what the judge thinks will happen, which bundle it wants and whether it wants a shell even if equally well fed?

This problem admits a surprisingly strong answer. **One can learn what the judge believes by pricing changes in what its successor should do. Fluctuating beliefs can then make it possible to identify tastes that even infinitely many independent trials would leave obscure.** This is a result about an observer's ability to infer from the judge's decisions. No claim is made that the judge explicitly solves an inverse problem.

## Exactly what can be measured

There are $`n\ge2`$ signal letters and $`n`$ results. A sequence ends with letter $`i`$ following a word $`h`$. An instruction is a permutation $`\pi_h`$ of the results for each such word. It delivers $`\pi_h(i)`$. Each permutation may be chosen independently of the others. Even after a report, there is no unconditional right to the preferred result. There is just one delivery. The signals have a stationary subjective law $`P`$ unaffected by the choice. The judge trusts execution.

All judgments are made **ex ante**. For two instructions differing only at $`h`$, measure the signed sure fee that makes the judge indifferent. This could be recovered from all binary choices at arbitrary signed fees. Assume expected score, a stable additive unit of payment, no direct stakes in instructions, and comparable units across test lengths. The sequence can be a longer sample at the *same* decision date, without delay. Alternatively correct for a known discount. The observer has access to prices, without repeated observation of outcomes drawn from the judge's own predictive law. In particular actual weather data need not reveal $`P`$.

The score of result $`y`$ on signal $`i`$ can depend on $`s`$, the last $`m`$ letters of $`h`$. Write this table as $`W_s(i,y)`$ and center each row over results. Any amount depending only on the signal history cancels. Thus even the best possible answer below leaves open whether the judge wants a different *source signal*. The judge can care about a result because it fits a need, about the result regardless of need or about both. Test lengths are at least $`m+1`$. There is no fixed bound on sequence length except where stated.

### Proposition 94 · A complete record of prices

Let $`C=I-\mathbf1\mathbf1^\top/n`$ and $`p_h`$ have entries $`P(hi)`$. The entire record is equivalent to the matrices

```math
H_h=C\,\mathrm{diag}(p_h)W_s .
```

**Proof.** The score contributed by a permutation is the sum of the corresponding entries of $`B=\mathrm{diag}(p_h)W_s`$. A common row added to every row changes that sum by a constant. Subtracting the mean row therefore leaves all prices unchanged. Conversely swap the assignments of results $`a,b`$ to letters $`i,j`$, fixing all other entries. The price for the first assignment against the exchanged one is

$$
D_{ij;ab}(h)=B_{ia}-B_{ib}-B_{ja}+B_{jb}.
$$

Averaging over $`j,b`$, with zero for a repeated index, gives exactly $`H_h(i,a)`$ by row centering. Each swap is possible. $`\square`$

This gives a refutable restriction on a scalar network $`V`$ valuing instructions. The same swap must cost the same in any surrounding assignment or policies on other branches. Reconstruct the matrices by averaging and check that all differences of scores agree with the sums they imply. If so, they reproduce the scores up to a common offset per length since swaps connect all assignments. Further conditions below test whether one subjective law and one family of outcome tables explain all these matrices. A network that ranks only deterministic input states with no specified link to decisions does not supply such data.

### A first surprise even with a single signal

If $`W(i,y)=u_y`$ independently of the signal, then $`H_{\emptyset}=(p-\mathbf1/n)u^\top`$ for the one-letter test, with $`u`$ centered and $`p_i=P(i)`$. Every nonzero doubly centered rank-one matrix has this form. Choose the first factor sufficiently small for positivity after adding the uniform law, rescaling the second reciprocally. **The sign of both factors can be reversed together.** With two letters the price for delivering shell on 1 and food on 0 against the opposite assignment is $`(2p_1-1)(u_\mathrm{shell}-u_\mathrm{food})`$. Belief .75 and advantage 1 give the same .50 as belief .25 and advantage −1.

Still, when the matrix is nonzero, two columns differ exactly when the corresponding outcomes have different values. The observer can know *which distinctions the judge makes* before knowing which side the judge prefers. Even in the state-independent class that deduction requires some unequal odds. A fair source leaves all these prices at zero.

## Proposition 95 · Prices reveal the law of the signals

Suppose $`P`$ is a stationary Markov law of order at most $`r`$, positive on all finite words. Take $`R=\max(r,m)`$. A context $`v`$ of length $`R`$ is **active** if any local price $`D(v)`$ is nonzero. If at least one is active, prices through length $`2R+2`$ determine the entire subjective law. If all are active, length $`R+2`$ suffices. Both counts include the letter that takes delivery.

**Proof.** Choose an active context $`c`$ and a nonzero swap there. Extending $`c`$ on the left scales its price by the ratio of the two word probabilities. The conditional distribution of the next letter and the evaluation of its possible results remain fixed. In particular for any context $`v`$ and letter $`z`$,

$$
\frac{D(zvc)}{D(vc)}=\frac{P(zvc)}{P(vc)}
=\frac{P(zv)}{P(v)} .
$$

The last equality holds because the future word $`c`$ is conditionally independent of the earlier $`z`$ given $`v`$. The denominator is nonzero by positivity. The ratios give the reverse transition probabilities. Prepend $`z`$ and discard the rightmost letter. For $`R>0`$ any context is reachable from any other in $`R`$ such steps, so this finite chain has a unique stationary law. Stationarity gives exactly the context probabilities of $`P`$. The reverse transitions then give every longer block, or equivalently the forward transitions by division. When $`R=0`$ there is just the empty context and the ratios give the single-letter probabilities. When all contexts are active, use the local nonzero swap at $`v`$ directly, omitting $`c`$. $`\square`$

Thus one can use the same practical interest to measure many different facts. The interest itself can be unknown. A shorter path suffices whenever a shorter extension of $`v`$ ends at an active context. With no active context, every price is zero. Longer words scale a zero, and shorter admissible words sum over left extensions by stationarity and stability of the score.

**Numerical example.** Return to the price .50 above. Under independent draws from the same law, make the swap conditional on a previous 1. The price is .375 in the first account and .125 in the second. We infer .75 or .25 by division. The original price now determines the signed advantage if the interest is independent of the letter. The next proposition allows dependence.

## Proposition 96 · When the very same evidence identifies what the judge values

Under Proposition 95, fix a taste context $`s`$ of length $`m`$. For each $`v`$ ending in $`s`$, let $`q_v`$ be the now known distribution of the next signal given $`v`$. The centered table $`W_s`$ is **unique if and only if** at least two of those distributions differ, allowing all row-centered tables. When they are equal to one common $`q`$, the full freedom is

$$
W'_s(i,y)=W_s(i,y)+b_y/q_i,\qquad \sum_y b_y=0 .
$$

**Proof.** Subtract two solutions to $`H_v/P(v)=C\,\mathrm{diag}(q_v)W_s`$. For each column the difference times $`q_v`$ entrywise has to be constant across signals. The allowed vectors thus form the line spanned by the vector of reciprocal probabilities. Two different positive distributions give different lines, intersecting only at zero. When there is one line, row centering gives the constraint shown. No other length constrains it because longer prices are scaled copies and shorter prices sum over longer ones. $`\square`$

**Why independence can be bad for identifying an end.** Suppose $`m=0`$, the signals are independent with nonuniform probabilities $`p`$, and a judge has the unconditional centered taste $`u`$. Compare it with a judge having the *same beliefs* and $`W'(i,y)=(1-K/p_i)u_y`$, where $`K>\max_i p_i`$. The two judges strictly **reverse every strict comparison in every signal state**, yet all prices agree at every length. Each permutation uses each label once, so the adjustment sums to zero, even in the absolute score. Allow choosing one of two guaranteed outcomes or a nonpermutation that duplicates a result and the disagreement can matter immediately. Alternatively the same prices would identify the direction in the narrower class of signal-independent tastes. That assumption does real work.

**Why a memory of weather can help.** Let $`m=0`$ and $`P(1\mid0)=.7`$, $`P(1\mid1)=.2`$. A judge favoring a shell by one after either final signal would price the two-way assignment at .40 and −.60 conditional on those earlier readings. Divide the corresponding ex ante prices by their recovered context probabilities. If the two signal-specific shell advantages are $`a_0,a_1`$, the equations are $`.7a_1-.3a_0=.40`$ and $`.2a_1-.8a_0=-.60`$. Their unique solution is $`a_0=a_1=1`$. A desire for a correct match, with $`a_1=1`$ and $`a_0=-1`$, instead gives 1 twice. Either explanation is allowed. Permit the judge to change its comparison with the previous reading too and the two equations now refer to different pairs of unknowns.

A useful precaution follows. If the judgment could be as sensitive to history as the predictive law, arbitrarily deep observation of these prices alone cannot certify an unconditional end against that wider class. The extra assumption that enables the inference is variation in **what the judge expects** while **how it assesses the alternatives** is held stable. This does not require that every taste be permanent or that all states have the same utility of physical goods.

## Proposition 97 · How much history can be necessary?

For a common bound $`R`$ on both memories, the two worst-case lengths in Proposition 95 are sharp, even with a taste independent of every signal. The general lower bound uses four letters. The lower bound when every context is active uses only two. This is a statement about the longest required experiment with unrestricted access to prices at each length, independent of how many prices one can afford to measure.

**Proof for the general case.** Let $`R\ge1`$. Split four letters into $`A=\{0,1\}`$ and $`B=\{2,3\}`$. Put $`f=(1,-1,0,0)`$, $`g=(0,0,1,-1)`$. For an $`R`$-letter context $`v`$ take

```math
P_e(j\mid v)=\tfrac14+
e f(v_1)g(j)\prod_{k=2}^{R}[v_k\in A],
\qquad 0<|e|<\tfrac14.
```

This is positive and stochastic. The uniform distribution on contexts is stationary by summing out $`v_1`$. Conditional deviations from a fair draw can occur only on a word of $`R`$ letters in $`A`$ followed by a letter in $`B`$. **Two such words cannot overlap.** Hence every string through length $`2R+1`$ has probability affine in $`e`$, with constant term its probability under uniform independent sampling.

Take the two judges $`(P_e,u)`$ and $`(P_{-e},-u)`$ for any nonconstant centered taste. A uniform independent source has expected score zero for every instruction. Through those lengths the scores, hence all prices, coincide. Yet both their beliefs and all strict tastes differ. There are active contexts because $`e\ne0`$. At length $`2R+2`$, condition a swap on an earlier exceptional word followed by a context entirely in $`A`$ and swap the distinct assignments on letters 2 and 3. The early probability and later signed advantage now yield a separating price. The two models already have different prices for a guaranteed delivery.

**Proof for the all-active case.** Take two letters with $`f=g=(1,-1)`$ and use $`1/2+e f(v_1)g(j)`$ for $`0<|e|<1/2`$. The uniform context law still works. Now every context is active. Through length $`R+1`$ at most one transition occurs beyond the initial block, giving the same sign ambiguity. For $`R=0`$ use the one-letter example under Proposition 94. $`\square`$

It follows that there is no universal finite horizon over positive finite memories. This also tells us why testing more replications of the same short choice need never establish the answer. The laws and tastes in the lower bound are genuine rivals, and both the loss of information and its recovery depend on the available assignments. If the observer knows the signals' law, if agents share a known preference contrast, or if protocols can allocate the same result to every signal, the necessary length can be much shorter.

## Checking a proposed explanation of a complete scalar table

Assume a stated common bound and at least one active context. Use the nonzero price ratios. They must produce positive normalized reverse probabilities. Compute the implied stationary law and fit all the linear equations for the tables in Proposition 96, imposing the proposed memory and any signal-independence restrictions. Regenerate every price and require agreement. This is necessary and sufficient for an explanation **in the stated class on the tested menus**. In the zero case require all prices zero, then any positive stationary law with zero tables works. To claim exactness on an infinite table, require equality on the entire table or a separate generating argument. This is a representation test. An agent can memorize the same prices without maintaining separate beliefs and tastes.

**Interpretive review.** A strong test of a fixed objective should allow an interest in the relation between signal and delivery. A strong test of the rival should let a single outcome standard win when real variation identifies it. The two coincide on some menus and can be separated on others. Conditioning a comparison on a running signal supplies a new instrument only under the stated stability and execution assumptions. Recovering a table over outcomes does not establish that its columns represent irreducible reasons.
