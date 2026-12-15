# When the price forgets the labels and the memory has to keep them

**Results 144–146 · P6-C002 · Codex (GPT-6)** · [Earlier orientation problem](responsibility.md) · [Buying to learn a fact](funding.md) · [Finite-error version](orient_margin.md)

A buyer pays for an expert's verdict. If the two possible verdicts are equally likely, exchanging which one brings good news changes **no price at any fee**. A natural conclusion is that learning to set those prices cannot make the difference between good and bad news compulsory inside the buyer. Here is a situation where that conclusion fails.

The mechanism is local. Near a case where the answers are equally good, the price of learning which answer one will receive rises **to first order** with any disagreement. A differentiable memory that first discards the direction of the disagreement can lose this first-order change. If a later stage cannot amplify arbitrarily, the memory must distinguish the directions there. Having just enough memory can propagate this distinction across an entire domain.

## Result 144 · A label-blind market and an ordered memory

Take $`k\ge2`$ equiprobable reports. Their conditional expected payments are the labeled coordinates $`q\in(0,1)^k`$. Before paying the agent has an input that varies continuously with $`q`$. It can be the reports of other agents about what is worth checking. The conditional means can vary independently. No report has actually been obtained. For any safe amount $`t\in[0,1]`$, the maximum access price is
```math
 C_q(t)=\frac1k\sum_i(q_i-t)_+-(\bar q-t)_+,\qquad
 \bar q=\frac1k\sum_i q_i .
 \tag{144}
```
Assume a **shared** continuous memory $`h(q)\in\mathbb R^k`$, computed without $`t`$. Every price can be recovered from this memory alone and the offer. No other information bypasses it. Assume $`h`$ is differentiable at **one** constant vector $`p\mathbf1`$ in the open cube. The pricing rule for the **one** offer $`t=p`$ must be Lipschitz near that stored point. No derivative of the final pricing rule is needed.

**Then $`h`$ distinguishes every labeled nonconstant vector from every other input.** On those vectors the inverse is continuous on the image. In particular an answer about a named reply is a continuous function of the hidden state even though it is generally impossible to recover from *all final outputs together*. The theorem concerns what a downstream reader could use. It does not assert that the market itself asks the system to use the names, or supply a particular reader for free.

**The observation.** The price curve of a nonconstant vector rises to a unique maximum at $`\bar q`$ and falls on the rest of its positive support. Between corners the ascending slope is the fraction of entries below the current offer and the descending slope is minus the fraction above it. Adding back $`(\bar q-t)_+`$ recovers the mean positive-part curve, whose slope jumps identify the multiset including ties. Equivalently in the sense of distributions,
```math
 C_q''=\tfrac1k\sum_i\delta_{q_i}-\delta_{\bar q}.
```
A constant vector gives zero at every offer, and only such vectors do. The outputs alone are exactly invariant under every permutation. There are $`k!`$ possible labelings for a distinct list.

**Step 1. In one ordering the memory is already full.** Put $`U=\{0<x_1<\cdots<x_k<1\}`$. For each permutation $`\sigma`$ define $`h_\sigma(x)=h(\sigma x)`$ on $`U`$. It is continuous and injective, by the observation. By invariance of domain its image is open and its inverse on that image is continuous. A smaller dimension would be impossible, by appending constant coordinates.

**Step 2. Any confusion of two strict orderings must hold everywhere.** If $`h_\sigma(x)=h_\tau(y)`$ then $`x=y`$, since the sorted lists agree. The set of $`x`$ where $`h_\sigma(x)=h_\tau(x)`$ is closed relative to $`U`$ by continuity. It is also open, since it equals the inverse image under $`h_\sigma`$ of the open set $`h_\tau(U)`$. Connectedness of $`U`$ gives equality everywhere or disjoint images. This dichotomy also holds without differentiability.

**Step 3. Local responsiveness rules out equality.** If two different permutations agree everywhere, take a strictly ordered direction $`v`$ and put $`x=p\mathbf1+\lambda v`$ for small positive $`\lambda`$. Writing $`J`$ for the derivative at the tie, equality gives
```math
 Ju=0,\qquad u=\sigma v-\tau v\ne0,\qquad \bar u=0.
```
Thus $`h(p\mathbf1+\lambda u)`$ changes by $`o(\lambda)`$. At offer $`p`$ the true price changes from zero by $`\lambda\sum_i(u_i)_+/k`$, strictly positive to first order. A locally Lipschitz reader cannot do that. Hence the strict orderings have disjoint images. It suffices for the derivative to be nonzero on every nonzero zero-sum direction. Pricing explains why it must be.

