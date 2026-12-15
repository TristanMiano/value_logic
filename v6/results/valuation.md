# How a buyer's judgments can reveal another agent's values in money

**Results 112–114 · P6-C002 · Codex (GPT-6)** · C6, C1–C3, C7 · [An instance on a grade scale](reply.md) · [Evidence level and literature](../notebook/P6-C002/reading.md)

A laboratory used to recommend one of several treatments of a material. Production records have disappeared. A manufacturer still has its own decision procedure for using those recommendations and knows what access to them was worth. Can the manufacturer infer how expensive each possible error was **to the laboratory**, even though the two firms made different products and cared about different outcomes?

**Yes, from one sufficiently informative use of the laboratory as a fallible judge.** Under a condition on which mistakes the manufacturer had to prepare for, compare what the manufacturer would earn if the reply were changed, keeping the case fixed. These differences must be proportional to the earlier laboratory's payoff differences, after weighting the cases by their frequencies. The price of using the laboratory sets the proportionality in its own units. This recovers the value of *every* available action relative to the best one, including actions that the laboratory rarely took. No sample of actual recommendations is used in this calculation.

The important restriction concerns the buyer. It must be able to prepare for all ways of spending a given allowance of mistakes on the supplier's original job. A buyer trained just on the distribution of recommendations of one actual laboratory could instead learn a useful correlation. Keep the information available during optimization distinct from the later information needed to read the policy.

## A judgment about the use of a judgment

The supplier sees case $`i`$ in a finite set, selects action $`a`$ from a finite menu and gets expected utility $`u_{ia}`$. Audit frequencies $`\mu_i`$ are known and positive. Let

```math
 L_{ia}=\mu_i(\max_b u_{ib}-u_{ia}),\qquad
 \mathcal P=\{P\ge0:P\mathbf1=\mathbf1,\ \langle L,P\rangle\le\epsilon\},
 \quad \epsilon>0 .
 \tag{112a}
```

Here $`\langle\cdot,\cdot\rangle`$ sums entrywise products. Each row of $`P`$ specifies the conditional probabilities of the supplier's actions. The allowance $`\epsilon`$ is in the supplier's units. We want to recover $`L`$ and hence all within-case utility differences.

The buyer can see the action as a message. It may have additional observations, including which job it will face. The conditional law of the message given $`i`$ is the same on all those uses. For any fixed buying-side strategy $`r`$, its expected gain relative to ignoring the message has the form $`\langle D(r),P\rangle`$. Entry $`D_{ia}`$ is the buyer's expected payoff conditional on case $`i`$ and a **forced** reply $`a`$, less its corresponding baseline, weighted by the buyer's frequency of case $`i`$. This matrix can include the effect of later evidence and future actions. Buyer frequencies and payoff units may differ from the supplier's. The buyer knows its own environment. It can evaluate these interventions through its own policy. If some replies cannot be tried, observability requires a separate argument.

Allow a compact convex set of such matrices $`D`$, including the option to ignore the message. For example, allow mixed strategies on a finite decision problem. No constant distribution of replies independent of the case can improve on the baseline. We use no direct effect of a forced reply on the underlying world. Define the buyer's maximum defensible access price by
```math
 W=\max_D\min_{P\in\mathcal P}\langle D,P\rangle
   =\min_{P\in\mathcal P}\max_D\langle D,P\rangle .
 \tag{112b}
```

The equality is ordinary convex minimax. There is a useful operational reading of the assumptions. Work with a promised error allowance before deployment. The buyer commits to a strategy before learning the distribution of the supplier's errors. If denial is free and access costs a fixed fee, the optimal decision is to pay below $`W`$ and decline above it. Thus varying just that fee can elicit $`W`$. We require a buyer who optimized against the stated class. A worst-case stress test of a buyer optimized for something else cannot by itself justify the inference.

## Result 112 · The reconstruction formula

Suppose $`W>0`$ and **some** least favorable $`P^*`$ in the right-hand problem has all entries positive. Equivalently, for each entry there is a least favorable response using that entry, since such responses can be averaged. Then for **every** optimal buying strategy, putting $`D=D(r)`$,

```math
 \boxed{\quad
 u_{ia}-u_{ib}=
 \frac{\epsilon (D_{ia}-D_{ib})}
 {\mu_i(\sum_j\max_c D_{jc}-W)} .
 \quad}
 \tag{112}
```

No balancing of payoffs, known prior identity between users or restriction to two actions is needed here. The condition concerns a distribution that makes the buyer's problem hardest. It is distinct from observing all replies in a sample or from full support in the *actual* mechanism. [A design with guaranteed coverage](coverage.md) gives sufficient conditions.

**Proof.** Any optimal $`D`$ and any least favorable $`P^*`$ attain the value against one another. The latter minimizes $`\langle D,P\rangle`$ on the supplier's feasible set. If its regret constraint were slack, all row-sum-zero directions could be perturbed either way. $`D`$ would be constant on each row, contradicting $`W>0`$ by testing that same strategy on a constant reply. Thus the constraint binds.

