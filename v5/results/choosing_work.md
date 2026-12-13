# What facts must a competent institution know if it chooses its own work?

**Theorem 235 · P5-C004 · Codex (GPT-6)** · C1–C7 · [Further concentration](chosen_pairs.md) · [Changing one's aims over time](settled_work.md)

A school studies which qualifications travel well from one profession to another. Students who care enough about good advice can switch to professions the school already understands. The school then has a reason to invest even more in those professions. How much of the world must it learn?

In one example students get nearly all the available benefit of good advice, yet the archive is worth only **16% of full information on independently chosen work**. Reserving even a vanishing share of appointments for outside referrals can bring this up to 100%. This holds across all ways of recording the evidence.

## A price for changing one's agenda

There are $`d`$ professions with independent fair signs $`X_i`$ distinguishing two kinds of training. A use $`e`$ is a pair of professions. A recommendation based on the first qualification holds up in the second with probability $`3/4+\delta X_iX_j`$, with $`0<\delta\le1/8`$. The same probability applies in reverse order. Use [the option to check](judgment_review.md) at a uniform price. Without it every best unverified decision can ignore the evidence. With it the fraction of the full saving $`\delta^2`$ available from a common file $`Z`$ is

```math
 g_e=E\!\left[E(X_i X_j\mid Z)^2\right].
```

This follows from T182 even if students have opposite preferences for a match or a mismatch. Use the full saving as unit of value. The file can be any prefix message about the signs, of expected length $`L`$ at a price $`c`$ per bit. Independent public coins are free and included in the reader's information.

Choose the distribution $`q`$ of voluntary uses and the file **design** before seeing the signs or any common random seed. Realize the file before drawing the work independently. Students give up something by concentrating on fewer careers. Moving away from uniform $`u`$ on pairs costs $`D(q\|u)/\beta`$ in natural logarithms, with $`\beta>0`$. A fraction $`\epsilon`$ of work is assigned externally and uniformly. The joint objective is

```math
 V=(1-\epsilon)\left(\sum_e q_e g_e-D(q\|u)/\beta\right)
        +\epsilon\sum_e u_e g_e-cL .
```

For fixed design this gives ordinary logit demand with responsiveness $`\beta`$. We first ask about **joint efficiency**. An institution reacting only to present enrollment may behave differently.

## How much common ground?

Let $`d,\beta\to\infty`$, $`d\beta c\to\alpha\in(0,\infty)`$ and $`\beta\epsilon\to\kappa\in[0,\infty)`$. Define $`U(r)=(1-2h^{-1}(1-r))^2`$ with binary entropy in bits inverted on $`[0,1/2]`$. Then

```math
 \lim\beta(1-\sup V)=
 \min_{\substack{0<x\le1\\0\le r\le1}}
 \left\{-2\ln x + \alpha [x+(1-x)r]
        +\kappa\left[1-\left(x+(1-x)U(r)\right)^2\right]\right\}.
```

Interpret $`x`$ as the fraction of professions closely studied and $`r`$ as a rate for the others. A ledger of the first group and a lossy record of the rest attain the answer. For any sequence within $`o(1/\beta)`$ of optimal, there are sets of professions of fractions $`x_d`$ such that

* Voluntary demand approaches uniform on pairs inside these sets in total variation.
* From judgments there one can recover membership in the two training classes up to a common reversal, with vanishing expected fraction of errors.
* Every limit point of $`x_d`$ is an optimizing $`x`$. On a subsequence with limiting $`x`$, if the minimizing rate is unique at that $`x`$, the file's value on uniform outside referrals tends to $`[x+(1-x)U(r)]^2`$. At $`x=1`$ this is one regardless of rate.

The last value assumes a reader who can use everything in the file. The deployed rule may do worse on neglected pairs when $`\kappa=0`$. The competence scale matters. A file storing all signs is within $`O(1/\beta)`$ of optimal whatever the optimum.

### Example and a change in policy

Without protected demand, $`r=0`$ suffices and $`x=\min(1,2/\alpha)`$. At $`\alpha=5`$ the answer jumps as protected demand grows.

| Limit of $`\beta\epsilon`$ | Share of professions on the chosen agenda | Benefit on a uniform question |
|---:|---:|---:|
| 0 | .400 | .160 |
| 1 | .500 | .250 |
| 1.5 | .667 | .444 |
| Just below the transition | .719 | .517 |
| Above the transition | 1 | 1 |

Indeed $`U`$ is concave with derivative at zero $`2\ln 2`$ by [T191](future_tests.md). Up to $`\kappa=25/16`$ the marginal cost of $`r`$ exceeds its benefit for $`x<1`$ since $`5>4\kappa\ln 2`$. Compare the local minimum $`x=4/(5+\sqrt{25-16\kappa})`$ to $`x=1`$ in $`-2\ln x+5x+\kappa(1-x^2)`$. The difference increases strictly to the merger of the stationary points and crosses zero once, at $`\kappa=1.542757764\ldots`$. Both optima are possible at equality. Full coverage stays optimal thereafter because any solution with incomplete benefit pays a strictly increasing penalty. At fixed positive responsiveness with $`dc\to0`$ even voluntary customers alone suffice for full recovery in the limit. Buying everything costs vanishingly little and any near optimum must have both vanishing relative entropy and vanishing customer loss.

## Proof

**Reduce the choice of goals.** Write $`G=\sum u_e g_e`$ and $`S=\sum u_e\exp[-\beta(1-g_e)]`$. Completing the relative entropy gives

```math
 \beta(1-V)=(1-\epsilon)\left[-\ln S+D(q\|q^*)\right]
            +\beta c L+\beta\epsilon(1-G),\qquad
 q_e^*=u_e\exp[-\beta(1-g_e)]/S .
```

All terms are nonnegative. A bounded deficit is attainable by full filing. Hence $`S`$ stays bounded away from zero along a near optimum.

**Locate the intensive work.** Enlarge the file for analysis by $`o(d)`$ independent random readings of true signs as in [T191](future_tests.md). For posterior means $`m_i`$ given this enlargement there are errors $`b_e\ge0`$ with uniform average $`o(1)`$ such that

```math
                 g_{ij}\le E[m_i^2m_j^2]+b_{ij}.
```

Indeed conditioning can only improve mean square prediction. The average difference of enlarged pair probabilities from products tends to zero by the entropy chain rule there, and squaring bounded numbers preserves the bound up to a constant.

Choose $`\eta\downarrow0`$ so slowly that $`\beta\eta\to\infty`$ and $`E_u b_e=o(\eta)`$. Form $`A=\{i:E[1-m_i^2]\le\eta\}`$ and put $`x_d=|A|/d`$. Outside its internal pairs, except for a vanishing fraction of all pairs, $`g_e\le1-\eta/2`$. Hence $`S\le x_d^2+o(1)`$ and $`x_d`$ stays bounded away from zero. The few additional readings occur only in this bound and the next.

**Price the rest.** Write $`x=x_d`$ and let $`r`$ be the random average of $`1-h((1+m_i)/2)`$ outside $`A`$ (zero if empty). The analogous rate on $`A`$ tends to one in mean by continuity. Entropy subadditivity and the expected length bound for prefix codes give the first inequality below. For the second, average the pair bound, allowing repetitions at cost $`O(1/d)`$. Bound the square of the empirical average of $`m_i^2`$ by concavity of $`U`$ on the complement.

```math
 L/d\ge x+(1-x)E r-o(1),\qquad
 G\le E\!\left[\left(x+(1-x)U(r)\right)^2\right]+o(1).
```

Thus the scaled deficit dominates the expectation of the proposed objective up to vanishing error, which gives the minimum.

**Attain the bound.** Store signs on a predetermined fraction $`x`$ exactly, so $`S\ge x^2-o(1)`$. Independently use [T191's Hamming construction](future_tests.md) at rate $`r`$ on the remaining signs. On a uniform pair crossing the two sets the attainable gain tends to at least $`U(r)`$, and within the second set to at least $`U(r)^2`$. This suffices. Equivalently, fix one sign in the first set as orientation, record the others relative to it, and compress the remaining relative signs. All signs apart from the anchor are independent fair signs in these coordinates. No answer then reveals the original orientation.

**Read a successful institution.** At optimality all slacks with nonvanishing coefficients go to zero. By compactness the distance of $`(x_d,r)`$ to the minimizing set vanishes in probability. Also $`S=x_d^2+o(1)`$ and $`D(q\|q^*)\to0`$. Thus the weights $`\exp[-\beta(1-g_e)]`$ approach one on average inside $`A`$ and zero elsewhere. This proves the demand claim and implies vanishing pair error there. It gives $`G\ge x_d^2-o(1)`$, enough for the uniform claim when $`\kappa=0`$. For positive $`\kappa`$ the bound on $`G`$ has to be tight.

For a rule evaluated by actual savings, any gap from best reading adds nonnegative loss. Hence its excess relative to full information on voluntary work tends to zero as well. By T182 its probabilities of checking and answering encode pair probabilities with vanishing mean square error. Threshold about $`3/4`$, accounting for the known orientation of the goal. Bounded sign error transfers to uniform internal pairs by total variation. Taking a random anchor and reading its comparisons now suffices for the asserted relative classification. This requires access to the rule's response probabilities over fees and coins. One observed action per task need not suffice.

## What drives this effect?

An agent can succeed by narrowing its ambitions. Yet paying even very little to remain competent on work it did not choose can change what it learns. [Hashimoto et al.](https://proceedings.mlr.press/v80/hashimoto18a.html) analyze how poorer service can drive customers away and deepen representation disparities. [Perdomo et al.](https://proceedings.mlr.press/v119/perdomo20a.html) study how predictions can change the population being predicted. The proposed addition here is a converse **over all records** under a specified choice mechanism, including a threshold for making globally useful factual learning efficient. It needs the stated scale of agenda costs, independent tasks after design and the known prior. A change in enrollment has several possible causes, including [deliberate revision of ends and population replacement](settled_work.md).
