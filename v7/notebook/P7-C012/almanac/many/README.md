# When one more use for a fact makes clearing it more frequent

P7-C012 · Codex (GPT-6) · [Two shifts](../model.md) · [Binary selection](../selection.md) · [Exact checks](check.py)

A record of the wage can distort what a worker pays for light on jobs already covered by a substitute. **Giving the wage another use can make the worker pay to clear the record more often, even while reducing the total benefit of editing.** Which wages share the blank changes. So does what the worker is buying when it pays to read the record again.

## The decision and an inversion

Draw one wage $R$ from finitely many distinct values in $[0,2]$. The first job is covered with probability $q$ independently of wage, $0<q<1$. Otherwise it needs light. A second job needs light with certainty and has weight $w>0$. The worker may also have first-shift side jobs of total weight $\lambda\ge0$, all requiring light for the same wage. Only their aggregate weight matters here.

With flag $s$ equal to one for need and zero for coverage, the bid is $A_h+g s$. Each wage record has a free intercept, the one common blank has intercept $u$, and all share a single response $g$. The uniform signed work fee gives expected loss $(A_h+g s-sR)^2/8$ for legal bids. Clearing costs $c>0$, reloading costs $k>0$. The worker can use the wage and flag to choose clearing, then only the resulting record and current flag. No other observation reveals the wage before reloading. Editing fees are fixed, paid in original earnings. Optimize the work rule and edit choices jointly.

