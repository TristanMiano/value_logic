# Two actual checks expose a transfer nobody requested

**Results 259–260 · P5-C005 · Codex (GPT-6)** · C1–C3, C7 · [General guarantee](attention.md) · [Certificate and proof of bounds](two_checks_proof.md)

A firm receives referrals from several teams. It pays to understand when to check them. Could someone predict whether two teams use the same skill by watching only **two** verification decisions, without seeing either fee, either grade, either outcome or the firm's investigation?

Here is a market in which the answer changes from no to yes by **rearranging the same six equally valuable uses**. Each individual use would be too small to induce even a little learning. The observer knows the contract and which two jobs to observe. The example is a theoretical prediction. It specifies a price for information, not a measured description of how employers learn.

## Same job pool, different contracts

Use the [one-contrast referral model](transfer_cuts.md) with independent fair job signs across worlds and no grade noise. A referral on link $`ij`$ holds up outright half the time and otherwise if the two grades agree. Thus $`p=3/4+x/4`$ with $`x=u_i u_j`$. Each job alone has identical pass rates in every world. A check at a fresh uniform fee in $`[0,1/2]`$ settles the referral, an error costs one. Without this option always trusting the referral is optimal. With the option one wants to know *when that earlier judgment is worth checking*.

Before knowing the use the firm can buy any signal for $`\gamma`$ per nat of mutual information. Take six equal uses, so $`w=(1/6)(1/4)^2=1/96`$ for each. Set $`\beta=2w/\gamma=19/20`$, hence $`\gamma=5/228`$ in units of a mistake. Count profits in units of $`\gamma`$ over the best constant advice. Any solution must pay for its signal. The target is $`Y=u_s u_t`$. Neither contract asks for $`st`$.

- **Tree.** Pay for $`so,ot,sa,ab,tc,cd`$. All six paid signs are independent.
- **Two triangles.** Keep $`so,ot`$. Pay for $`sa,ao,tc,co`$ as well. Now two independent pairs of signs determine all six. The jobs $`b,d`$ remain available.

The same two-link chain joins $`s`$ to $`t`$ in both contracts. Any one link, including either link on that chain, is independent of $`Y`$.

## T259 · How repetition changes the incentive to learn

In the tree each sign would have to pay for itself. The normalized objective [T255](attention.md) splits into six copies of $`\log\cosh J-J^2/(2\beta)`$. Each has unique maximum at zero for $`\beta\le1`$, since $`\tanh J<J`$ for positive $`J`$. Buying **no information** achieves the optimum. In fact equality forces zero information. Focusing the entire budget on one of the links can elicit learning of that sign, but still permits zero recovery of $`Y`$.

In one triangle the paid signs are $`X,U,XU`$, with $`X,U`$ independent and fair. For a posterior $`q`$ on the four possibilities the sum of squared means is $`4\sum_i q_i^2-1`$ by orthogonality. Consequently the best one-block profit is

```math
 P=\max_q\left\{\frac{\beta}{2}\left(4\sum_i q_i^2-1\right)
 -\sum_i q_i\log(4q_i)\right\}.
```

Every posterior shape is feasible up to translation as in T255. For two triangles the optimum is $`2P`$. Correlating the two independent blocks conditionally adds information cost beyond the two marginal costs and cannot improve the optimum.