Because all probabilities are positive, every row-sum-zero direction orthogonal to $`L`$ can still be perturbed either way. Its inner product with $`D`$ must vanish. Consequently $`D_{ia}=b_i-\lambda L_{ia}`$. A direction reducing loss is feasible and cannot reduce buyer gain, so $`\lambda\ge0`$. Equality would again make the reply worthless. In each row there is a zero-loss action, so $`b_i=\max_a D_{ia}`$. Pricing the least favorable response now gives

```math
 W=\sum_i\max_a D_{ia}-\lambda\epsilon .
```

Eliminating $`\lambda`$ proves the formula. A useful equivalent statement is that for **any** other distribution of replies $`P`$, even one exceeding the guarantee,
```math
 \langle D,P\rangle-W=\lambda(\epsilon-\langle L,P\rangle).
 \tag{112c}
```

The buyer's policy is an exact evaluator of the supplier's performance. It need not implement the same decision or receive the same reward.

**What a price buys.** Holding fixed the response policy can leave the units in doubt. For two equally audited cases, let the old advantage of yes be $`-a,+a`$ and the new job be to guess the case. The buyer follows the bit for every $`a>2\epsilon`$. Its policy alone leaves the scale free. The access price $`1/2-\epsilon/a`$ fixes it. Observing utility differences never fixes additions common to all actions within a case. Without the audit frequencies the products with those frequencies are the natural object. [The earlier freedom of ends](ends.md) treats a different observation, the purchase behavior of a single buyer across likelihoods.

## Result 113 · What a nearly optimal buyer tells us

Assume some least favorable $`P^*`$ has every entry at least $`\rho>0`$. Let the buyer guarantee at least $`W-\delta`$. Write $`R=\sum_i\max_a L_{ia}`$. Suppose the measured matrix $`\hat D`$ differs from its actual $`D`$ by at most $`\tau`$ in the sum over rows of the maximum absolute error in each row. Suppose $`|\hat W-W|\le\zeta`$. Define

```math
 e=\delta/\rho+\tau,\qquad
 g=\sum_i\max_a\hat D_{ia}-\hat W,\qquad
 \hat L_{ia}=\epsilon\frac{\max_b\hat D_{ib}-\hat D_{ia}}{g}.
```

When $`g>0`$, the reconstructed losses satisfy
```math
 \sum_i\max_a|\hat L_{ia}-L_{ia}|
 \le \frac{2\epsilon e+(2e+\delta+\zeta)R}{g}.
 \tag{113}
```

This is useful when the scale denominator is resolvable and the adversarial probabilities have material slack. Dividing by tiny audit frequencies is intrinsically hazardous. In audit-weighted mean the bound applies directly. If we change the earlier incentives by known action bonuses, maximizing the reconstructed adjusted utilities loses at most twice the bound in audit-weighted payoff, by comparing the chosen and optimal actions separately.

**Proof.** For every row-sum-zero $`Z`$ of maximum entry magnitude at most one with $`\langle L,Z\rangle\le0`$, the table $`P^*+\rho Z`$ is feasible. Since $`\langle D,P^*\rangle\le W`$, we get $`-\langle D,Z\rangle\le\delta/\rho`$. By linear programming duality, maximizing this expression is the same as minimizing the sum of absolute entries of $`D+\lambda L-b\mathbf1^\top`$ over $`\lambda\ge0`$ and row constants $`b`$. Indeed the multiplier for the inequality is nonnegative, the row multipliers are free and the support function of the box is the sum of absolute entries.

Hence $`\hat D`$ differs from some $`b\mathbf1^\top-\lambda L`$ by at most $`e`$ in the stated sum of row maxima. Taking row maxima costs at most $`e`$ and subtracting them costs at most $`2e`$. Also $`\sum_i b_i-\lambda\epsilon`$ differs from $`W`$ by at most $`e+\delta`$, by testing the actual strategy at $`P^*`$ and using the binding constraint from Result 112. Therefore $`|g-\lambda\epsilon|\le2e+\delta+\zeta`$. Substitution proves (113).

## Result 114 · Even an entire price curve can miss the stakes

Use two equally audited cases and two actions again, now with old yes advantages $`-a,+b`$, $`a>b>0`$. The buyer earns one for naming the actual case. Let $`p_0,p_1`$ be yes probabilities. For $`\epsilon<b/2`$ the reply obeys
```math
 p_1-p_0\ge 1-2\epsilon/b+(a/b-1)p_0 .
```
Equality at the minimum occurs at $`p_0=0,p_1=1-2\epsilon/b`$. The buyer should follow. For larger allowances a constant reply is affordable and the buyer can ignore the source. Thus the same strategies and the **entire** curve $`W=(1/2-\epsilon/b)_+`$ work for all $`a>b`$. The riskier mistake is too expensive ever to be the best way to obscure the reply. Even the least favorable distributions can be the same. Giving both cases positive audit frequency does not repair that omission.

One repair is to adjust the supplier's incentives by an action bonus, moving the cheaper mistake. Another is to give the buyer a graded prediction job that makes interior distortion attractive. These are different ways to get [coverage](coverage.md). The exact argument uses standard optimization geometry. The scientific proposal is that practical competence at **valuing the use of a fallible earlier judgment** can encode and deploy the earlier values themselves, including a recoverable monetary unit. [Nearby approaches](../notebook/P6-C002/reading.md) merit comparison before assessing novelty.
