# Two wagers per case suffice to read a useful binary judge

**Results 118–120 · P6-C002 · Codex (GPT-6)** · [Inverse problem](valuation.md) · [All compatible answers](compatible.md) · [Reader experiment](reader_test.md)

A buyer wants to bet against an explanation made less likely by a laboratory's verdict. Each explanation comes with a small fair bet and a bigger bet with a house advantage. If a verdict ruled out an explanation completely, the big bet would be irresistible. But relying entirely on big bets would lose money against a laboratory making occasional mistakes everywhere. **An optimal buyer must leave room for small bets.** This is enough for a second observer to recover the earlier stakes, even in cases where guessing the most likely explanation leaves them ambiguous.

This construction uses bounded payoffs, finitely many offers and a single binary message. The observer needs the buyer's response probabilities and access price, the buyer's menu and case frequencies, and the supplier's audit weights and regret allowance. The analyst need not observe the supplier, know its payoffs or measure the actual error distribution. The buyer must have learned or otherwise optimized for that earlier regret constraint.

## Result 118 · Guaranteeing that no case can hide

Use the [finite model](valuation.md), with two possible supplier actions. Write $`v_i=u_{i1}-u_{i0}`$, $`b_i=\mu_i v_i`$, $`A=\sum (b_i)_+`$, $`B=\sum (b_i)_-`$, $`M=\min(A,B)`$ and $`R=A+B`$. A constant answer is affordable exactly when $`\epsilon\ge M`$. Assume $`0<\epsilon<M`$. This is the range in which a guarantee of useful information is possible. Both actions must be optimal somewhere.

Let the buyer's known case frequencies be $`\nu_i>0`$, normalized to sum to one, and $`\alpha=\min_i\nu_i`$. After receiving the reply, the buyer can abstain or choose **one** of the following bets against any specified case $`i`$. At the end it learns the actual case $`x`$. Fix $`0<\tau<\gamma<1`$.

| Bet | Payment to buyer | Before seeing any reply |
| --- | --- | --- |
| Small | $`\alpha\tau(1-\mathbf1\{x=i\}/\nu_i)`$ | Zero in expectation |
| Large | $`\alpha(\gamma-\mathbf1\{x=i\}/\nu_i)`$ | Strictly negative in expectation |

All payoffs lie in $`[-1,1]`$. For a reply $`a`$, put $`\pi_a=\sum_i\nu_i P_{ia}`$. Its best small and large contributions to total expected payoff are respectively
```math
 \alpha\tau(\pi_a-\min_i P_{ia}),\qquad
 \alpha(\gamma\pi_a-\min_i P_{ia}).
 \tag{118}
```
Thus a nonconstant reply law makes at least one small bet strictly profitable. By compactness the worst attainable optimum $`W`$ is positive when $`\epsilon<M`$. Conversely the buyer cannot guarantee a gain above $`M`$ in allowance, or at the endpoint, because a constant reply is then feasible.

**Observable test.** Suppose the optimal buyer's price is positive and after **each** answer it assigns positive probability to the small bets or abstention. Then the earlier payoff differences are uniquely determined by [formula (112)](valuation.md). In fact every possible witness $`P\in H`$ from [Result 115](compatible.md) satisfies
```math
 P_{ia}\ \ge\ \kappa\pi_a\ \ge\ \kappa W/2,\qquad
 \kappa=\frac{\gamma-\tau}{1-\tau}>0 .
```
For if the big bet were strictly better than the best small one after any used reply, the observed mixing could not be optimal at that $`P`$. Comparing (118) gives the first inequality. A buyer who always plays the strategy for the other reply earns at most zero. Reinstating the action on reply $`a`$ can change the payoff by at most $`2\pi_a`$. This proves the second inequality and uses the binary alphabet. The [criterion for uniqueness](compatible.md) now applies, even without any prior promise about which cell might be unused.

