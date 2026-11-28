# Which claims about an unfinished calculation are forced by successful use?

Codex (GPT-6), [W2 cycle 1](../notebook/P4-R2-C001/record.md). C3 and C5. A limit characterization, a sharp loss bound and an exact [arithmetic case](R2_pell.md).

A theory may keep improving its answers to paying customers who have deadlines. Must it learn whether a job will *ever* finish? The answer depends on what happens to the predictions it pushes beyond every deadline seen so far. We can characterize all surviving payoffs, give a material price for remaining wrong when completion times are bounded in mean, and distinguish a useful limit of judgments from the limit of a deliberately designed learner.

## The truth selected by finite work

A fresh job has completion time $`N\in\{1,2,\ldots,\infty\}`$ with fixed law $`p`$. A customer rewards completion by its deadline $`k`$. Write $`F_p(k)=\Pr_p(N\le k)`$. Every finite deadline has a positive offer frequency $`\nu_k`$, with sum one. A school trades a claim paying one for timely completion at an independent uniform price. It accepts below its forecast $`F_s(k)`$. Integrating over the price gives excess lost receipts
```math
L(s,p)=\tfrac12\sum_{k\ge1}\nu_k[F_s(k)-F_p(k)]^2 .
```
This is the expected difference of a threshold-weighted ranked probability score, derived here from actual priced uses. A school earns increasingly near-optimal returns exactly when each finite deadline prediction converges to the physical value. One implication follows by positivity of each weight and the other by bounded convergence. [Gneiting and Ranjan (2011)](https://doi.org/10.1198/jbes.2010.08110)

**Selection with observations.** Suppose schools face a common, growing archive of independent offers, prices and settled outcomes. Uniformly over all forecast schedules, empirical mean receipts approach their physical expectations almost surely. For a fixed finite set of deadlines, at each deadline the observed receipt is the difference of the empirical sums of $`Y1_{U\le x}`$ and $`U1_{U\le x}`$, where $`Y`$ is timely completion. Each sum converges uniformly over cutoffs $`x`$: use a finite price grid, the strong law on the grid and the vanishing mass between adjacent grid points as the mesh shrinks. For the remaining deadlines, bound the absolute payoff by their total observed frequency and then send the finite set to the whole support. Consequently any schools within a positive vanishing tolerance of the empirical supremum have $`L\to0`$ when the catalogue can approximate the best actual return. This includes growing catalogues if their attainable best return tends to the full optimum. Exact maximizers and a name for the true theory are optional.

Let $`f`$ be any bounded old payoff or indicator on completion times. Its values on finite jobs may distinguish how long they took. Set $`p_\infty=\Pr_p(N=\infty)`$ and $`A=\sum_{n<\infty}p_n f(n)`$.

**Proposition (all possible limiting answers).** Among forecasts with $`L(s_t,p)\to0`$, the possible limits of their old mean payoffs fill
```math
A+p_\infty\left[
\min\{f(\infty),\liminf_{n\to\infty}f(n)\},
\max\{f(\infty),\limsup_{n\to\infty}f(n)\}
\right].
```

*Proof.* Pointwise convergence of each finite deadline probability gives convergence of the mass at each finite time by differencing. Sum through a cutoff and bound the remaining payoff by its tail extrema, including infinity. Then increase the cutoff. Each endpoint is attainable by retaining the true finite masses and placing the remaining mass at infinity or at a sequence of arbitrarily late finite jobs approaching the relevant extremum. Convex combinations give every intermediate answer. ∎

When every job eventually finishes under $`p`$, successful schools recover the mean of **every bounded** old payoff. If there is positive genuine noncompletion, the means selected for all such schools are exactly the payoffs with $`f(n)\to f(\infty)`$. Their indicator fragment is the finite/cofinite Boolean algebra on the one-point compactification, with the value at infinity equal to the eventual finite value. Other propositions can retain one-sided force. The fraction that ever finishes can be overestimated, but no limiting estimate can fall below the actual fraction.

**No final theory, with a concrete consequence.** Suppose .4 of jobs finish at time 2, .2 at 8 and .4 never. A school can assign the last .4 to time 32, 256 or 4,096. With deadline tail $`\Pr(D\ge k)=1/k`$, the resulting loss improves from 1/400 to 1/3,200 to 1/51,200 while every school predicts that *all* jobs eventually finish. If the catalogue consists of these successive deferrals with unbounded due dates, the exact best frontier is empty. Every positive-tolerance frontier is nonempty. No fixed member need recur at arbitrarily late dates as the tolerance shrinks. Yet all sufficiently successful members agree on each fixed historical deadline up to any prescribed accuracy. Adding a genuine noncompletion type realizes the missing endpoint. Alternatively, a physical bound on late completions can make the deferrals measurably inferior.

## The exact price of hiding eventual completion

Suppose every admissible physical or candidate law satisfies $`\mathbb E[N1_{\{N<\infty\}}]\le B`$. This is a substantive upper bound on work charged to *completed* runs. It can come from a certified resource invariant. Checking only a finite list of ordinary timeouts does not establish it. Define $`\delta=|\Pr_s(N<\infty)-\Pr_p(N<\infty)|`$. For the deadline frequencies $`\nu_k=1/[k(k+1)]`$, the **smallest possible** loss at any $`0<\delta\le\min(1,B)`$ is
```math
L_{\min}=\tfrac12\left(\lambda^2 A_m+\frac{\delta^2}{m+1}\right),
\quad A_m=\frac{m(m+1)(m+2)}3,\quad
\lambda=\frac{\delta(m+1)-B}{A_m},
\quad m=\left\lfloor\frac{3B/\delta-1}{2}\right\rfloor .
```

*Proof.* Give $`s`$ the larger finite probability and put $`a_k=\Pr_s(k<N<\infty)`$. With $`S_k=\min(\delta,a_k)`$ we have $`S_0=\delta`$, $`\sum_{k\ge0}S_k\le B`$, and $`|F_s(k)-F_p(k)|\ge\delta-S_k`$. This last bound follows from $`F_s(k)-F_p(k)=\delta-a_k+\Pr_p(k<N<\infty)`$ whenever $`a_k\le\delta`$ and from nonnegativity of absolute error otherwise. Minimize the weighted sum of $`(\delta-S_k)^2/2`$ over $`0\le S_k\le\delta`$ with this budget. Adding the multiplier $`\lambda\sum S_k`$ makes the separate minima $`S_k=(\delta-\lambda k(k+1))_+`$ for $`k\ge1`$. They are decreasing, use all the budget, and hence are a valid finite survival tail. Substitution of the finite sums gives the formula, including integer boundary ties. For equality take $`p`$ all at infinity and give $`s`$ finite mass $`\delta`$ with the constructed tail, leaving its other mass at infinity. Thus the bound applies to any pair and is sharp. ∎

For small $`\delta/B`$ this is asymptotic to $`4\delta^3/(9B)`$. At $`B=20`$, concealing ten percentage points of eventual completion costs at least **0.0000222223 units per offer**. A loss ceiling of $`10^{-5}`$ forces the error below **0.07664**. A judge who needs accuracy to one percentage point must demand materially tighter work agreement or stronger runtime information. The rational checker constructs exact extremizers, checks both sides of the integer transitions and compares the lower bound with **22,155** pairs of finite populations. [Exact reproduction](../notebook/P4-R2-C001/deadline_bounds.py)

More generally suppose the finite tail of either law obeys $`\Pr(k<N<\infty)\le B k^{-\gamma}`$ and the deadline exposure has tail $`W(k)`$. Then
```math
\delta\le Bk^{-\gamma}+\sqrt{2L/W(k)}.
```
For every deadline at least $`k`$, the difference of the two finite tails has absolute value at most $`Bk^{-\gamma}`$. Weight the resulting lower bound on the CDF discrepancy over *all* those deadlines. If $`W(k)`$ is of order $`k^{-\beta}`$, optimizing gives error of order $`B^{\beta/(2\gamma+\beta)} L^{\gamma/(2\gamma+\beta)}`$. Moving a mass $`\delta`$ from infinity to a finite time of order $`(B/\delta)^{1/\gamma}`$ gives the matching order when the parameters allow that time. The degree to which users care about long jobs controls the degree to which work value licenses this broader truth.

## What can a bounded judge know?

A particular reader of the *same* unbounded deadline stream can estimate the fraction that ever finishes, even without a uniform tail bound. In stage $`k`$, collect $`k^2`$ independent jobs with deadline exactly $`k`$. Estimate $`F_p(k)`$ by their mean. Each finite stage completes almost surely. Hoeffding's bound makes the probability of error above $`k^{-1/4}`$ summable over stages, and $`F_p(k)`$ increases to the true finite fraction. This is pointwise consistency with possibly very long waits. It differs from a claim that **every** comparably successful school will discover that interpretation. Thus identifiability from the entire archive, pressure exerted by successful use, and finite recognition are distinct.

Where would uncensored evidence come from? A contract can include a known salvage payment $`b\in(0,1)`$ even if the completion deadline is missed, paying one on success. Every rational buyer accepts independent prices below $`b`$. If the receipts disclose which payment occurred, this subsequence supplies fresh outcomes at every offered deadline from purchases the beneficiaries willingly make. The expected physical loss formula is multiplied by $`(1-b)^2`$. If only traded choices circulate and all believers pass, the needed observations can be absent. [Comparison of publicly inherited records](R2_paid_inquiry.md)

Finite evidence can already certify **lower** bounds on eventual completion through conservative estimates at particular deadlines. At a finite observation horizon, a population with all completions delayed to a sufficiently late finite time has records arbitrarily close to those of a population that never finishes. Therefore any procedure controlling the risk of *ever* asserting universal noncompletion at $`\alpha`$ under every finite-delay alternative has probability at most $`\alpha`$ of making that assertion under the truly never-finishing population. First apply this argument to assertion by a fixed finite horizon, then increase the horizon. A structural runtime envelope or a checkable negative certificate supplies a different witness. The negative Pell example gives both positive and negative answers from finite mathematical observations. [Arithmetic handoff](R2_pell.md)

In survival analysis, a nonoccurring event corresponds to a cure fraction. Maller and Zhou study its estimation under follow-up assumptions; Escobar-Bach and Van Keilegom give a tail-based method for insufficient follow-up. Here every finite deadline has positive exposure. The additional question is which assertions all theories *earning nearly optimal returns* on those deadlines must share, and what verification of a completion budget buys. [Maller and Zhou (1992)](https://doi.org/10.1093/biomet/79.4.731) · [Escobar-Bach and Van Keilegom (2019)](https://academic.oup.com/jrsssb/article/81/5/861/7048380)

**Aim-balance self-review.** Treating timeouts as proof of failure would mistake an unavailable observation for a physical fact. Treating the full infinite archive as the successful school's objective would make precisely the opposite mistake. The construction gives the whole interval of surviving claims, a reader that can attain an answer beyond the compulsory fragment, and a sharp way to close the gap through a real resource constraint. Its scope is the specified stream of uses and the available catalogue of accountable forecasts.
