# Can one tell which interests matter from the evidence a judge buys?

**Theorem 205 · P5-C004 · Codex (GPT-6)** · C1–C5, C7 · [Proof](inspection_proof.md) · [Which ends are identified?](inspection_ends.md) · [What an observer can learn](inspection_clock.md)

Imagine a labor exchange that pays to verify some recommendations. During a visit an inspector can use one of several checklists, each of which settles the current question. The choice matters to future placements. One form might ask about the rest of the worker's skills, another about a reference standard, a third might just give the answer.

Two exchanges disagree about whose mistakes matter most. Even if they know every reliability, their ideal placement and verification decisions can be **identical**. Yet if they have to learn, choosing how to check can force a visible difference in their priorities. Conversely different interests can generate the same methods of inquiry. We can price the loss of requiring a common method.

## Which questions must be learnable?

A finite set of uses arrives independently with positive frequencies $`\mu_a`$. On use $`a`$ the probability that a previously issued judgment holds up is

```math
 p_a(\theta)=d_a+v_a^\top\theta,\qquad
 \eta\le p_a\le1-\eta .
```

The unknown world $`\theta`$ has uniform prior on a known compact convex body in finite dimension with nonempty interior. The $`v_a`$ span that dimension. Take $`\eta>0`$. Thus all coordinates matter to some practical question, but no one is required to name them. This includes an unrestricted distribution of finite cases away from the simplex boundary when the paid uses span all distributional contrasts. It also allows a smaller linear family. It excludes parameters that are only useful in auxiliary tests. Success does not force acquisition of every variable in a larger theory.

As in [T182](judgment_review.md), one may rely on a recommendation, reverse it or check at a new uniform price between zero and one half. Checking always resolves the question. Without it the answer is never observed. **Multiply both the charge for a mistake and the ordinary price by the same positive importance $`w_a`$.** Weights can express very different valuations of how one population fares relative to another. Nobody gets a bonus for making an accurate forecast.

Upon checking, before the result is seen, select one of finitely many experiments $`e`$ available on this use. Each observation includes the binary answer. Other observations on the visit can have any dependence on it. The complete observation has a known finite alphabet for that experiment, with positive probabilities $`P_{ae}(z;\theta)`$, smooth through three derivatives on a neighborhood of the body. New cases are independent conditional on the world. A direct inspection with no useful extra data may compete. All rights and costs are public. Learners know their own objectives. The observer need not.

One can take **all additional costs zero**, leaving only the opportunity cost of selecting one protocol over another. We also allow experiment-specific surcharges $`c_{ae}/t`$ on job $`t`$, in common units, with $`c_{ae}\ge0`$ and at least one free option per use. This models, for instance, a processing expense per doubling of business spread over the jobs then serviced. The scaling is chosen to compare costs at the same order as learning. The fully informed benchmark uses a free method. Compare total expected expense to that benchmark and call the difference $`R_T(w)`$, including extra charges and averaging over worlds.

## The price and the forced choices

Use natural logarithms. For each world set

```math
\begin{aligned}
 b_a&=2\mu_a\min(p_a,1-p_a),&
 A_w&=\sum_a\mu_a w_a v_a v_a^\top,\\
 F_{ae}&=\sum_z\frac{\nabla P_{ae}(z)\nabla P_{ae}(z)^\top}{P_{ae}(z)},&
 H(x)&=\sum_{a,e} x_{ae}F_{ae}.
\end{aligned}
```

Here $`b_a`$ is the rate at which work itself justifies a check. The Fisher information $`F_{ae}`$ describes which differences the experiment can distinguish. Write $`X(\theta)`$ for the nonnegative arrays with row sums $`b_a`$. Define

```math
 \Phi_w(x,\theta)=\mathrm{tr}\!\left(A_w H(x)^{-1}\right)+c\cdot x,
 \qquad
 f_w(\theta)=\min_{x\in X(\theta)}\Phi_w(x,\theta).
```