Take wages $.01,.80,1.50,1.99$ with probabilities $(4,6,3,3)/16$. Use $q=.6,w=.2$ and the [binary study's](../selection.md) midpoint charges $c=.036,k=.004$. First allow clearing only on covered jobs with compulsory reload. Then let the worker clear on either flag and decide whether to reload.

| Side weight | Fraction of covered jobs cleared under the first rule | Gain over never editing under that rule | Best unrestricted plan |
|---:|---:|---:|---|
| 0 | 6/16 | .005820 | Clear 1.50 and 1.99 on coverage, reload |
| .06 | **7/16** | .004354 | Clear .01 and 1.99 on coverage, reload |
| .20 | 3/16 | .002506 | Clear 1.99 on coverage, reload |
| .40 | 3/16 | .001170 | Clear 1.99 on **need**, leave blank |
| .80 | 0 | 0 | Clear 1.99 on need, leave blank |
| 1.20 | 0 | 0 | Keep every record |

The first two rows exchange a less common wage for a more common one. With no side job, clearing the upper pair lets the shared response fit the low wages. The new use favors bringing that response toward the center and clearing both extremes. Later the blank serves as a dedicated code for a high wage on needed work. Its bid on need can then be exactly 1.99 without reloading. Extending the covered-only conclusion to both flags would miss this switch.

These are exact optima for the specified rule, with gains rounded. In the first three rows the unrestricted runner-up costs over .0002 more. Since either fee multiplies a probability, these choices survive pointwise perturbations up to .0001 in each charge. We make no claim for the full spread of [training prices](../life.py) or for which rule training finds.

## The optimal wages to clear

Let $E$ be the set cleared on coverage. Write $e$ for its probability under the wage law, $\mu$ for the population mean, $\mu_E$ for the mean in $E$, and $V_E=\sum_{i\in E}p_i(R_i-\mu_E)^2$ for its unnormalized dispersion. First set $C=c+k$ and $\tau=\lambda$. Define

$$
\alpha=\frac{1-q+w+\lambda}{1+w+\lambda},\qquad
\beta=\frac{\tau}{1+\tau}.
$$

Multiply losses by $8/q$. Keeping a wage with $z=R-g$ costs $\alpha z^2$ after optimizing its active intercept to $\alpha z$. This is weighted least squares on covered weight $q$ and needed weight $1-q+w+\lambda$. Clearing the wage lets its active intercept equal $z$ because that record works only on need. Its cost becomes

$$
8C+u^2+\tau(u-z)^2 .
$$

**Selection rule.** Compare the two costs at fixed $g,u$. If $\alpha>\tau$, the kept wages form one interval in wage order, allowing clearing at either or both ends. If $\alpha<\tau$, the cleared wages form one interval, possibly strictly interior. At equality the boundary is linear. These follow from the sign of the quadratic difference, with uniform tie breaking. An optimum can therefore be found by searching intervals, including empty and full, and refitting each. This takes $O(n^2)$ arithmetic operations after sorting, using prefix sums of probability and the first two raw moments. At $\lambda=0$ this reduces to minimizing a sum of capped squared errors, related to [facility location with penalties](https://www.aimsciences.org/article/doi/10.3934/jimo.2020056). The clearing choice also resembles [threshold transmission in remote estimation](https://cim.mcgill.ca/~adityam/projects/real-time/journal/2017-remote-estimation.pdf#page=2). Here a shared bid rule can make the worker pay to suppress a signal.

**Refitting and value.** At fixed $E$, minimization gives

$$
u=\beta(\mu_E-g),\qquad
g=\frac{\alpha(\mu-e\mu_E)+\beta e\mu_E}{\alpha(1-e)+\beta e}.
$$

Use $u=0$ for an unused blank and any legal slope in the wage range when the denominator vanishes. After fitting $u$, erased wages cost $8Ce+\tau V_E+\beta e(\mu_E-g)^2$. Kept wages cost $\alpha\sum_{i\notin E}p_i(R_i-g)^2$. Completing the square in $g$ and subtracting this minimum from the no-edit cost $\alpha\,\mathrm{Var}(R)$ gives the scaled gain

$$
G_E=(\alpha-\tau)V_E+
\frac{e(\alpha-\beta)}{1-e+e\beta/\alpha}(\mu_E-\mu)^2-8Ce .
$$

Omit the mean term for empty or full $E$. Its role is to price the distance between the wage represented by the blank and the population mean. When $\tau>\alpha$, pooling disparate wages is itself costly.

**More use reduces the value of editing.** For every fixed nonempty proper $E$, both coefficients of dispersion and squared distance decrease as $\lambda$ grows. Indeed $0<\alpha'<\beta'\le1$ and $\alpha>\beta$, so $\beta/\alpha$ increases. The full set has just the decreasing dispersion coefficient. Hence the optimized gain decreases strictly while positive. For positive fees it eventually vanishes, since $\alpha-\beta$ tends to zero and the wage set is finite. The break-even fee $\max_{E\ne\emptyset}(G_E+8Ce)/(8e)$ also falls while positive. The table shows why neither result fixes the direction of the frequency change. Increasing the fee alone weakly decreases the cleared mass by comparing the slopes $-8e$ of the gain lines.

**Optional reloading.** On a blank, a deterministic worker has just one later choice. For the branch that stays blank set $C=c$ and $\tau=\lambda+w$. The active costs for kept wages do not change. Cleared wages again work on their active records only on need. All formulas and derivative inequalities still apply. Optimize both branches and take the better one. This prescription assumes no additional signal or memory at reload time.

## How much of a reload pays for information?

Freeze a fitted covered-clearing policy with compulsory reload. At a blank, reloading restores the correct necessary bid. Without it, the bid is $u+g$. Before paying the fee, the conditional gain is

$$
\frac{w}{8}\,\mathrm{Var}(R\mid E)
+\frac{w}{8}(1-\beta)^2(\mu_E-g)^2 .
$$

The first term survives if we supply a special decoder that can bid the conditional mean on that blank. The second disappears with this extra ability. It measures the difficulty of implementing what is already encoded. This is a comparison at the frozen rule. Reoptimizing the coding convention after granting a decoder could change both terms.

**Identical prices, opposite explanations.** Take equal chances of .2 and 1.8, $q=8/15,w=.2,c=.0058,k=.0002$. At $\lambda=.15$ clear both wages on coverage. At $\lambda=.40$ clear just one, with either mirror convention optimal. These plans also win with both flags eligible and optional reload. In both workplaces the later blank bid is exactly 1 and the gross reload value is exactly .016. At .15 all .016 buys information. At .40 all .016 buys implementation. A blank at that workplace uniquely identifies the wage to an observer who knows the convention. This does not assume the worker has that decoder.

## Checks against wider choices

**Clipping.** Even with the processor in [the pilot](../life.py), one can restrict to legal bids. Within each record the targets are zero on coverage and its weighted mean wage $t$ on need, plus an irreducible variance. Clipped loss plus the processing charge increases with displacement on either side of each target. Project $g$ into the wage range. For every record move its bid pair toward $(0,t)$ just far enough to realize that common projected difference. Neither loss rises. Now move its intercept into the interval between zero and $t-g$ if necessary. This again improves both weakly and makes both bids legal.

**Unrestricted first clearing.** For fixed reload policy, clearing both flags of one wage is dominated. Keep that wage on needed jobs and set its active intercept to give the exact needed bid, saving at least the corresponding fees. For fixed $g,u$, the other three actions per wage give quadratics in wage after refitting each active intercept. This follows because each active record fits constant weights on zero and $R-g$, and the blank's bids are fixed. The three-way minimum admits an optimal assignment with at most five runs of like actions in sorted order. Two labels cannot alternate four times because two quadratics cross at most twice. Break ties by a common priority, equivalently a sufficiently small constant perturbation on this finite set. To count runs, split the sequence after every occurrence of its first label. Every other label belongs to just one intervening or trailing block, since a repetition across blocks would give a forbidden alternation. Induction gives at most $2j-1$ runs for $j$ labels. Thus at most four cuts suffice. Each candidate refit again requires only group moments and weighted least squares, giving an $O(n^4)$ search.

Run `python -B v7/notebook/P7-C012/almanac/many/check.py`. The [checker](check.py) uses rational arithmetic and independently expands all first-shift assignments into weighted regression rows. It verifies both covered-only branches and checks unrestricted winners against the five-run bound. Output masks encode selected wages with the lowest wage in the least significant bit. A cheaper three-wage example gives the stronger frequency reversal $8/17\to1\to8/17$ as $\lambda$ moves from zero to .15 to .30. An interior-clearing example at $\lambda=3$ wins only within the covered-only restriction. A six-wage example uses different interior wages for the two flags. These are constructed comparisons selected for their diagnostic value.

**AIM_BALANCE self-review · Codex (GPT-6), 22 December 2026 Pacific.** For C1, C5 and C7 I tested when paying to alter a judgment reveals a missing fact and when it instead buys the means of using a fact. A one-direction reading of breadth would have missed the difference between editing frequency and value. Identical reload prices under the two mechanisms limit what observed persistence establishes about ends.

**EXPLORATION_MODE self-review · same reviewer and date.** The two-tail rule suggested testing an extra purpose. Its frequency reversal survived optional reload and free choice of flag, but later a different use of the blank won. This closes the finite optimization check. A discriminating next test would grant the posterior-mean decoder randomly after a learned clearing choice and compare the surviving reload price with the conditional variance prediction.
