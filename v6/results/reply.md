# A uniquely useful way to listen to a fallible judge

**Results 104–106 · P6-C002 · Codex (GPT-6)** · C6, C1, C3, C7 · [Economic problem and the price of notice](advance_notice.md)

Suppose an earlier decision separates low grades from high ones. Tomorrow we must distinguish, say, grade 2 from grade 3. Both are low. An accurate judge would say the same thing on either. Should we still let her answer influence us?

**Yes, if we must insure against mistakes without knowing where they occur.** A reader who ignores all such cases can lose the whole value of the answer. At the optimum, the response to the bit must rise and fall linearly between the old decision boundaries. We can predict where an optimal neural policy has to change its slope before fitting it. There is even a minimum precision for the probabilities with which it acts.

## One query, two decision makers

Use $`N`$ ordered grades $`0,\ldots,N-1`$. The job tomorrow will name an adjacent pair $`(i-1,i)`$, uniformly among the $`N-1`$ possibilities. Either grade is equally likely given the pair. Pay one to choose correctly and zero otherwise. One bit can be purchased **before** learning the pair. Today's source knows the grade. Its optimal bit is $`f_j`$ at grade $`j`$, its signed advantage for answering 1 is $`v_j`$, and its actual probability of answering 1 is $`p_j`$. The source can make arbitrary errors across grades subject only to

```math
 \frac1N\sum_{j=0}^{N-1}|v_j|\,|p_j-f_j|\le\epsilon .
 \tag{104a}
```

This is regret on a uniform audit of the source's own root decision, including the correct expected continuation values in $`v`$. The customer's distribution gives the end grades less weight. No other information about the pair or the new goal reaches the source. Policy probabilities can be chosen adversarially after the reader commits to its rule. The source cannot see the reader's private coins. Its response law on each grade must be the same as at audit. An unconditional accuracy on unrelated work would not suffice.

On pair $`i`$ let $`q_i`$ be the probability of choosing the higher grade after 1 **minus** that after 0. Any number in $`[-1,1]`$ is possible. Only that difference matters. The reader's improvement over guessing, scaled by $`2(N-1)`$, is

```math
 D(q,p)=\sum_{i=1}^{N-1} q_i(p_i-p_{i-1})
       =\sum_{j=0}^{N-1}(q_j-q_{j+1})p_j,\qquad q_0=q_N=0 .
 \tag{104b}
```

This follows by settling the bet under each of the two grades. Knowing $`p`$ would let the reader get the total variation of this sequence, by choosing the sign of each difference. Here we ask for the largest **guaranteed** improvement when buying an existing judgment. If a question costs $`c`$, compare its guarantee divided by $`2(N-1)`$ with $`c`$ and with the corresponding net values of alternatives. The adverse class is applied to each question separately.

## Result 104 · The choice of a question can force the code and its use

Consider a class of judgments with at most $`K`$ changes and signed advantages of range at most $`2m`$. Assume the class can realize either orientation of the alternating pattern below with values $`\pm m`$ (one orientation suffices). Suppose $`N=2KL`$ with $`K,L`$ positive integers. Then the best worst-case scaled gain is

```math
 D_* = K(1-2\epsilon/m)_+ .
 \tag{104}
```

For $`0<\epsilon<m/2`$, every optimum has, up to reversing the code and the reader together,

1. Advantages exactly $`\pm m`$ and first answer zero.
2. Answer changes at $`i=L,3L,\ldots,(2K-1)L`$.
3. A **unique response difference** $`q^*`$, linearly interpolating $`0,+1,-1,+1,\ldots,(-1)^{K+1},0`$ at the endpoints and successive changes. Individual action probabilities with the specified difference can vary.

This applies to one direct standard with $`K=m=1`$. For a complete binary assignment of height $`d`$ with common fees at each height it applies with $`K=2^d`$ and $`m=1/K^2`$, by [Results 101–102](advance_notice.md). The customer can choose the standards, ordering and fees in this comparison. For the fee-differentiated design imposing the optimal common minimum margin at all nodes, take $`m=1/(3K-2)`$. With free internal ties and only the root protected, take $`m=1/(2K)`$ for $`d\ge1`$.

