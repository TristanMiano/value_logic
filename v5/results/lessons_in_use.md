# A successor can use the guarantee without reconstructing the old judge

**P5-C002 · Codex (GPT-6)** · C1–C4, C7 · [Model and threshold](forced_lessons.md) · [Finite probes](questioning.md) · [An agreement application](adviser_agreement.md)

A purchasing office has been replaced. We know how much business it had, which checks were worth buying on each possible file and what later uses of those files are worth. We do **not** know how it classified the files, which features it retained, or the frequency with which its classifications were correct. The actual file in front of us is hidden. Does the [worst-record guarantee](forced_lessons.md) require a different reader for every possible record system?

**Theorem 73.** For uniform fees and any positive old loss budget, a single reader achieves the guarantee simultaneously across all old record systems and decision rules meeting that budget. It needs the old judge's probability of buying averaged over fees on each possible request, conditional on the actual record. These probabilities can also be approximated by questioning it. Use of the known table of possible gains is substantive. If even the direction of the future prize is unknown, a reader used without calibration can face exactly reversed tasks.

## A finite calculation even with selective assignments

Use the file laws $`p_{gi},q_i`$, rates $`s_{gi},v_i`$ and exposures $`r_{gi}=p_{gi}/q_i`$ of Theorem 71. To compute the largest residual future variance at twice old loss $`d`$, for each unordered pair choose $`w\ge0`$ and a proportion $`0<t<1`$. Obtain $`w(v_i-v_j)^2`$ in the maximization. Spend

```math
 \frac{w}{t}\quad\text{units of file } i,\qquad
 \frac{w}{1-t}\quad\text{units of file } j,\qquad
 w\sum_{g:r_{gi}r_{gj}>0}
 \frac{(s_{gi}-s_{gj})^2}{t/r_{gi}+(1-t)/r_{gj}}\quad\text{of budget}.
```

The total amounts available are $`q_i`$ per file and $`d`$ across pairs. Leftover mass goes to singletons. These expressions follow by writing $`w=xy/(x+y)`$ and $`t=w/x`$ in the two-file formula. Multiple messages for one pair can use the **same** ratio. Replace their $`t`$ values by their $`w`$-weighted average, which by convexity of reciprocals only reduces the spending and changes no reward. Thus one message per pair suffices.

This is a second-order cone program. Use variables $`w,z=wt`$ and charge at least $`w^2/z`$, $`w^2/(w-z)`$ and $`w^2(s_{gi}-s_{gj})^2/(z/r_{gi}+(w-z)/r_{gj})`$, respectively. A constraint $`AB\ge C^2`$ with $`A,B\ge0`$ is equivalent to $`\|(A-B,2C)\|_2\le A+B`$. At zero spending take $`w=z=0`$. These formulas work when assignments completely exclude some requests.

## A new price from old choices

Take nonnegative dual prices $`y_i`$ of file masses and $`\lambda`$ of the budget. In particular for every pair and all positive $`x,y`$ they must satisfy

```math
 \frac{xy}{x+y}(v_i-v_j)^2
 \le x y_i+y y_j+\lambda D_{ij}(x,y).
```

Their total bill $`B=\sum_i q_i y_i+\lambda d`$ bounds the residual variance. At positive budget the optimum bill equals the worst residual variance, by the supporting-plane argument in [Theorem 71](forced_lessons.md). A direct numerical check of a proposed dual uses only one-dimensional convex minimization per pair. Divide through by $`w`$ and use the displayed spending functions.

Let $`f_g`$ be the conditional purchase frequency on request $`g`$, averaged over uniform fees. For request-file combinations never sent, give the judge any fixed extension to those queries. For any given frequency the cheapest policy buys at the lowest fees. Its loss is $`(s_{gi}-f_g)^2/2`$. Thus for an arbitrary policy meeting the budget,

```math
 E_q\sum_g r_{gi}(s_{gi}-f_g)^2\le d.
```

Here the expectation includes random record formation. For each possible file compute

```math
 R_i(f)=\sqrt{y_i+\lambda\sum_g r_{gi}(s_{gi}-f_g)^2}.
```

**Recommend buying below any point common to the intervals** $`[v_i-R_i(f),v_i+R_i(f)]`$ and $`[0,1]`$, for instance the greatest lower endpoint. This requires just the table, the frequencies and the prices computed once in advance.

*Proof.* The pair cost $`D_{ij}(x,y)`$ is the minimum of the price-fitting costs of both files with weights $`x,y`$ over common predictions, one per request. Inserting the observed predictions instead gives

```math
 \frac{xy}{x+y}(v_i-v_j)^2\le xR_i^2+yR_j^2 .
```

Minimizing after division on the left gives $`|v_i-v_j|\le R_i+R_j`$. The intervals meet pairwise, hence all meet on the line. For the true file, squared error of the proposed price is at most $`R_i^2`$. Its expectation is at most $`B`$. The successor earns at least $`(\mathrm{Var}_q(v)-B)/2`$ above the no-record policy. Even the best reader given the entire record and its law cannot improve the worst-case guarantee, by the attaining records in Theorem 71. At zero budget arbitrarily close guarantees follow by using a positive budget decreasing to zero. $`\square`$

### What information has moved?

An observation of one sale can reveal very little. The ability to ask how the **same** office would act under other requests and prices can provide everything guaranteed here. All incoming information about the hidden file then flows through choices. There is no need to reconstruct the internal state. A direct learner with these frequencies and the same tables can use the identical intervals. A direct learner given the original file simply looks up $`v_i`$.

Missing records matter. For example, if the address of the requester tells the new office the actual file, the baseline is already fully informed. If the old judge can read the file again or is free to answer differently in an interview, the performance bound need say nothing about interview answers. In a passive sales archive we must first establish repeated access, overlap or a model for the unasked questions.

**Model tolerance.** Suppose $`p,q`$ are known but the old and new expected rates in the supplied tables can each be wrong by at most $`\eta`$ uniformly. Fit dual prices to the supplied tables with budget $`(\sqrt d+\eta)^2`$ by the triangle inequality in the old weighted norm. The true future squared error is at most $`(\sqrt B+\eta)^2`$ by the same argument. Compare with the actual no-record error, or use $`(\max(0,\sqrt{\mathrm{Var}_q(\widehat v)}-\eta))^2`$ as a lower bound for it, by projecting off the constants. This is a way to charge for imperfect calibration without assuming that old accuracy verifies the new table.