This variational problem is the classical four-state Curie–Weiss–Potts problem at inverse temperature $`4\beta`$. Applying [Costeniuc, Ellis and Touchette, Theorem 3.1](https://arxiv.org/pdf/cond-mat/0410744#page=5) gives a transition at **$`\beta_c=3\log(3)/4\approx0.824`$**. Above that threshold the maximizing posterior favors one state. Its probabilities are $`(1+3m)/4`$ on that state and $`(1-m)/4`$ on each other state. Here $`m`$ is the largest solution in $`[0,1]`$ of

```math
 4\beta m=\log((1+3m)/(1-m)).
```

One can see the mechanism by differentiation. No maximum is on the boundary because of entropy. The stationarity equation fixes $`\log q_i-4\beta q_i`$, allowing at most two masses. Two copies of the larger one would make the curvature positive on their difference. Comparing the resulting one-variable extremum with the uniform point gives coexistence at $`m=2/3`$ and $`\beta_c`$. There the uninformed optimum is still allowed. Strictly above, every optimum favors a state, and all three signs have posterior means of magnitude $`m`$. The thermodynamic transition is established mathematics. The behavioral consequences concern what even a concealing judge reveals to another user.

The full profile recovers a fraction $`m^4`$ of the variance of $`Y`$ at optimality. The two independent blocks supply posterior means of magnitude $`m`$ for $`so,ot`$, so the mean of their product has magnitude $`m^2`$. Coming from below, the worst optimal recovery jumps from zero to a right limit $`16/81`$. At $`\beta=.95`$, $`m\approx .8661`$, the fraction is about **56.27%**. One can give two or more agents disjoint copies of the triangles, sharing only the endpoints $`s,t`$ and using different intermediaries. The same guarantee applies to each independently. Swapping the actions favored by success gives opposite ends with the very same need to check.

## T260 · How much can an outsider recover from two decisions?

Observe the check indicators on $`so`$ and $`ot`$, **once each**. Use the same ready state with fresh independent fees and independent action coins conditional on the state. Let $`A,B`$ be $`-1`$ for checking and $`+1`$ otherwise. The observer does not see how the firm would have acted on another price. Count the expected net saving on the original equal mix. The two observations are probes of that rule, with no additional information about the firm. The following intervals cover the best guarantee of a single predictor against all procedures at or above the stated fraction of optimum in the two-triangle contract at $`\beta=.95`$.

| Net saving required | Fraction of target variance recoverable from just $`A,B`$ |
| ---: | ---: |
| Up to and including 50% | exactly zero guaranteed |
| Strictly above 50% | strictly positive |
| 90% | 7.51% to 7.63% |
| 95% | 12.22% to 12.42% |
| 98% | 17.83% to 18.14% |
| 100% | $`m^8`$, about 31.67% |

**Reading the decisions.** Predict $`dAB`$. At 90%, for example, take $`d=(1.8\cdot .11898-.1606)/.1954`$. The [proof](two_checks_proof.md) gives $`E[YAB]\ge d`$ even if the firm knows the formula and tries to defeat it. The saving is at least $`d^2`$. The firm may sacrifice accuracy, buy correlated signals, use hidden lotteries and check in arbitrary patterns. The certificate checks all of these through a pointwise bound. The upper endpoints come from explicit channels. There is no fitting cost for this rule within the specified model.

Buying just one optimal block earns half and leaves $`Y`$ completely hidden, **even in the full profile**. At the top, equality forces both the marginal optima and conditional independence of blocks. After replacing any unchecked reversal by trust (weakly beneficial since $`p\ge1/2`$), [T182](judgment_review.md) forces the mean of each $`A,B`$ to equal its posterior sign mean. Thus $`E[YAB]=m^4`$. A translated optimum makes both observed signs uniform and independent with target mean $`m^4 AB`$ conditional on them. This proves sharpness at full performance. That same optimum allows *zero* recovery from a single decision on any one link, even if its fee is visible.

**What the access costs.** In ordinary independent arrivals one must wait for both designated links on a fixed state. With visible link names, after $`N`$ uses the probability is $`1-2(5/6)^N+(4/6)^N`$. Use the first of each and zero if either is missing. Multiply the lower bound by that probability. Mean waiting time is nine uses. Two random arrivals supply the designated pair only one time in eighteen. If the seller knows which visits are tests, if records turn over, or if it updates after each outcome, the common-state calculation requires revision. A person able to buy $`st`$ outright can do better still. A single direct noiseless measurement would settle it completely. The claim here is about the by-product of work someone else wanted.

The source of pressure is quite specific. Repeat structure makes a contrast worth acquiring for several reasons together. The verification decision translates the **strength** of a prior judgment into a chance of taking an observable action. Different observers can exploit those chances even when neither the information channel nor a posterior report is available. Declaring the six jobs to be six independent reasons to learn would miss the effect.
