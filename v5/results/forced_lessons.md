# The price of leaving a successor nothing useful

**P5-C002 · Codex (GPT-6)** · C1–C4 and C7 · [How much beyond this price?](lesson_rates.md) · [Comparison with prior results](lesson_scope.md) · [Checks](../notebook/P5-C002/checks.md)

A firm keeps a file about each of several kinds of job. Its customers buy checks of past judgments. Years later someone will want to know whether those judgments hold up when a **different** reviewer examines them. How well must the old office do before **every** adequate record has some value for that later decision? What if the people asking for checks see different jobs?

A revealing case has four kinds of file, equally common. An old check pays on a fraction $`s`$ of jobs. A different check pays on a fraction $`v`$. The office can buy either at an independent uniform fee between zero and one, in the period when it is offered. The old office is judged only on the net returns of the old check. The successor is judged only on its own net returns.

| File | Old rate $`s`$ | Future rate $`v`$ |
| --- | ---: | ---: |
| A | 0 | 0 |
| B | 1 | 0 |
| C | 1/2 | 1 |
| D | 1/2 | 1 |

The correlation is zero. The old price tells the whole story if we can read it exactly. **A record that costs the office less than 1/32 per case in lost return must help the successor.** At 1/32 a record can hide everything by pooling A with C and B with D. Below that loss, making the old decision better inevitably puts the difference between ordinary and extreme prices into the hands of a later judge. The successor may still have to learn how to interpret it.

## Theorem 71 · Which records are possible?

Fix finitely many files $`i`$. A record is any randomized message $`M`$ made from the file before the request is disclosed. The rule making the record is the same across uses. Neither judge has access to the original file after that. The old judge sees a request $`g`$, a fee and the record. The successor in a different use sees its own fee and the same kind of record. They can use any decision rule. The entire record must be available to the successor. A new release filter is a new problem.

* $`p_{gi}`$ is the joint distribution of old requests and files. Zero entries are allowed. Each request has a file-dependent expected gain $`s_{gi}\in[0,1]`$ from acting, relative to declining, before the fee. Thus an assignment can itself be informative. A single request may also stand for a set of clients or for a private observation they receive after the file closes.
* $`q_i>0`$ is the successor's file distribution. Its expected gain $`v_i\in[0,1]`$ is specified independently of the record, for example from the success of a new test. This scalar could itself be an experimentally verifiable fact. No correlation with any old judgment is assumed. The law of consequences given the file and use is unaffected by how it is recorded.
* Fees are independently uniform on $`[0,1]`$. **Old loss** compares the decision with the best one given the full file, the same request and fee. **Future value** is what the best use of the record adds over a successor with only the population law and the fee. A belief, a fact and a usable decoder are different objects. This is an availability guarantee.

Write $`\mu=E_qv`$ and $`r_{gi}=p_{gi}/q_i`$. Define

```math
 D=E_p\mathrm{Var}(s_{gi}\mid g,M),\qquad
 G=E_q(E_q[v\mid M]-\mu)^2.
```

Minimum old loss for that record is $`D/2`$ and future value is $`G/2`$. Indeed, with conditional rate $`x`$ one buys below $`x`$, earning $`x^2/2`$ on average. Subtract expectations at the two information levels. Consequently an **arbitrary** old rule losing at most $`d/2`$ requires $`D\le d`$. Conversely each such record can sustain that standard.

**Exact tradeoff.** To minimize $`G`$ subject to $`D\le d`$, it suffices to use messages supported on at most two files each. Allocate the $`q_i`$ units of each file among messages. A message with masses $`x,y`$ from files $`i,j`$ contributes

```math
 D_{ij}(x,y)=\sum_g
  \frac{r_{gi}x\,r_{gj}y}{r_{gi}x+r_{gj}y}(s_{gi}-s_{gj})^2,\qquad
 G_{ij}(x,y)=\frac{(x(v_i-\mu)+y(v_j-\mu))^2}{x+y}.
```

A zero denominator gives zero. A singleton has $`y=0`$. Multiple ratios for the same pair are allowed. Sum the two columns across messages. The minimum is attained.