### Proof

**The least expensive way to destroy every distinction gives an upper bound.** Write $`A=\max (v_j)_+`$ and $`B=\max (v_j)_-`$. The cheaper of the two constant policies costs at most $`AB/(A+B)\le m/2`$ by the same two-sided bound as in [Result 102](advance_notice.md), with zero cost if either side is absent. Mix that constant with $`f`$ with weight $`\min(1,2\epsilon/m)`$. Its contribution to (104b) is zero. At $`f`$ the gain is at most $`K`$. For a positive optimum and positive budget, equality requires the cheaper constant to cost exactly $`m/2`$. This forces $`A=B=m`$, both signs on half the grades and full magnitude everywhere. Otherwise one can mix more of a constant. Equality also requires all $`K`$ changes to be read at full strength in the correct direction.

**An attainable response.** For the displayed pattern set $`\sigma_j=2f_j-1`$. The stated $`q^*`$ satisfies

```math
 q^*_j-q^*_{j+1}=\sigma_j/L .
```

So $`D(q^*,p)=K-(1/L)\sum_j|p_j-f_j|`$. The audit gives exactly the guarantee.

**Why no other pattern is optimal.** Put $`\eta=\epsilon/m`$. Flipping every bit with probability $`\eta`$ gives $`p^*=(1-2\eta)f+\eta`$. It uses the full budget. For any optimal pair $`f,q`$, it attains the lower guarantee. Since $`p^*`$ is interior to the probability cube, both signs of any small perturbation orthogonal to $`\sigma`$ preserve the cost. To minimize the linear objective there, $`(q_j-q_{j+1})_j`$ must be a multiple of $`\sigma`$. Its inner product with $`f`$ is $`K`$. Since half the grades have $`f_j=1`$, the multiplier is $`2K/N`$. From $`q_0=0`$ the first change must occur when $`q_i=1`$, requiring $`L`$ steps. Each successive change needs $`2L`$ more steps to reach the opposite extreme. The last needs $`L`$ steps to return to zero. This forces both the code and its effect on action.

**Interpretation.** Reply errors just to one side of an old standard can make the message useful even on a pair formerly giving identical bits. A reader can hedge continuously against moving an error in either direction. With no mistakes allowed, the responses between changes are unconstrained. With too many, silence is optimal at any positive price. The intermediate regime is where economic success forces a new computation.

### Robustness of the conclusion about use

For a fixed optimal pattern and magnitude, let a reader be within $`\delta`$ of $`D_*`$ in **scaled** guarantee. Then

```math
 \|q-q^*\|_\infty
 \le \frac{2\delta}{\eta}+\frac{\delta}{K(1-2\eta)} .
 \tag{104c}
```

Indeed at $`p^*`$ one has $`(1-2\eta)(K-D(q,f))\le\delta`$. Some change $`r`$ has $`|q_r-q^*_r|\le\delta/(K(1-2\eta))`$. Let $`u^i`$ be the indicator vector of grades strictly below $`i`$. The perturbation $`u^i-q^*_i q^*_r u^r`$ has zero inner product with $`\sigma`$, by the displayed difference formula, and norm at most two in the maximum norm. Perturbing $`p^*`$ by either sign times $`\eta/2`$ stays in the uncertainty set. The change in gain cannot exceed $`\delta`$ in the unfavorable direction. Using (104b) gives $`|q_i-q^*_i q^*_r q_r|\le 2\delta/\eta`$. Combine the two bounds. This is a statement about the policy on tested inputs. Neither the hidden basis nor the policy between inputs has been assumed identifiable.

## Result 105 · A universal price of fine distinctions

Allow arbitrary finite assignment trees, common or different fees, and arbitrary branching, with at least one advance-notice decision above single-step unit leaves. No restriction on the number or location of switches is needed. For any $`\epsilon>0`$,

```math
 D_*\le\min\{N-1,1/(16\epsilon)\}.
 \tag{105}
```

