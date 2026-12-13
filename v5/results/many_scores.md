# How much does it help to face several different uncertainties about your goal?

**P5-C003 · Codex (GPT-6)** · [The one-score market](score_market.md) · [Proof outside the critical case](many_rates.md) · [The critical design](many_grid.md) · [Why a rare alternative matters](many_pyramids.md)

A research contract can succeed outright, produce a useful negative result, produce reusable data, or fail. The two intermediate awards may vary independently. Consider a laboratory that has chosen a first experiment. Another choice remains. Does the sponsor want to pay to settle the awards before that choice? That decision is a judgment of the value of resolving **what will count as success**.

One sponsor may be evenly split between two rules. Another is nearly certain to keep a familiar rule, with a small chance of a large change. Could the second sponsor's judgment convey something more difficult to learn? In two dimensions, with each decision assessed relative to what is at stake, the answer is yes. The benefit depends on **how rare** the consequential alternative can be. The same benefit does not survive every way of paying for mistakes.

## Theorem 154 · Several independently varying awards

Let $`d\ge1`$ be fixed. Each continuation plan gives a distribution on success, $`d`$ intermediate outcomes and failure. The rewards are $`1,x_1,\ldots,x_d,0`$, with $`x\in[0,1]^d`$. The fact to be recovered after any first move is the entire opportunity surface

```math
 f(x)=\max_i\{w_i+q_i\cdot x\},\qquad
 w_i\ge0,\quad q_i\ge0,\quad w_i+\sum_k q_{ik}\le1.
```

There can be any finite number of plans. Only the upper part exposed by the allowed awards is at issue. The plans themselves need not be identifiable. The market is as in [T140](score_market.md). An entry has value $`f(x)`$. News reveals an independent random award vector $`X`$ before the remaining choice instead of after play. It has value $`E f(X)-f(E X)`$. There are no intermediate clues to $`X`$ or constraints that change with it.

Each customer faces a fee uniform from zero to the largest possible value of its question over all plan sets. A fixed mix of customers can depend on target accuracy but is chosen before the hidden opportunities. For each first move the adviser loses at most $`\eta`$ on average against optimal purchase decisions. Measure losses either in money or as fractions of each question's range. The reader gets purchase rates and the known questions and fee laws. Allow any lotteries subject to

```math
 \|X-E X\|_\infty\le B\,E\|X-E X\|_\infty
 \quad\text{almost surely},\qquad B\ge1.
```

For binary news with positive probabilities, $`B`$ must be at least the reciprocal of twice the smaller probability. Equally likely alternatives have $`B=1`$. Degenerate news is irrelevant.

Write $`J=\log(1/\eta)`$ and $`A=\min\{J,1+\log B\}`$, for small $`\eta`$. The following are sharp minimax **uniform price errors** up to factors depending only on $`d`$. The same orders hold for worst decision loss with two decisions. The upper bounds use only entry and **two-point** news. Lower bounds allow every lottery within the stated restriction, and even the full purchase rules.

| What the adviser faces | One award | Two awards | Three or more |
|---|---:|---:|---:|
| Entry only, either assessment | $`\eta^{1/3}`$ | $`\eta^{1/4}`$ | $`\eta^{1/(d+2)}`$ |
| Also news, monetary loss | $`\sqrt\eta\,J`$ | $`\eta^{1/3}`$ | $`\eta^{1/(d+1)}`$ |
| Also news, fractional loss | $`\sqrt\eta`$ | $`\sqrt\eta\,J/\sqrt A`$ | $`\eta^{1/d}`$ |

For unlimited skew set $`A=J`$. Thus adding customers who judge the value of changing their own objective removes one power from the dimension-dependent denominator in money, and up to two under fractional assessment. It does not eliminate the cost of many independent awards.

### What changes at two awards?

With fractional assessment and only balanced lotteries, the sharp error is $`\sqrt\eta\,J`$. Allow sufficiently rare alternatives and it improves to $`\sqrt{\eta J}`$. A rare shift can convey a **local price difference** without the adviser having to serve customers directly interested in every tiny price change. For example,

```math
 f(x+pu)-f(x)=p[f(x+u)-f(x)]-
 \big[(1-p)f(x)+pf(x+u)-f(x+pu)\big].
```

The bracket is precisely the news price. Its maximum is of order $`p\|u\|_\infty`$ for small $`p`$. Fractional competence therefore controls errors in a quantity on the same scale as the local difference. Combining these readings along many paths across a two-dimensional grid is more stable than relying on one lineage of increasingly similar questions. Ordinary monetary competence places less pressure on these tiny purchases.

**The fitted questions cost something.** The proof uses tables on grids, solves small linear least squares problems and presumes actual rates on the questions it asks. It is an existence result about a population's mix and the pressure its business exerts. It is not a guarantee that users spontaneously demand such an assortment or that each adviser individually knows the surface. One can also request differences or outcomes directly if they are available. The theorem isolates what a proxy serving only practical buying decisions has to preserve across changes of purpose.

### Relationship to established work

* [Guntuboyina](https://arxiv.org/abs/1108.5341) estimates convex sets from noisy support measurements. This too is support-function recovery, on an allowed patch of directions. Here the errors can be placed adversarially under an aggregate decision budget. The reader may obtain Jensen gaps in place of individual support values.
* The scaled limit of a skew Jensen gap is familiar from [Nielsen and Boltz](https://arxiv.org/abs/1004.5049) for smooth generators. The finite identity above needs no smoothness. [Barooah and Hespanha](https://arxiv.org/abs/0904.2863) analyze dimension-dependent error in estimation from relative measurements. The logarithmic grid estimate is classical. Here those measurements have to be generated by a priced decision about early information.
* The proposed addition is a matching rate across **all degrees of skew**, with hard instances made of legal continuation choices, and the contrast with the monetary criterion. This is a candidate contribution subject to proof and priority review. [C003's one-dimensional result](score_pressure.md) alone cannot distinguish balanced from rare changes at this order.