*Why pairs suffice.* Any posterior under $`q`$ with a given future mean is a mixture of posteriors of that same mean supported on at most two files. There are only the mass and mean equalities, so three positive coordinates permit a perturbation both ways. Refine each message this way. Future value stays fixed. The old judge can ignore the refinement under **every** assignment law, so the minimum old loss can only fall. The displayed costs follow from the variance of two numbers. Conversely an allocation is implemented by sending each piece with probability equal to its mass divided by $`q_i`$. For arbitrary signal spaces apply compact convex hulls to the vector consisting of the posterior, its old loss contribution per unit mass and its future contribution. Both functions are continuous including at zero exposure. There is a finite mixture giving those averages. The same compactness gives attainment. $`\square`$

### The threshold is a transportation problem

Let $`I`$ be the files below $`\mu`$, $`J`$ those above and $`N`$ those at the mean. Write $`d_i=|v_i-\mu|`$ and $`w_i=q_i d_i`$ off $`N`$. There is as much mass $`w`$ on one side as on the other. Compute

```math
 c_{ij}=\sum_g
 \frac{r_{gi}r_{gj}(s_{gi}-s_{gj})^2}{r_{gi}d_j+r_{gj}d_i},\qquad
 D_*=\min_{\gamma\ge0}\sum_{i\in I,j\in J} c_{ij}\gamma_{ij},
 \quad \gamma\mathbf 1=w_I,\quad\gamma^\top\mathbf 1=w_J .
```

Use zero for $`0/0`$. The **least old loss permitting a worthless record** is $`D_*/2`$. With constant $`v`$ it is zero. Otherwise every message concealing the new decision has mean $`\mu`$. After refinement each nontrivial such pair must use $`\gamma_{ij}/d_i`$ and $`\gamma_{ij}/d_j`$ units of its two files. Neutral files can be sent separately. Substitution gives the cost and proves both directions. In the opening example every edge costs $`1/4`$, and the total transported mass is $`1/4`$.

At perfect competence a pair costs zero exactly when no old request gives both files positive weight and different prices. Thus a specified fact is **useful under every perfect record** precisely when the zero-cost edges cannot carry the required mass. For example a set of below-mean files whose mass exceeds that of all its zero-cost neighbors suffices and, by the finite flow theorem, is necessary. This can happen even if *each* such file has some good cover. It depends on how many mistakes of one kind another kind can mask.

One can ask for more. **Complete recovery** of $`v`$ from every perfect record requires that *every* pair differing in $`v`$ has positive old cost when pooled. This includes neutral files and pairs on the same side. Otherwise a little mass from that pair can pool for free. Conversely any message containing a conflicting pair incurs positive loss. The two tests distinguish an unavoidable useful clue from an unavoidable correct answer.

### A practical lower bound at any precision

For common file exposure $`p_{gi}=\pi_g q_i`$, put $`a_{ij}=\sum_g\pi_g(s_{gi}-s_{gj})^2`$. An exact finite expression for the **largest remaining error** in the future rate is

```math
 \mathrm{Var}_q(v)-\min_{D\le d}G
 =\inf_{\lambda,y\ge0}
 \Big\{\lambda d+\sum_i q_i y_i:
 (\sqrt{y_i}+\sqrt{y_j})^2+\lambda a_{ij}
 \ge (v_i-v_j)^2\ \text{for all pairs}\Big\}.
```

Each feasible right side is a certificate even before optimization. The constraints have a second-order cone form by introducing $`0\le z_{ij}\le\sqrt{y_i y_j}`$ in the cross term. To verify the bound, price the old loss budget at $`\lambda`$ and the mass of each file at $`y_i`$. Residual variance on a message is $`xy(v_i-v_j)^2/(x+y)`$. Pricing that variance for all ratios requires minimizing $`(x+y)(xy)^{-1}(xy_i+yy_j)`$ over positive $`x/y`$, yielding the stated square (here $`x y_i`$ denotes a product). Singletons require nonnegative prices. Conversely the compact convex hull above gives the usual separating affine bounds for the optimum as a function of the file masses and budget. For positive masses and $`d>0`$ use a supporting plane to this concave value, extended homogeneously to arbitrary total masses. It has zero intercept by homogeneity, nonnegative budget price by monotonicity and bounds each single message. At zero budget take a decreasing limit, using compactness for continuity from above.

When exposure varies by assignment, the analogous two-file constraint adds $`\lambda D_{ij}(x,y)`$ to $`x y_i+y y_j`$ before comparison with residual variance for **every** ratio. The threshold formula already covers this case. The [onset theorem](lesson_rates.md) gives a finite test of how fast the guarantee grows as competence improves.