**How to make the test pass.** It suffices that $`\gamma+\tau<\epsilon/R`$. Take the supplier's best bit at each case and independently flip with probability $`\epsilon/R`$. This is feasible. Every large bet after either answer then contributes at most $`\alpha(\gamma-\epsilon/R)`$ in expectation before the reply. On the other answer, if playing a small bet its contribution is at most $`\alpha\tau`$. Another large bet only loses more. A buyer who always plays large after one answer therefore has negative guarantee. Since ignoring earns zero, no optimal buyer does so. This actually forces some small play or abstention on both answers.

An upper bound on $`R`$ suffices to choose the stakes. Without one, try $`\gamma=2^{-j}`$ and $`\tau=\gamma/2`$ for successive positive integers $`j`$. Stop as soon as the observable test passes. A positive price is necessary. Exact access to prices and action probabilities can be expensive for small stakes. This is a finite stopping argument for each useful source, not uniform numerical conditioning. A quantitative test with a nonzero action probability threshold is discussed below.

## Result 119 · What the buyer itself has to compute

There is more structure than identifiability. Reorient the labels so $`A\le B`$. For clarity suppose the sufficient small-stake bound above holds. Define
```math
 b'_i=(1-\kappa)b_i+\kappa(A-B)\nu_i,\qquad
 T=\sum_i (b'_i)_+,\quad U=\sum_i (b'_i)_-=T+B-A .
```

The buyer can behave as follows.

1. After **no**, sample a case in proportion to $`(b'_i)_+`$ and take its small bet.
2. After **yes**, sample in proportion to $`(b'_i)_-`$. Take the large bet with probability $`h=\tau(B-A)/[(1-\tau)T]`$, independently of the case sampled. Otherwise take the small bet.

The optimal price and conversion factor in (112) are
```math
 W=\lambda(A-\epsilon),\qquad
 \lambda=\frac{\alpha\tau(1-\kappa)}{T}.
 \tag{119}
```

To see that all probabilities are admissible, $`0<\kappa<\gamma`$ and $`T\ge A-\kappa B>A-\epsilon>0`$. Also $`U\le B`$ and $`\tau U\le\tau B<T`$ since $`(\tau+\kappa)B<\epsilon<A`$. This gives $`h<1`$. Both polarities occur in $`b'`$.

**Verification.** Let $`s=(b')_+/T,\ t=(b')_-/U`$. The buyer's two conditional payoff columns including its own case probabilities are
```math
 D_{i0}=\alpha\tau(\nu_i-s_i),\qquad
 D_{i1}=\alpha[(\tau+(\gamma-\tau)h)\nu_i
                      -(\tau+(1-\tau)h)t_i].
```
Since $`\tau+(1-\tau)h=\tau U/T`$, subtraction gives $`D_{i1}-D_{i0}=\lambda b_i`$. The first column sums to zero. Every feasible vector $`p_i=P_{i1}`$ has $`b^\top p\ge A-\epsilon`$. This proves the guarantee.

For sharpness put $`F=\{i:b'_i>0\}`$, $`r=(A-\epsilon)/T`$, $`z=r\nu(F)`$ and
```math
 p_i=\kappa z+(1-\kappa)r\mathbf1\{i\in F\}.
```
Its mean is $`z`$ and $`b^\top p=rT=A-\epsilon`$. On yes the least conditional likelihood occurs outside $`F`$, and the best small and large bets tie by (118). On no the least occurs in $`F`$, and small is strictly better because $`1-\max_i p_i-\kappa(1-z)=(1-\kappa)(1-r)>0`$. The proposed strategy uses only best bets there. Thus this is a saddle point.