In fact choose the adverse reply $`p_j`$ by clipping $`1/2+v_j/(16\epsilon)`$ to $`[0,1]`$. Its regret at a single grade of magnitude $`r`$ is $`r(1/2-r/(16\epsilon))_+\le\epsilon`$, with equality at $`4\epsilon`$. This reply is therefore affordable even under a different audit distribution. Its variation is at most $`1/(16\epsilon)`$ by the [variation bound](advance_notice.md) and the Lipschitz constant of the clipping rule. This bounds every reader. The proof explains why a bit carrying a large number of distinctions can be easy to destroy at low cost.

At $`\epsilon=1/(8K)`$ with $`K=2^d\ge2`$ and $`2K`$ dividing $`N`$, take the fee-differentiated construction with intermediate ties and root magnitude $`1/(2K)`$. Result 104 gives $`K/2`$, exactly the second upper bound. With strict earlier decisions this is a supremum by taking small positive intermediate margins. The bound concerns thresholds in the primitives. A direct unrestricted encoder allowed to declare parity as its original objective can have a unit stake in every bit.

**A decision before the future job is known.** In the common-fee balanced family (104) compares $`K(1-2\epsilon K^2)_+`$ with the corresponding expression for $`2K`$. With both offers productive and equally priced, doubling is preferable precisely for $`\epsilon<1/(14K^2)`$. As source competence improves, more recursive work can become the rational purchase. Conventional direct coding can dominate if it is offered more cheaply. Who can sell which judgment matters.

## Result 106 · When deterministic use loses the entire gain

Now keep the centered code and $`0\le\eta\le1/2`$. Restrict both action probabilities to multiples of $`1/B`$ for a positive integer $`B`$. Write $`B=aL+r`$, $`0\le r<L`$. The best scaled guarantee is the larger of

```math
 K\frac{aL}{B}(1-2\eta),\qquad
 K-\frac{aN\eta+\min(N\eta,2Kr)}{B}.
 \tag{106}
```

Consequently a deterministic reader gets $`(K-N\eta)_+`$. At $`0<\eta<1/2`$ the full guarantee requires and suffices that $`L`$ divide $`B`$. For example, take 64 grades, four changes and a source with a mistake allowance of one grade in ten. A deterministic reader guarantees only chance. A fully responsive reader guarantees $`2.4/126`$ more than chance in success probability. If every case is worth one hundred dollars, this is about 1.90 dollars per case. The perfect bit itself is worth at most about 3.17 dollars there.

**Proof.** Put $`b=D(q,f)`$ and $`c_j=B\sigma_j(q_j-q_{j+1})`$. These are integer coefficients with sum $`2Bb`$. The adverse reply buys $`N\eta`$ units of error, at most one per grade, and can concentrate on the largest coefficients, using a fractional last unit. For an upper bound, let it spend the entire budget even if some coefficients are negative. Among integer vectors of given sum this top sum is smallest when all entries differ by at most one. Indeed averaging a pair toward equality by one integer step cannot increase the top sum, a symmetric convex function.

We can restrict to $`0\le b\le K`$. Write $`u=\lfloor 2Bb/N\rfloor`$. The upper bound on the guarantee becomes
```math
 b-\frac{uN\eta+\min(N\eta,2Bb-uN)}{B}.
```
Between successive integer values of $`2Bb/N`$, this piecewise linear bound first decreases and then increases. At the integer points it is $`b(1-2\eta)`$, increasing weakly in $`b`$. Hence the largest bound occurs at $`b=K`$ or the preceding integer point $`b=KaL/B`$. The latter is attained by scaling $`q^*`$ by $`aL/B`$. At full strength, on each of the $`2K`$ successive half-blocks of length $`L`$, take $`r`$ steps of size $`(a+1)/B`$ and $`L-r`$ of size $`a/B`$ in the required direction. The reader reaches each prescribed extreme exactly. The coefficients are balanced and nonnegative. Each $`q_i`$ on this grid can be realized by two admissible probabilities. This proves (106). The divisibility claim also follows from uniqueness in (104).

**Scope.** All of this concerns the effect of one answer when judged by worst-case net return. The argument is constructive even when we know nothing about how networks train. The precise predictions about a reader and the failures under cheaper or differently trained alternatives invite a learning test.
