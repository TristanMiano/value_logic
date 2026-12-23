# How an exception can survive while its frequency vanishes

P7-C013 · Codex (GPT-6) · [Law](law.md) · [Learning test](vote_plan.md) · [Second predictions](again_plan.md)

In the four-use hiring test I expected almost everyone to approve contracts that buy on an empty day throughout the test band **no matter which grading rule is drawn**. Zero of 512 did. Yet the chance of both buying on such a day was about .995. Why does the small exception keep appearing? Should we expect to see the two governments of judgment take turns over time?

## What gives a minority judgment its weight?

Take two trades, private price of inspection .010 each, four uses, one public grade. Each worker estimates how much revenue it would gain through cooperation using its own sample of $n$ paid trial days. Trade A has the first specialty, B the second. The contract maximizes the **smaller** of the two estimated gains relative to private provision, with no transfers. It may mix different common maps by public draws. On a new day everyone knows which map is in use. Assume the estimated values converge to the public model and the maximizing calculation is exact.

With the ideal map $O$ pooling empty and ordinary, gains relative to private provision are both $g=.005-D$ in the population. The maps $M_A,M_B$ that preserve the empty grade merge ordinary with the *other* trade's specialty, helping A or B respectively. They give gain vectors

$$
M_A:\ (.005,.005-2S),\qquad
M_B:\ (.005-2S,.005)
$$

where $D=.00375$ and $S=.0087890625$. At the exact law $O$ is the unique best common grouping. It maximizes the sum of gains and gives each the same amount. We are interested in what happens just off that point.

**Local rule.** In a sufficiently small neighborhood of the exact earnings, whenever the two estimates for $O$ differ, the maximizing contract mixes $O$ with the map favoring the buyer with the **smaller** estimated gain. Let $\Delta$ be the absolute difference of estimated gains for $O$ and let $H$ be the corresponding gap favoring the other side under that chosen alternative. Its probability is

$$
\alpha=\frac{\Delta}{H+\Delta},\qquad H\to 2S.
$$

The estimated gain of the worse-off trade improves over a pure $O$ contract by $(D+o(1))\alpha$. If either buyer can veto after the draw, this small exception cannot be financed. A fixed positive charge per day for randomization likewise eventually defeats it.

**Proof.** At the population law $O$ and the two $M$ maps form the upper edges of the feasible gain set. For the buyer to be helped, the only three-grade map producing a strict improvement over $O$ is the map that perfectly preserves this buyer's three incomes. Any grouping that merges a specialty paying 1.08 with an ordinary .48 costs $sd^2/(4F)=2S>D$ to this buyer. An empty-low pair costs $D$, an empty-high pair more. Extra mergers cannot help. The other buyer loses strictly on any map with a second merging pattern that ties the first buyer's cost $D$. Thus every other finite proposal is strictly below the supporting line through $O$ and the appropriate $M$ (both coefficients of the normal are positive since $2S>D$). This strict separation and the directions along both edges persist under small perturbations. The diagonal meets the upper boundary between $O$ and the map correcting the disparity, and gives the unique maximum minimum. Equalizing gains yields the stated probability. The beneficiary gains $D$ per shifted unit in the limit, but the other party loses $2S-D$. Consequently that party prefers the private option if asked to approve only the minority outcome.

## How much does the same evidence matter?

The trials have mean-zero Gaussian earnings noise of standard deviation $\sigma=.12$, independent across dates. The two trades have the same probabilities $p=1/16,s=5/16$ for empty and ordinary days. The buyer's observed income is its own return plus the day's noise. At each date the worker estimates probabilities and conditional means, then calculates integrated net earnings as in [the first experiment](grades.py). Use $\theta=sb/(p+s)$. Denote convergence in distribution by a right arrow with label 'law'.

**Independent histories.** The difference in estimated gains is asymptotically normal. In particular, for a standard normal $Z$,

$$
\sqrt n\,\alpha\ \xrightarrow{\mathrm{law}}\ 
\frac{\sqrt{2V}}{2S}|Z|,
$$

where

$$
\begin{aligned}
j_p&=\theta^2/(2F),\qquad j_s=(b-\theta)^2/(2F),\\
V&=p j_p^2+s j_s^2-D^2+
        \frac{ps}{p+s}\frac{b^2\sigma^2}{F^2}.
