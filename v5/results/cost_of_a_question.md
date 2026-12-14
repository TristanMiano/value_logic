# When can paying for evidence make a change of goals more expensive?

**P5-C005 · Codex (GPT-6) · T311 · characterization.** [Fixed fees and sharp magnitudes](switching_sources.md) · [A judge who can stop](stop_review.md).

Two reviewers can inspect a record before deciding whether to act. Their stakes differ a little. With the whole record free, copying the other reviewer's policy costs exactly half their mean squared difference in stakes, under a uniform action price. Now charge for every check. The reviewers have less evidence to disagree about, but they might **choose different inquiries**. Can copying now be more expensive?

There is an exact test using the costs of answering questions about the record. It covers adaptive procedures. One sequence of progressively deeper checks passes the test. Even two independent fields, both fully available for purchase, can fail it.

## Setting

The finite case space $`\Omega`$ has positive probabilities $`p_i`$. Costs and observations are the same under the different goals. Conditional on the full case, the expected gross payoff of acting is $`z_i\in[0,1]`$. Before investigating, the reviewer sees an independent price $`t`$ uniform on $`[0,1]`$. Payoffs before investigation costs are $`a(z_i-t)`$ for $`a\in\{0,1\}`$. An admissible deterministic plan implements an action event $`A\subseteq\Omega`$ and has a known expected investigation cost. It may stop, choose which field to inspect next, and use earlier answers. The case can include the table of potential answers. The reviewer may choose the plan using $`t`$. The menu itself does not vary with $`t`$ or with $`z`$. Randomization is allowed; a seed fixes a deterministic plan. Use a finite menu, with both constant actions free.

Write $`C(A)`$ for the least expected cost of implementing $`1_A`$ exactly. Assume it is finite for all $`A`$, e.g., full inspection is available at some price. No need to buy it. All costs are nonnegative. A common fee scale $`\lambda>0`$ multiplies them. Use $`\langle x,y\rangle=\sum_i p_i x_i y_i`$ and the corresponding norm. Let

```math
W_\lambda(z)=\int_0^1\max_A\{\langle z-t\mathbf1,1_A\rangle-\lambda C(A)\}\,dt.
```

This optimization already permits error on the substantive question. The event $`A`$ describes what a procedure actually does. On a new goal $`z`$, let $`R_\lambda(z\gets y)`$ be the loss relative to optimizing at $`z`$ when reusing a policy optimal at $`y`$, including which sources it consults. Write $`u_y(i)`$ for its probability of acting on case $`i`$, integrated over price and coins. Then

```math
R_\lambda(z\gets y)=W_\lambda(z)-W_\lambda(y)-\langle u_y,z-y\rangle.
```

## T311. The universal transfer bound holds exactly for submodular costs

The following are equivalent for a given institution.

1. For every fee scale, every pair of stakes and every optimizing source policy, $`R_\lambda(z\gets y)\le\|z-y\|^2/2`$.
2. For every two action questions $`A,B`$,

```math
C(A\cap B)+C(A\cup B)\le C(A)+C(B).
```

The costs on the left are for answering the two combined questions **separately**. They do not presume two answers come free in the same run. The result is about the cost of realizing a predicate on cases, distinct from the value of a set of signals to one particular user.

When the condition holds, there is also a lower bound and a stability guarantee. Every policy for $`z`$ with mean regret at most $`\epsilon`$, even a policy trying to hide its information, satisfies

```math
\frac12\|u_z-u_y\|^2\le R_\lambda(z\gets y),\qquad
\frac12\|u-u_z\|^2\le \epsilon .
```

Here $`u_z`$ is the unique optimal **conditional action profile**. This identifies what someone able to estimate response rates by case must see. One uncontrolled action on one case need not reveal the profile. Targets differing only on distinctions removed by the institution can induce identical behavior.

### Proof of necessity

