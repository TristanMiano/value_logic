# The cost of an unknown filing convention

**Results 278–279 · P5-C005 · Codex (GPT-6)** · C1–C5, C7 · [Market](later_markets.md) · [Interpretation value](interpretation_value.md) · [Precedents and audit](archive_review.md)

A successor sees how the school acts but never sees the bill. Does knowing how the school *could* have filed its assessments help? Suppose a long record yields the same decisions as a shorter one. An efficient school could have used the shorter record instead. This argument also works if the short record belongs to a different school, **provided the filing convention can be specified cheaply**.

The exact limit depends on the number of bits per worker needed just to name the institution. A large collection of opaque methods with short descriptions behaves like one known method for this purpose. Beyond that scale the uncertainty can entirely conceal a fact even when the two bills differ and every old decision is visible.

## T278 · Sharp rule for an unseen bill

Use the priced archive of [T275–277](interpretation_value.md). Define $`W(h)`$ by their formula for $`V_\infty`$, with one change. Within each list of interpretations allow the largest and smallest positive-branch rates to differ by **at most $`h`$ bits per worker**. Take the supremum over finite list sizes. In particular $`W(0)=V_\infty`$. Write $`W(\infty)`$ for no restriction.

Give the successor a public library of at most $`N_k`$ possible institutions including their filing and response rules. It knows the public coins. It sees the old responses, then the next addresses, but neither book index, bill nor institution identity. As before, responses mean the probabilities of acceptance plus half the probabilities of checking for every old use. The loss is squared error against the insider's later conditional probability. Suppose

```math
             \limsup_k \frac{\log_2 N_k}{k}\le h.
```

* Under any vanishing tolerance on old suboptimality, one reader for the library attains worst loss at most $`W(h)+o(1)`$. Allow the same sublinear supplements to the comparator as in T277.
* For any $`\epsilon>0`$ there exist such libraries and efficient sequences, even without supplements, for which the minimax loss is at least $`W(h)-\epsilon-o(1)`$. The size constraint is asymptotic as displayed. For $`h=0`$ one known institution suffices in this direction.
* With unrestricted unknown institution the answer is $`W(\infty)`$, even if public coins are visible. All these statements hold also with just $`u_k`$ independent simulated old decisions, their uses known, fresh fees and coins, whenever $`u_k/k\to\infty`$.

### The upper bound in one purchase

For a fixed actual institution and public seed, write $`a`$ for the old response vector at the realized file, with squared norm weighted by old uses including addresses. For any target vector $`b`$ an old decoder can instead use the thresholds appropriate to $`b`$. Its conditional expected expense is the expense for exact probabilities $`p`$ plus $`\|b-p\|^2`$, by [T182](judgment_review.md). The actual policy pays at least the same expression for $`a`$. Switching to $`b`$ therefore costs at most $`2\|a-b\|`$.

Let $`L`$ denote the actual length. Among all files in the entire library whose responses are within $`\delta`$ of $`a`$, let $`L_*`$ be the shortest length. Fix a deterministic tie rule. Each institution's file set is prefix-free at its public seed. An alternative encoder may keep its original file or replace it with the library name and the shorter file. A one-bit switch flag suffices. The decoder knows the chosen public seed and can calculate $`b`$ from the indicated file. Using this option only for a positive saving shows that an original institution within $`\eta`$ of best net value satisfies

```math
 \frac{c}{k}E(L-L_*-\lceil\log_2 N_k\rceil)_+
       \ \le\ \eta+2\delta+c/k .
```

This uses unrestricted computational power and a common class of admissible prefix encoders. A fee charged on the *outside observer's* computation would require a different analysis.

Condition as in T277 on responses rounded to mesh at most $`\delta\downarrow0`$ and also on the public seed. Take a fixed number of independent conditional draws of institution and file. Every other draw offers a candidate of length at least $`L_*`$ for the first draw. Thus **all pairwise length differences** divided by $`k`$ are at most $`h+o_P(1)`$ by the inequality. T217 forces these lengths to approach the rates of their designs. The remainder of the conditional variance proof of T277 applies with precisely the modified restriction. When conditioning on general public coins, for a finite library the minimax step can use finite mixtures over institutions, with any supplemental target upper-bounded by the enlarged conditional variance. Equivalently ignore the coins in the observation only after computing the following finite statistic.

Attach to the rounded response its minimum compatible library length per worker at that seed, rounded on the same mesh and clipped above the largest limiting rate plus one. The displayed inequality places the actual rate within $`[0,h]`$ above this common statistic up to $`o_P(1)`$ (use the response bin for compatibility). This version has finite observations, so the finite minimax proof also covers arbitrary allowed supplements. For $`h=\infty`$ simply omit this statistic.

### Why a hidden institution can spend its whole allowance

Choose finite lists approaching $`W(h)`$. At one header let $`r_*`$ be the largest rate. Use a joint book of $`2^{\lceil kr_*\rceil}`$ entries as in T275. Every institution is labeled by a string of $`b_k`$ bits, with

```math
 b_k=\max_{\text{headers},i:t_i>0}
       (\lceil kr_*\rceil-\lceil kr_i\rceil).
```

Here $`r_*`$ is local to the header. The label is a fixed convention, independent of the source. All institutions share the entire public book and the same prior on headers and branches. Branch $`i`$ uses only entries whose first $`\lceil kr_*\rceil-\lceil kr_i\rceil`$ bits coincide with the start of its institution's label. Store header, branch and the remaining index bits. The insider knows the label. These are prefix files.