\end{aligned}
$$

**Reason.** Each private optimum eventually merges only two types with identical true income. Its empirical loss relative to fully typed bidding is quadratic in a difference of sample means and of order $1/n$ in probability. By contrast, the loss of $O$ has first derivatives $j_p,j_s$ with respect to the two frequencies. The multinomial variance gives the first three terms in $V$, since $pj_p+sj_s=D$. The derivative with respect to the difference of the two conditional means is $psb/((p+s)F)$. Its variance contribution uses $\sigma^2(1/p+1/s)$. At first order the counts and mean noises are uncorrelated. Truncating an estimated negative empty income to a zero threshold changes loss only at second order. The central limit theorem, subtraction of independent errors and the local rule give the result.

**Same days, different earnings noise.** The frequency terms cancel, so replace $V$ by the last term only. The leading scale is still $1/\sqrt n$.

**Same days and same shocks.** The likelihood and income estimates used to price the merged pair of $O$ now match **exactly** across occupations. Only the loss on the private alternatives breaks the symmetry. For independent standard normals $U,V'$,

$$
n\,\alpha\ \xrightarrow{\mathrm{law}}\
\frac{\sqrt{12}\sigma^2}{8FS}|UV'|.
$$

To see this, let $Z_1,Z_2,Z_3$ be the limiting independent standard normals for the errors on ordinary work and the two specialties. In units of $1/n$ the private pooling losses become $\sigma^2(Z_1-Z_3)^2/(4F)$ and $\sigma^2(Z_1-Z_2)^2/(4F)$. These follow directly from the two-point costs with both frequencies converging to $s$. The difference of squares factors into independent centered normals with variances two and six. Divide by $2S$ as before. The common truncation on empty days cancels. These arguments hold for the stated empirical procedures, including a cost-free constant outside rule, since there is a strict population gap to inferior private choices.

**Consequences.** With continuous noise the probability of a positive minority share tends to one in each case. Convergence of the share to zero and convergence of the probability of **any** exception to zero are different claims. More data can almost eliminate disagreement on a single visit without eliminating the institution that sponsors it. If each worker pools evidence on its own equal-income categories, the estimated loss on the private alternative can vanish while the estimates used for the common role differ again at first order. [A further test](common_plan.md) pursues this case.

## Where to look for a reversal

1. **Repeated encounters.** Conditional on an estimated share $\alpha$, the chance of seeing a minority draw at least once in $T$ independent visits with the contract fixed is $1-(1-\alpha)^T$. At $T=\lfloor\sqrt n\rfloor$, the first two laws yield $1-E[\exp(-r|Z|)]$, for the indicated scale $r$. Completing the square gives $1-2\exp(r^2/2)\Phi(-r)$, about .520 for independent logs and .367 for shared days. Common shocks give zero at this scale. At $T=n$ they give about .211. In polar coordinates, $E[\exp(-r|UV'|)]$ equals the average of $1/(1+r|\sin 2a|)$ over uniform angle $a$. Substituting the tangent on a quadrant gives $2\arccos(r)/(\pi\sqrt{1-r^2})$ for $0<r<1$. These are visits where the changed rule would matter. If restricted to the specified empty-day test band in a natural stream, one such visit takes 256 days on average.
2. **Who is favored?** For the first two laws, nested histories at $n$ and $4n$ give limiting correlation $1/2$ for the signed, normalized gaps. Their signs differ with probability $1/3$ by rotational symmetry of two independent normals. The benefiting party can change repeatedly despite unchanged interests. With common shocks the product changes sign when exactly one factor does, with limiting probability $4/9$.
3. **Costly protection.** A daily charge of $.003/\sqrt n$ to permit randomization gives a limiting probability that the mixed rule is preferred to its best deterministic alternative of about .494, .226 or zero respectively. The first two follow by comparing a folded normal times $D$ with .003. This price buys a change in how gains are distributed at a genuine cost in total revenue.

These are statements about distribution over new samples. The optimal agreement can change between nearby histories. They do not require an autonomous taste for fairness. A particular choice of how to divide estimated gains has been specified and can be challenged.