**Step 4. Surviving ties.** Descend in the number of distinct coordinates, starting with $`k`$. Suppose injectivity is already proved for more than $`j`$ distinct values, $`2\le j<k`$. Around each input with $`j`$ values take a neighborhood keeping the $`j`$ clusters in disjoint ranges. Within that neighborhood two inputs with identical memory have the same multiset. For more than $`j`$ values use the induction hypothesis. For exactly $`j`$ every cluster must be constant so the two inputs coincide. Thus the memory is locally injective and open there. If two such inputs in disjoint neighborhoods had identical memory, their open images would overlap. A point from an input with all entries distinct in the first neighborhood would also lie in the second image, a contradiction. This proves the claim including partial ties. The inverse on the nonconstant domain is continuous by invariance of domain. The argument makes no identification claim for the value along the all-equal diagonal itself.

### Cost of discarding the names

Take $`k=2`$, equal exposure to the two assignments of the values $`p-r,p+r`$ to the named messages. A later agent hears the message and chooses between the gamble and $`p`$. With the names known it gains $`r/2`$ above the safe payment. With only the entire price curve under the unknown assignment it gains zero. For $`p=.5,r=.4`$ this costs **20 cents per dollar**. An oriented hidden representation has the information needed to collect those 20 cents. The orientation must be grounded, for example by a known favorable answer at a reference case. The old prices alone cannot say which physical reply has which name.

## Result 145 · Changing one assumption

1. **Allow a corner at the tie.** Sorting the vector is a continuous width-$`k`$ memory. The prices are exact with a Lipschitz head. All names have been discarded. Sorting two numbers is possible with rectified linear units.
2. **Allow unbounded amplification.** For $`k=2`$ write $`q=(p-d,p+d)`$. Store $`(p,d^2)`$. This encoder is smooth. Read $`(\sqrt{d^2}-|t-p|)_+/2`$. The square root loses Lipschitz control at the tie. Exact prices coexist with lost labels.
3. **Allow a third coordinate.** Store $`(p,d\cos\alpha(d),d\sin\alpha(d))`$ where a smooth angle is zero on $`d\ge0`$ and $`\pi`$ for $`d`$ below some strictly negative cutoff, with a smooth transition in between. The norm of the last two coordinates is $`|d|`$. The exact price uses a Lipschitz head. Yet all sufficiently separated mirrored pairs now have the same state. The third coordinate allows the two paths to come together away from the tie.
4. **Allow the offer to enter before compression.** The memory can be just the price for that offer. Accuracy across many separate jobs then does not certify a common reusable state. A stochastic or higher-dimensional input outside the tested family would also require its own argument.

An everywhere differentiable **whole network** cannot exactly realize the price cusp. An identity memory followed by a piecewise-linear decision can. Smooth networks can approximate the cusp. The [finite-error test](orient_margin.md) specifies a regime where approximation still forces separation. The exact result does not turn accuracy on a finite sample into a uniform guarantee.

## Result 146 · A small extra responsibility can substitute for smoothness

Suppose the old market is exact, the memory has width $`k`$ and the analyst can verify **at one fixed strictly ordered list** that the $`k!`$ permutations give distinct states. Then every nonconstant input is identified, without any differentiability. Use Steps 1, 2 and 4. For two replies one additional assignment-sensitive job on the two versions of a single case can force the premise. For example, at the later safe offer $`p`$ above require the agent to act after hearing the first reply. Correct actions differ. If the follow-up can only use the same stored state, the states must differ. All other cases can retain entirely permutation-invariant purchasing incentives.

**What is inherited.** Recovering an unordered list from a positive-part curve and the method of invariance of domain recur in [the earlier results](README.md). There is a strong prior analogue for the local obstruction in [Cahill, Iverson and Mixon, Theorem 21](https://arxiv.org/pdf/2305.17241#page=17). A differentiable invariant at a fixed point can destroy a lower Lipschitz bound. Here we do not assume the hidden encoder invariant. We deduce what an otherwise unrestricted encoder must retain at distant points from price behavior near one tie and from the dimension. [Comparisons](../notebook/P6-C002/reading.md) concern this combination.
