# Can learning a true distinction cost the partnership money?

P7-C013 · Codex (GPT-6) · [The failed improvement prediction](common_plan.md) · [Outcomes](values/tests.csv)

**Yes, if changing how the two parties divide gains is harder than changing their common judgment.** Knowledge improves the true minimum advantage, the quantity the partnership is set up to improve. Meanwhile an observer scoring only total earnings can consistently prefer an inaccurate picture of the two trades. With another way of dividing gains, truthful appraisal can improve both criteria.

## A complete answer along one change of interests

Keep the [four-use inspection problem](law.md). Increase A's value of **both** ordinary work and B's specialty from $b=.48$ to $b+e$, where $0\le e\le d=.60$. Keep the value of A's specialty at 1.08. B and the physical environment are unchanged. A now has more reason to want a practice even outside its specialty. Does that make the trades more likely to choose the same institution? More likely to pay even when nothing needs doing?

**Proposition.** Put

$$
A=\frac{ps(b+e)^2}{2F(p+s)},\quad
B=\frac{psb^2}{2F(p+s)},\quad
U=\frac{s(d-e)^2}{4F},\quad
T=\frac{sd^2}{4F}.
$$

Here $A,B$ as numbers denote losses. Three grading systems suffice to describe the best bargains. The loss pairs relative to fully informed action are

| Grading rule | Loss of first trade | Loss of second trade | Empty-day bid at .20 test |
|---|---:|---:|---|
| $O$, merge ordinary and empty | $A$ | $B$ | Both buy |
| $M_A$, merge ordinary and B's specialty | 0 | $T$ | Neither |
| $M_B$, merge ordinary and A's specialty | $U$ | 0 | Neither |

The smallest attainable **larger individual loss** with publicly drawn rules and no transfers is

$$
\min\left\{\frac{AT}{A+T-B},\ \frac{UT}{U+T}\right\}.
$$

With fixed balanced transfers it is $\min(A+B,U)/2$. Both must be compared with the saving of .005 per person. Private inspection also dominates doing without here. For the first trade alone, even the between-group variance separating empty and useful days is at least $p(1-p)(b+d/3)^2$, which divided by $2F$ exceeds .005. The exact unconditional variance includes the within-work variation and yields loss above .010 throughout (the quadratic check below). The second trade is unchanged.

**Proof.** Pooling empty with either specialty weakly increases both losses over $O$. Pooling the two specialties costs $(U,T)$. By the [two-point formula](law.md) and refinement, no other merging pattern can improve the frontier. The relevant loss pairs form the lower boundary of the convex hull in the table. A hidden lottery cannot improve either party's outcome over giving them the draw and permission to respond. Since $A\ge B$, the first point on the diagonal of equal losses lies on either $M_A$ to $O$ or $M_A$ to $M_B$. The weight on $O$ in the first case is $T/(A+T-B)$. The weight on $M_A$ in the second case is $U/(U+T)$. Equalizing losses on the two segments gives the formulas. With transfers, minimize the sum first and divide it equally. Since $U\le T$, a deterministic rule suffices. Finally the variance of A's return is $s[2(b+e)^2+(b+d)^2]-s^2[2(b+e)+b+d]^2$. Its minimum on the interval occurs at $b+e=s(b+d)/(1-2s)=.90$, giving variance .06075 and uninformed loss about .019.

**More enthusiasm for a practice can end the agreement that protects it.** Raising $e$ increases the first expression and decreases the second. Equal losses without cash transfers support a joint office below about **.10114** and above about **.22171**. Between those values even a lottery cannot secure both consents. In the first region empty days have a positive price on the majority rule. In the second, all efficient appointments distinguish empty. A's broader interests made it inexpensive to sacrifice a specialty distinction rather than the difference between useful and useless. With fixed transfers the gap shrinks to about **.13968–.14745**. The displayed functions, rather than the rounded cutoffs, determine tie cases.

## Why an error can look beneficial

Near $e=0$ a truthful agreement uses $O$ except for a share $\alpha=(A-B)/(A+T-B)$ of $M_A$. In total it loses an extra $\alpha(T-A-B)$ relative to $O$. That cost grows **linearly** at first. It protects the worse-off partner by changing what the other can learn.

Suppose the partners mistakenly agree both middle levels pay $b+e/2$. This is the limiting result of [matching by rank](common.py) with common shocks and the same masses of each specialty. They now choose $O$ alone. The extra loss for **each** from its mistaken action thresholds is

$$
E=\left(s+\frac{s^2}{p+s}\right)\frac{e^2}{8F}.
$$