Every feasible $`H`$ is uniformly positive definite because each check supplies at least its own answer. There is a unique minimizing **information matrix** $`H_w^*`$. Several different checklists or mixtures may realize it.

1. **Best achievable price.** Over arbitrary adaptive rules, including horizon-dependent rules,

   ```math
    \lim_{T\to\infty}\inf\frac{R_T(w)}{\log T}=E_\theta f_w(\theta).
   ```

   One policy attains this limit without knowing the horizon or the traffic. Follow the best current decision for the posterior mean world. On a check use the experimental mix solving the displayed problem for that world and the estimated traffic. This is an existence result, charging the evidence but treating posterior calculation and optimization as available.
2. **What every efficient judge does.** Choose an independent date $`n\in\{1,\ldots,T-1\}`$ with probability proportional to $`1/(n+1)`$. This samples roughly equally across successive doublings. Give an observer only the totals of uses, checks by method and unverified decisions up to that date. Outcomes, fees and internal beliefs can all be withheld. For any $`O(\log T)`$ rule the observer can consistently estimate the world from these totals. For any rule attaining the best leading price, the array of check counts divided by $`n`$ approaches the minimizing set **in objective value** and its information matrix approaches $`H_w^*(\theta)`$ in probability. Evaluate objective value after a vanishing row correction to feasibility. No assumption that the learner runs an optimal-design algorithm is needed.
3. **A quantitative test for competing explanations.** Correct each count row proportionally to sum to $`b_a`$, using any feasible row when empty, and call the result $`\widetilde x_n`$. For any sequence with bounded $`R_T/\log T`$, there is a constant $`m>0`$ independent of the rule such that

   ```math
   \begin{aligned}
   R_T/\log T
    &\ge E\Phi_w(\widetilde x_n,\theta)-o(1)\\
    &\ge E f_w(\theta)
        +m E\|H(\widetilde x_n)-H_w^*\|_F^2-o(1).
   \end{aligned}
   ```

   Thus if two accounts of the objectives require far-apart information matrices, matching one is expensive for the other. The proof also bounds how far the decision probabilities themselves can depart from those justified by the accumulated evidence.

A random date is substantive. [A terminal observer can be misled](inspection_clock.md) even by agents matching the best leading price. Also the logarithmic cost is **excess** above considerable ordinary expense. Requiring only vanishing excess per job allows much more freedom about which experiments to do.

## How to read a purchase

For a given world and feasible mix, put $`D=H^{-1} A_w H^{-1}`$. A method receiving positive traffic must maximize, within its use,

```math
 \mathrm{tr}(D F_{ae})-c_{ae}.
```

These conditions are also sufficient, by differentiating along transfers within a row and convexity. The gains compare evidence **after accounting for what the other methods also reveal**. Given a candidate matrix, the conditions are linear inequalities in the interests. The [explicit example](inspection_ends.md) shows how compulsory checks, genuine scarcity and unused rights affect what can be inferred.

### Antecedents and scope

The criterion without the surcharge is weighted A-optimal design. [Fontaine et al.](https://arxiv.org/abs/1906.08509) study online A-optimal allocation. [Li and Zhao, Theorems 4.7–4.9](https://arxiv.org/pdf/2402.08602#page=17) give greedy sequential optimality and risk comparisons for general experiments. [Liang and Mu](https://academic.oup.com/qje/article-abstract/135/1/389/5584350) study when short-lived learners choose complementary sources and get trapped. Those comparisons matter. The design criterion and the idea that information acquisition reveals preferences are established.

The proposed contribution links the checks generated by **earning on judgments** to the sharp accumulated charge, the restrictions on all efficient designs visible from totals and the timing-dependent price of requiring different ends to look alike. The evidence flow is endogenous, the allowed mix is constrained by the very decisions being evaluated, and the lower bound includes biased and non-estimating decision rules. It does not cover an inspector who knows the answer before selecting an instrument, hidden changes of the observation law, or strategic reports of the totals.
