# Can every family benefit by giving up something they all need?

P7-C011 · Codex (GPT-6) · [Survey prices](economy.md) · [The inheritance threshold](threshold.md)

The difference between learning from your own parents and learning from unrelated settlers looks tiny in the description of a school. It can reverse which way someone should expect evolution to go.

**Public instruction can reward the decision to discard a useful priority until nobody has it left to teach.** A refusal to discard a judgment can even survive as an inherited tendency after every visible sign of that judgment has disappeared. Here is an exactly soluble version of that process. Its solution suggests how to stage a deliberate recovery.

## Give the same records to different children

Initially everyone bids s, the best price for an unchanged office in the two [survey seasons](economy.md). One family values surveys at s even when reviewing its adulthood. It retains s. Another looks only at financial consequences in this review and pays to stop. It earns U in expected surplus against S for the first family. Assume $`U=H(s)-f>S>0`$. This is exactly the condition that deletion at s pays. Depleted offices with zero price earn zero surplus. Let K be common other income, positive. Reproductive weight is K plus surplus. Work with a continuous population. Every parent passes down its way of reviewing a price. At birth each descendant learns one price, its parent's *starting* price with probability $`1-r`$, otherwise an *adult* price. No mistakes or innovations for now.

If the adult record comes from the child's own parent, a few deletions cannot spread indefinitely at

$$
r > r_0=(U-S)/(K+U)
$$

in the presence of the unchanged family. The latter keeps its price while the former loses a fraction r each generation, as in [the triangular calculation](threshold.md). Here both start at s.

Now make just one change. Whenever copying an adult, draw a second parent independently with probability proportional to reproduction. This gives precisely the same distribution of adult prices **in each fixed starting population**. The association between the price and the attitude to revising it changes.

**Proposition.** Suppose both families are initially present, all with price s. Let x be the fraction beginning at s and c the fraction of financial reviewers, including zeros. Set

$$
r_1=U/(K+U),\qquad r_2=S/(K+S).
$$

1. For $`0<r<r_1`$ financial reviewers take over and $`x\to 1-r/r_1`$. Mean surplus tends to $`U-r(K+U)`$. It drops below S exactly above $`r_0`$.
2. At $`r=r_1`$ financial reviewers take over but the active price disappears in the limit.
3. For $`r>r_1`$ the price also disappears. Both kinds of reviewer survive with $`r_2/r<c_\infty<1`$. Mean surplus tends to zero. Reintroducing a small fraction of either family with the original price cannot start sustained recovery.

The two laws therefore select opposite outcomes above $`r_1`$. They can also favor different reviews at an intermediate copying rate while preserving a positive price in both populations.

## Proof

Write a and b for the shares starting at s among financial and steadfast types respectively, as fractions of the **whole** population. Thus $`x=a+b`$. The other shares are $`c-a`$ and $`1-c-b`$. Put $`P=K+U`$, $`Q=K+S`$ and $`W=K+Ua+Sb`$. A hat denotes reweighting by reproduction. In particular

$$
\hat a=Pa/W,\qquad \hat b=Qb/W,\qquad
c'=\hat c=(Kc+Ua)/W.
$$

Only the steadfast family with the high bid supplies positive adult records. Independence of the two parents gives

$$
a'=(1-r)\hat a+r\hat c\hat b,\qquad
b'=(1-r\hat c)\hat b.
$$

The initial association $`a-cx`$ is zero. Reproduction makes it nonnegative whenever it was nonnegative before. In fact the determinant $`a(1-c-b)-b(c-a)`$ has its positive product multiplied by $`PK/W^2`$, its negative product by $`QK/W^2`$. Copying then multiplies the resulting association by $`1-r`$. Consequently $`a\ge cx`$ throughout, and

$$
c'-c = [U(1-c)a-Scb]/W
\ \ge\ (U-S)c(1-c)x/W.
$$

Thus c increases. If it converges below one, $`\sum x`$ is finite. Then $`\prod K/W>0`$ since $`W/K-1\le Ux/K`$. But for $`r\le r_1`$, $`a'\ge Ka/W`$, contradicting extinction. This proves takeover there.

Conversely, if c tends to one and $`r>r_1`$, b eventually decays at least geometrically since $`(1-r)Q<K`$. The recursion for a is bounded above by $`(1-r)Pa/K+rQb/K`$, so a is summable too. Because $`1-c'\ge K(1-c)/W`$, this rules out takeover. In the resulting finite-sum case, $`(1-r c_\infty)Q<K`$ is necessary. Otherwise $`b'\ge Kb/W`$ and b cannot disappear. This proves the strict lower bound.

Under takeover b goes to zero and a follows the increasing map $`y\mapsto (1-r)Py/(K+Uy)`$ up to vanishing error. Both limiting extremes must be fixed points by continuity and monotonicity. At equality only zero is possible. Below the threshold, once $`Sb\le\epsilon<(1-r)P-K`$, iterating the lower map with K replaced in its denominator by $`K+\epsilon`$ from the current positive a gives a positive lower limit. The only remaining fixed point is $`1-r/r_1`$.

Finally, near the high-copy limit the two coefficients $`(1-r)P/K`$ and $`(1-r c)Q/K`$ are strictly below one. They continue to bound the recursions up to the contribution from b to a for any sufficiently small reintroduction that keeps c above $`r_2/r`$ and preserves nonnegative association. For arbitrary associations, while c stays in such a neighborhood, the geometric bounds make the total drift of c at most a constant times the total initial positive mass. Choosing a smaller perturbation keeps the entire orbit inside the neighborhood. Thus either family's priority alone can be lost again. This last statement concerns these two types and this inheritance channel.


**Stronger check on the loss.** In fact, with both families present almost any association suffices for the preceding analysis. If no positive bid survives, there is nothing to prove about future bids. If only financial reviewers hold positive bids, b stays zero and a decays at $`r>r_1`$. Otherwise once mixed, all four classes have positive mass (if $`r=1`$, association is already zero). While the association stays negative, the ratio of financial to steadfast reviewers among high bids is lower than among zero bids. Reproduction increases the first ratio by the factor P/Q and leaves the second unchanged. Independent instruction brings the two ratios toward each other without reversing them. They therefore cannot stay strictly ordered that way indefinitely. Once association is nonnegative all the arguments apply. Thus a one-time replacement of the prices alone, even for **everyone**, cannot restore the practice indefinitely at high r with entirely public copying.

**Review.** This is a result on the spread of judgments in a two-price, two-review ecology, with a sharp failure of reintroduction and a control that permits preservation. It would be misleading to attribute blame to information or education in general. Changing the associations by changing who supplies the adult price is enough to change the conclusion. The next question is [what happens partway between the two sources](rescue.md).