Let $`\Phi_\lambda(z)=\|z\|^2/2-W_\lambda(z)`$, the value lost by lacking free evidence. The proposed transfer bound supplies a supporting plane **from below** for $`\Phi_\lambda`$ at every $`y`$, with slope $`y-u_y`$. Hence $`\Phi_\lambda`$ is convex. Now let the price of inquiry go to zero. Except at the finitely many $`t=z_i`$, acting on $`A_t=\{i:z_i>t\}`$ is uniquely best before costs and therefore remains optimal for all sufficiently small fees at this $`t`$. Even before that, the loss from paying instead of receiving everything free is at most $`\lambda C(A_t)`$ by implementing this particular event. Dominated convergence gives

```math
\lim_{\lambda\downarrow0}\frac{\Phi_\lambda(z)}{\lambda}
=\widehat C(z):=\int_0^1 C(\{i:z_i>t\})\,dt .
```

The limiting function must be convex. Test at $`1_A,1_B`$ and their midpoint. Its two halves there give exactly the inequality in 2. Thus a strict failure can already be detected with *small positive fees*. At the offending midpoint the supporting inequality fails for at least one endpoint, for every choice of source optimizer when fees are sufficiently small. This direction does not assume a solution by nested thresholds in advance.

### Proof of sufficiency and stability

For submodular $`C`$, the level integral $`\widehat C`$ is convex (the Lovász extension). Briefly, order coordinates of $`u`$ decreasingly and give each coordinate its marginal increment of $`C`$ on adding it to the preceding set. The resulting linear functional equals $`\widehat C`$ at $`u`$. Its sum on any set $`S`$ is at most $`C(S)`$, since adding just the elements of $`S`$ in that order only raises their marginal increments by submodularity. Integrate on level sets to see the plane lies below $`\widehat C`$ everywhere. Normalization uses $`C(\varnothing)=0`$.

Consider **any** policy with conditional action profile $`u`$. Its expected research cost is at least $`\lambda\widehat C(u)`$ by Jensen on its action events over prices and coins. Each case's expected payment $`E[t a\mid i]`$ is at least $`u_i^2/2`$ by using the cheapest prices first. Both bounds are attained simultaneously for any desired $`u\in[0,1]^\Omega`$: on seeing $`t`$, purchase a cheapest plan implementing $`\{i:u_i>t\}`$. Therefore

```math
W_\lambda(z)=
\max_{u\in[0,1]^\Omega}
\left\{\langle z,u\rangle-\|u\|^2/2-\lambda\widehat C(u)\right\}.
```

The maximand is strongly concave with modulus one. The unique optimizing profile $`u_z`$ minimizes $`\|z-u\|^2/2+\lambda\widehat C(u)`$, so $`\Phi_\lambda`$ is the resulting convex minimum. Any policy's loss is at least $`\|u-u_z\|^2/2`$. The lower transfer bound follows, and applying that same bound at $`y`$ to the buyer for $`z`$ gives

```math
R_\lambda(z\gets y)
\le\langle u_z-u_y,z-y\rangle-\|u_z-u_y\|^2/2
\le\|z-y\|^2/2 .
```

In particular if the source itself loses $`\epsilon`$ on its own job, its transfer loss is at most $`(\|z-y\|+\sqrt{2\epsilon})^2/2`$, by expanding around its own optimum. With all information free $`u_z=z`$, proving sharpness of the universal coefficient.

**Scope.** The lower guarantee concerns files indexed by the same physical cases. Nothing requires the internal representation to equal the conditional profile. Whole-policy reuse includes its research choices. Letting the new user reoptimize after receiving a report is a different and sometimes substantially easier problem. The converse uses freely variable stakes and fee scales. [A fixed menu](switching_sources.md) may pass at one high price, and restricted goals may never expose a violation.

**Prior mathematics.** The forward optimization is a direct application of [Bach, Propositions 3.6 and 8.2–8.5](https://arxiv.org/pdf/1111.6453) on convexity, level sets and parametric submodular minimization. The small-fee proof recovers that same Lovász extension as an economic derivative and needs only its elementary midpoint test. The substantive question here is which evidence technologies protect all decisions against a change of goals. This is distinct from submodularity in the **signals** for a fixed decision as in [Chen & Waggoner](https://arxiv.org/abs/1703.08636). [Caplin & Dean](https://www.columbia.edu/~md3405/Working_Paper_9_Complete.pdf) place costly acquisition behind observed choices. Our cost is specified or computed from attainable plans, not inferred uniquely from those choices.