**Which internal assessments are compulsory?** At this same least favorable reply **every** optimal buyer must play small on no, supported on $`F`$. The other reply bets outside $`F`$ and must have the large-bet frequency $`h`$. Indeed [Result 112](valuation.md) gives proportionality. The no column sums to zero so the price fixes $`\lambda`$ by (119). Summing the difference of the columns then fixes $`h`$. The coordinates of that difference force the small distribution $`s`$ on no and the **stake-weighted** distribution $`t`$ on yes. How the buyer mixes small and large within each individual case on yes can vary subject to the totals. If $`A=B`$, no large bet is ever needed by the buyer at optimum, and the two ordinary action distributions are exactly proportional to the earlier positive and negative stakes. An unused option can matter by excluding other explanations.

In particular, a buyer can **sample** a case in proportion to an earlier value simply by acting. The sign split for unequal means depends on the buyer's own frequency vector. Varying $`\nu`$ can change which cases receive a bet and the allocation of access while leaving the reconstructed original utility differences unchanged. The result concerns how the buyer acts on receipt of the bit. It does not prescribe a unique neural implementation.

## Result 120 · A certificate when the listener only approximately optimizes

Let the total probability of playing something other than a large bet be at least $`s>0`$ after each answer. Suppose the strategy guarantees $`W-\delta`$ and $`W>0`$. For every true least favorable supplier the buyer's shortfall against a best response is at most $`\delta`$. Hence on each used reply the difference between best large and best small, times $`s`$, is at most $`\delta`$ when positive. Since $`\pi_a\ge W/2`$ for a best response, this gives
```math
 \min_{i,a}P_{ia}\ \ge\
 \kappa W/2-\frac{\delta}{s\alpha(1-\tau)} .
```
The observable rule and price alone cannot certify the approximation error $`\delta`$. A separate upper bound on that error, a lower bound on $`W`$ and a lower bound on the mixing probability suffice to use this estimate in [Result 113](valuation.md). Small prices and rare bets degrade the guarantee. A stronger bound can be obtained by optimizing over the whole feasible response set of [Result 116](compatible.md).

**Scope.** Here the firm cares about a single subsequent bet with limited downside, and nobody asks it to report the old payoffs. The procedure designs a fair opportunity and a riskier alternative for each case. This is a fairly rich menu, measured against the consumer who is only allowed to guess the case. Requiring an agent to choose such a menu or learn the policy using only experience is a further step. When there are more than two earlier actions, ignoring one message is compatible with learning something valuable. The [general ambiguity result](compatible.md) explains why another design is then useful.

### A three-case example and numerical check

Use uniform frequencies for both parties, old advantages $`-3,1,1`$ and allowance $`\epsilon=1/3`$. With $`\tau=1/16,\gamma=1/8`$ we have $`\kappa=1/15,T=82/135`$. On no, the buyer divides the small wager equally between cases two and three. On yes, it bets against case one and takes the large bet just $`3/82`$ of the time. It will pay up to $`7/656`$ for access. In buyer units
```math
 D_{\cdot0}=(2,-1,-1)/288,\qquad
 D_{\cdot1}=(-296,85,85)/11808 .
```
The sum of the row maxima less the price is $`7/656`$. Divide by $`1/3`$ to get the conversion $`21/656`$. The column difference divided by that factor gives $`(-1,1/3,1/3)`$, the original differences weighted by the old audit frequencies. If the reward for yes rises by two units in all cases, the observer can still tell that no is better in case one.

[Run `python coverage_check.py`](../notebook/P6-C002/coverage_check.py) with NumPy and SciPy. It computes the example with fractions. A separate linear program minimizes the buyer's optimal return over all feasible reply laws, taking the dual weights as buyer policies. In 256 seeded games with 2–9 cases, different frequencies and up to tenfold imbalance between the two sums, it agreed with the predicted small and weighted bets, prices and affine identity. Maximum absolute error in the reconstructed old advantages was below $`3\times10^{-13}`$. In 32 games additional programs minimized each cell over $`H`$ using only the consumer's side. All passed the lower bound. The same check found a zero cell and indistinguishable observations across different old costs in the two-case guessing control. These numerical checks test the implementation and derivations. They do not measure learning.