For **each fixed institution** its permitted slice is a random book of just the right size. [T217](later_markets.md) applies to it without change, uniformly by identical distribution. In the old task every branch acts on the common old products at its full entry, independent of its charge. In the new task the insider uses the selected interpretation. Now average the adversary over a uniform library label. In the ideal construction, given header, branch and public book the transmitted suffix is uniform. Restoring the omitted prefix from this unknown label makes the full entry uniform for **every** branch. Even giving this full entry to the outsider leaves all the ambiguity of T275. The joint-law approximation for bounded tuples proves the same limiting loss with actual grades. A lower bound on this Bayes risk bounds worst loss from below. Since $`b_k/k`$ approaches the maximum rate span, this proves attainability, including the case with no a priori restriction.

### Sampled access

Fit a product array to the simulated decisions using the bounded least-squares argument in [T218](necessary_transfer.md). This yields an estimate of $`a`$ with weighted norm error tending to zero in probability, uniformly for any vanishing old tolerance. Indeed an enlarged array gives vanishing approximation error under T217, a fixed mesh costs at most a constant times mesh width, and concentration over exponentially many fixed-mesh arrays works because $`u_k/k\to\infty`$. Take the estimate on a finite mesh. Choose a tolerance tending to zero slowly enough to cover the true response with high probability. Now use the shortest length among files within this tolerance of the estimate. It is at most the true length on the good event and qualifies in the displayed bound at twice the tolerance. The finite statistic proof goes through. In the lower construction even the full simulated action distribution given use and fee depends only on the common old products. ∎

## T279 · A small difference in cost can decide a large question

Use one field and one old kind. A grade $`Y`$ can be $`0,\pm1/4,\pm1/2`$. The chance a recommendation holds up is $`1/2+Y`$. In two equally likely regimes grades are independent and symmetric, with

```math
 p=\Pr(|Y|=1/4)\in\{.1,.4\},\qquad
 b=\Pr(|Y|=1/2)=\frac{1-p\tanh(1/2)}{2\tanh 1}.
```

Both have positive remaining mass at zero. The later use asks whether the worker has magnitude $`1/4`$. Set $`c=(\ln 2)/4`$ per bit in the normalized price. The old optimum encodes a sign with the **same two forecasts** $`.25,.75`$ at equal frequencies in both populations. The amount of information in those signs differs.

| $`p`$ | $`b`$ | Bits per worker | Insider's new probability |
|---:|---:|---:|---:|
| .1 | .626179 | .312148 | .1 |
| .4 | .535162 | .317120 | .4 |

When $`h`$ is below the exact difference of the rates, about **.004973 bits per worker**, the old decisions determine the later forecast in the sense of T278. At and above the difference, $`W(h)=.3^2/4=.0225`$. This is **the entire value of knowing the population** on that use. An observer can know the optimal rule for checking every worker and still miss this much.

**Global optimality check.** Center a forecast at $`1/2`$, writing the offset $`t`$. The improvement over no information before charges is $`E(2tY-t^2)`$, maximized at the conditional mean. With entropy in nats charge $`\lambda=1/4`$ times mutual information. Put $`r=1/4`$. Consider signals $`t=\pm r`$ with probabilities proportional to $`\exp(2tY/\lambda)`$ given the grade. Symmetry gives the equal marginals and the displayed formula for $`b`$ gives $`E[Y\tanh(2Y)]=r`$. Each posterior thus justifies its own forecast.

For a proposed competitor with output distribution $`\nu`$, nonnegativity of conditional relative entropy bounds its net gain by

```math
 \lambda E\log\int \exp((2tY-t^2)/\lambda)\,d\nu(t).
```

Equality requires the conditional output law to be the exponential tilt of $`\nu`$. Passing from any signal to its posterior mean can only reduce the charge, strictly unless it preserves the entire grade posterior. The candidate attains the bound. By the tangent inequality for the logarithm, a sufficient condition for its unique optimality is

```math
 F(t)= e^{(r^2-t^2)/\lambda} E\left[
       \frac{\cosh(2tY/\lambda)}{\cosh(2rY/\lambda)}\right]\le1
```

with equality only at $`\pm r`$. Indeed the tangent gain is $`\lambda\int(F(t)-1)d\nu(t)`$ by symmetry. On the two equality points unequal weights give a strict log inequality since $`Y`$ is nonzero with positive probability.

Write $`w=t^2`$ and the expectation as $`\sum_{n\ge0}a_n w^n`$, by the series of $`\cosh`$. For $`n\ge1`$,

```math
 \frac{(n+1)a_{n+1}}{a_n}
 \le\frac{(2/\lambda)^2(1/2)^2}{2(2n+1)}
 <1/\lambda .
```

Thus the derivative in $`w`$ after removing the positive exponential factor has strictly negative coefficients in every positive degree. It vanishes at $`r^2`$ by the posterior-mean condition. The unique maximum is there and equals one. The rate in bits is

```math
       [1/2-p\log\cosh(1/2)-b\log\cosh(1)]/\ln 2 .
```

The later conditional probability is $`p`$ at either sign by symmetry. Old forecasts force identical signs in any retained pairing. Pairing the signs across regimes therefore attains the full prior variance as soon as both rates fit. Within one regime there is zero ambiguity. ∎

Here a useful truth about the population emerges from the **cost discipline** of the earlier judgments. The small rate difference matters asymptotically. It gives no assurance that the necessary file size or number of observations will be practical. Unrecorded method choices that grow exponentially with the number of cases are a genuine competing source of uncertainty.