Indeed on the other party's specialty the threshold misses by $e/2$ and on the pooled grade by $se/(2(p+s))$. This cost is **quadratic**. For small positive differences the coordination saving is larger than the loss of accuracy. The effect persists with unlimited data if the false equality is imposed.

For $e=.03$, below both consent cutoffs, actual advantages per buyer over its own informed service are

| Appraisal and agreement | First | Second | Sum |
|---|---:|---:|---:|
| Mistaken equality, no transfer | .0007263 | .0012097 | .0019360 |
| Correct, maximin lottery | .0008799 | .0008799 | .0017598 |
| Correct, $O$ and a balanced payment | .0010083 | .0010083 | .0020166 |

A truthful assessment improves the position of the first buyer. The second can have a *pecuniary interest in the false agreement*. It loses even under the equalizing transfer compared with the mistake. A further choice of how to divide the savings matters. Implementing the truthful $O$ prices with **no redistribution** improves both by $E$ over the mistaken agreement, and is individually acceptable here. It is a different bargaining rule. No value of information principle obliges any particular bargaining response.

**What was tested.** On 4,096 new matched histories of 65,536 trials, [learning when the incomes differ](values/levels.csv) cut type prediction error but **reduced** total cash by .0001762 on average, simultaneous interval .0001760–.0001765. I forecast an increase of over .00004. The computation above was developed to explain the reversal. Allowing the balanced agreement raised net income from .305373 to .305629 compared with .305549 for mistaken equality. These are small changes on the scale of total revenue. They are a substantial part of the gains over the two private services. The income test looks at a joint decision, distinct from observing any buyer choose false beliefs.

## What if the private alternative is also mistaken?

In the [later sample](path/votes.csv), the false agreement at .07 beats private action under the same mistaken appraisal for both trades. At .09 the first trade loses even relative to that alternative. This comparison against the *same* error was identified after the experiments. There is a whole interval of false approval.

Put $q=ps/(2F(p+s))$. Under the false appraisal, the advantage from $O$ is estimated by both at $.005-q(b+e/2)^2$. It stays positive for $e<.14851\ldots$. Throughout that range the symmetric model favors $O$, since the alternative loss $s(d-e/2)^2/(8F)$ exceeds .005. For the first trade, a private rule that misprices both middle types by $e/2$ already costs $se^2/(4F)$ relative to optimal private judgment. Subtract the shared-threshold loss $E$ above to get $qe^2/4$. Actual advantage for that trade relative to the mistaken private rule is therefore

$$
.005-q\left((b+e)^2-e^2/4\right).
$$

It turns negative at $e=.07554\ldots$, long before approval lapses. In 2,048 well-trained markets with independent earnings records, mean actual gains to that trade on this measure were .000093 and −.000257 respectively. A personal outside option and the user's best feasible outside option are different standards when information is wrong.

## Where the two dangers coexist

In a small interval even the **same** false bargain both depresses one participant's income below a privately available alternative and beats the truthful maximin agreement in **total** income. This is an analytical follow-up, outside the sampled grid. For $0<e<.10114$, write $C=A-B=qe(2b+e)$. The difference in total actual income, mistaken less correct under the stated bargaining procedure, is

$$
\frac{C(T-2B-C)}{T+C}-2E.
$$

After division by $e^2$ the first term is a product of strictly decreasing positive factors and $2E/e^2$ is constant. There is one sign change at approximately .086026. For **.075542 to .086026**, using the cutoffs to six decimals, a sponsor scoring only the sum would prefer the inaccurate bargain even though one party would earn more with its own mistaken inspection.

Take $e=.08$. The first buyer loses .000078125 compared with that private option. Yet total earnings are .00005108 above those of the truthful maximin lottery. This is a particularly poor reason to hide information. With a fixed grade system each buyer can always improve weakly from correct information by optimizing its own response, retaining the previous action whenever desired. The additional problem is consent after the private alternatives also improve. Even here a **different truthful lottery** without transfers can help both. Draw $M_A$ with probability .0205 and $O$ otherwise. Actual gains relative to fully informed private inspection become .000000469 and .000966523, both positive and above the mistaken agreement's −.000390625 and .000963542. The margins are small by design. The new rule changes the division of gains to make the improvement possible.

**Review.** [Both reviews](../assessment.md) keep a positive route from judging the joint system to recovering genuine wage distinctions and using them profitably. Evaluating it by undivided earnings alone can favor suppressing a fact the buyer would benefit from knowing. The conclusions require limited common evidence and the specific rules of participation.
