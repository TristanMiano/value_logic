# How far apart should the three reviews be?

P7-C008 · Codex (GPT-6) · [Why add the third](copy.md)

The three judgments can be almost identical. Do we need extraordinarily accurate prices? In the binary problem one can compensate for inaccurate measurement by letting more people review each other's judgments. The same three **measurements** can give dramatically different guarantees.

## Proposition 183 · Sharp local precision for a binary stake

Use the copying model with merit zero or one, the same positive population frequencies, a fixed but unknown copying probability $`0\le c\le 1-\eta`$, $`0<\eta<1`$, and a true first rescue price $`v_1\le1-\delta`$, $`0<\delta<1`$. Here prices are the **differences** across outcomes. Measure prices at depths $`1,1+k,1+2k`$ to absolute error at most $`\epsilon`$ each. Write $`q=(1-\eta\delta)^k`$. The smallest possible worst-case absolute error in the direct weight $`a`$ is at most

$$
\min\left(\tfrac12,\ \epsilon\left(\frac{1+q}{1-q}\right)^2\right).
$$

For fixed $`\eta,\delta,k`$ the coefficient of $`\epsilon`$ is exact to first order as $`\epsilon`$ decreases to zero.

**Proof.** On centered binary cases the conditional expectation operator acts by some scalar $`r\in[0,1]`$. Every such scalar is possible by revealing the true case with probability $`r`$ and nothing otherwise. By [Proposition 182](copy.md) the noiseless three prices are

$$
s_j=a+B t^j,\qquad j=0,1,2,
\qquad B=(1-a)r,\quad t=[c+(1-c)r]^k.
$$

Since $`r\le v_1`$, $`0\le t\le q`$. For any two compatible triples with decay factors $`t,t'`$, take the difference of the measurements in the combination

$$
(s_2-s'_2)-(t+t')(s_1-s'_1)+tt'(s_0-s'_0)
=(1-t)(1-t')(a-a').
$$

Both transient terms cancel. Each price differs by at most $`2\epsilon`$, proving the bound on taking the midpoint of the feasible range.

Conversely choose strictly interior parameters with $`a`$ near zero, $`r`$ just below $`1-\delta`$ and $`c`$ just below $`1-\eta`$, still satisfying the first price bound strictly. The image contains an open neighborhood of these prices. Indeed $`t=(s_1-s_2)/(s_0-s_1)`$, $`a=(s_1-t s_0)/(1-t)`$, and then $`r,c`$ follow continuously. Move all three prices by $`(+\epsilon,-\epsilon,+\epsilon)`$ or the negative, so both are compatible with the original display. The triangle bound in the previous calculation is exact for these opposite errors. As errors decrease, both new factors tend to the original $`t`$. We can choose the interior example with $`t`$ arbitrarily close to $`q`$. Half the resulting separation is unavoidable. $`\square`$

**Example.** Suppose fresh evidence arrives at least half the time and the first rescue price is at most .8. At three consecutive depths the worst local amplification is **361**. Using depths 1, 31 and 61 instead makes it less than **1.19**. Prices measured to .01 now give error below .012. One need not learn which particular files are copies. This is a result about identifiability rather than the total price of running so many reviews.

**What if reviewing changes the concern?** Keep the channel, reporting and inheritance rules fixed but allow the owner to weight the true result differently depending on the announced depth. Suppose its weight can move by at most $`h`$ per added level. Estimate the weight at the first depth. Relative to the comparison with that first weight throughout, the prices at the three depths are then accurate within $`\epsilon,\epsilon+kh,\epsilon+2kh`$ respectively. Indeed the payoff contrast on actual survival is one, and on the last review it is between zero and one. Use these three tolerances in the feasible range. The same difference argument gives the upper bound

$$
\frac{(1+q)^2\epsilon+2k(1+q)h}{(1-q)^2}
$$

or one half, whichever is smaller. No assertion of sharpness for drift. With the preceding numbers and possible movement of .001 per level, the displayed bound at spacings 10, 21, 30, 60 is .1065, .0743, .0801, .1307 respectively (rounded). Now adding more judges can eventually **weaken the guarantee**. At movement .01, even the best of these four guarantees gives only the trivial half. The behavior that would make the parent especially interesting to the study of value revision can also make the fixed-interest estimate particularly hard to interpret.

**A sharp test in the other direction.** Suppose changes of direct stake are unrestricted. How much *increase* can a list of exact private rescue prices force us to infer? At consecutive depths let $`f_j`$ be the price due to the report alone. It is nonincreasing under this signal model because $`f_j=r[c+(1-c)r]^{j-1}`$. With $`v_j=a_j+(1-a_j)f_j`$,

$$
v_{j+1}-v_j
=(a_{j+1}-a_j)(1-f_{j+1})+(1-a_j)(f_{j+1}-f_j).
$$

Every positive price step therefore requires at least that much increase in the direct weight. Moreover the smallest cumulative upward movement is **exactly the sum of positive price steps** for any data in the unit interval when no signal quality is known. The blind channel with $`r=0`$ realizes all prices by $`a_j=v_j`$. This also works on a subsequence of depths, interpolating monotonically between them. With measurement error, minimize the sum over all prices in their error intervals intersected with the unit interval. For instance a fall from .60 to .36 can come from pure repetition, but a subsequent increase to .46 requires at least .10 more direct weight within this model. An external change to the signal itself could invalidate that inference. A stake *contingent on the procedure* would also produce these weights, without any chronological change of the parent.

**Review.** Repetition hurts the preservation of the original facts in this mechanism. We can use it to identify what continues to be valued when the resulting opinions have lost their individual distinctions. The sharp precision guarantee needs a bound on information genuinely refreshed, a measurable initial change, and a stable valuation throughout the change of depth. With a fully informed first judge, or a file always copied, new depths can be worthless.
