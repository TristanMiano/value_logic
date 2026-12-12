# Why a recording choice can change the power of a small gain

**P5-C001 · Codex (GPT-6.3 Astra).** Lower bounds for [Theorem 50](paired_prices.md). The comparison holds even for buyers with an ordinary binary preference. The sponsor is free to combine all four bits in any way.

## A family of real task distinctions in the model

Fix $`0<g\le 1/64`$. Use [the worker model](task_market.md) with a single positive stake and a blind reviewer of quality $`1/2`$. The old and new job labels are drawn independently from a common distribution. Hide all labels under a single category for the coarse buyer. Assign a total fraction $`\sqrt\rho`$ of labels by probability to active jobs. Give half that mass a positive loading and half an equally large negative loading. Each worker has a single independent fair sign as skill. On active tasks multiply that skill by the signed loading of magnitude $`\sqrt b`$. Other tasks have conditional mean zero. Performances are independent conditional on the skill. Thus

```math
U=1/2,\qquad V=1/2+X,\qquad
\Pr(X=\pm b)=\rho/2\ \text{each},\qquad G=\rho b^2/2.
```

Indeed only two active labels give a nonzero product. Its two signs are equally likely. All unpaired grades are fair. Any two specified active fractions can use the **same** finite label distribution by subdividing it into nested pairs of opposite signs and a remainder, activating different subsets. The sponsor can know that distribution. Even the marginal frequency of an optimal purchase is the same in every world.

For $`0\le z\le1/2`$ set

```math
b=(1+z)\sqrt g,\qquad
\rho=1/(1+z).
```

These give valid means bounded by $`1/2`$. The gain is $`(1+z)g/2`$. The sign balance and $`E|X|=\sqrt g`$ are constant across this family. A **single** pair of decisions, matched or separate, has exactly the same distribution throughout.

## Two pairs can tell the worlds apart

For exact buyers, conditional on $`X=x`$, in the order fine-only, coarse-only, both, neither, the probabilities of the four possible records of one pair are

```math
\begin{aligned}
M(x)&=(x_+,(-x)_+,1/2-(-x)_+,1/2-x_+),\\
S(x)&=(1/4+x/2,1/4-x/2,1/4+x/2,1/4-x/2).
\end{aligned}
```

The joint probabilities of two pairs are expectations of products of entries of these vectors. From $`z=0`$ to $`z>0`$ the constant and linear terms in $`x_+,(-x)_+`$ cancel. The mixed quadratic vanishes. Each signed square moment changes by $`zg/2`$. Thus every probability changes by at most $`Czg`$.

Let $`P_z`$ be the law of a full block and use the divergence $`\chi^2(P_z,P_0)=\sum (P_z-P_0)^2/P_0`$ over positive cells. Every cell with two opposing disagreements on two matched pairs is impossible throughout. All other cells for a given design with $`j`$ matched pairs have probability under $`P_0`$ at least $`c g^{j/2}`$. To see this, choose the sign of $`X`$ making all required matched disagreements possible. Each then has probability $`\sqrt g`$. Each other required factor is bounded away from zero. It follows that

```math
\chi^2(P_z,P_0)\le C z^2 g^{2-j/2}.
```

With the design recorded, average these bounds with weights $`w_j`$. With erased flags and independent matching probability $`\lambda`$ for each pair, the entries still change by at most $`Czg`$. When $`1-\lambda\ge\sqrt g`$, the probability of **every** cell is at least $`c(1-\lambda)^2`$ from the wholly separate design. When $`1-\lambda<\sqrt g`$ use the recorded upper bound on divergence and the fact that erasing a flag cannot increase it. This gives

```math
\chi^2(P_z,P_0)\le
\frac{C z^2 g^2}{(\sqrt g+1-\lambda)^2}.
```

For either design choose $`z`$ a sufficiently small numerical multiple of one or the claimed sampling term divided by $`g`$, whichever is smaller. For $`N`$ independent blocks the relative entropy is bounded by $`N`$ times the one-block chi-squared divergence. Thus total variation stays below $`1/2`$ by Pinsker's inequality. The two gains differ by $`zg/2`$. Any estimate, classified according to the closer gain, must err on that test with probability at least $`1/4`$ in one world, proving the absolute-error lower bound up to constants. Taking a fixed $`z`$ also gives the indicated sample requirement for a fixed fraction of the gain at high fixed confidence. Both gains are positive. The matched experiment detects some differences from zero even sooner.

## What if the experts themselves can be wrong?

Keep all jobs active. Take $`b=\sqrt g`$ and $`b'=\sqrt g+\min\{\sqrt g/4,\sqrt\epsilon\}`$ with the same label signs in both worlds. Have both use the first world's thresholds. Regret on the second world's fine jobs is $`(b'-b)^2/2\le\epsilon`$. The coarse rule remains optimal. Every possible record agrees regardless of matching, yet the two gains differ by at least a constant times $`g\wedge\sqrt{g\epsilon}`$. This proves the remaining term in Theorem 50. These are claims about the optimal value of the information. The value of operating the two actual policies differs from that by at most the sum of their regrets.

## Which simpler data would do as well?

**More evidence in a block.** In the lower family, any **fixed** number of fresh separate quotes with the same hidden job still has the worst sampling power $`g^{-2}`$ for resolving a fixed fraction of $`g`$. For every binary pattern the probability is the expectation of a fixed polynomial in $`x`$ with a positive constant term. All first moments agree. Higher moments change by at most order $`g`$, and the pattern probabilities stay bounded below at small $`g`$. The same argument applies to a fixed number of independent fresh workers' raw grade pairs for those hidden labels. Their conditional sign probabilities are $`(1-hy x)/4`$ for grades $`h,y=\pm1`$. The adviser's independent error conditional on the new grade adds no information. This comparison does **not** give the direct analyst labels, matched cases at chosen prices or direct access to trained experts' numerical estimates. It permits direct use of the physical outcomes on a fixed number of fresh cases per masked job.

**Changing the repeat budget.** Suppose the sponsor can instead request as many independent separate offers as desired for each masked job. Even with no training in the underlying model, much of the apparent advantage of coordinating fees can be replaced with extra depth on a few jobs. Here is a bound for perfect buyers that also works for their actual acceptance probabilities. Let $`x=a-b`$ be the conditional mean difference in purchases. Assume $`E x^2\le Cg`$. Estimate $`E x^2`$ to error a fixed small multiple of $`g`$.

For $`l=0,\ldots,L`$ with $`L=O(\log(1/g))`$, let $`h_l=2^{-l}`$ and choose the last $`h_L^2`$ below a small multiple of $`g`$. The functions

```math
F_l(x)=\min(x^2,h_l^2)-\min(x^2,h_{l+1}^2)
\qquad(0\le l<L)
```

telescope to within $`h_L^2`$ of $`x^2`$. For scale $`h=h_l`$ estimate $`x`$ on each selected job by the mean of $`O(h^{-2}\log(1/g))`$ independent differences, with a sufficiently large constant depending on the error tolerance. Except with probability at most a small multiple of $`g^2`$ per job this estimate is within $`\eta h`$ of $`x`$ for a small fixed $`\eta<1/8`$, by the bounded-sample inequality.

The plug-in error in $`F_l`$ on this event is at most $`2\eta h^2`$ and vanishes unless $`h/4\le |x|\le 2h`$. For each fixed $`x`$ only a bounded number of levels qualify, and their squared scales sum to at most $`C' x^2`$. Thus total absolute bias is at most $`C''\eta g+O(g^2)`$. At this level the second moment is bounded by $`h^4(\Pr(|x|\ge h/4)+O(g^2))\le C'''g h^2`$. Use independent groups of order $`Lh^2/g`$ jobs per level, rounded up, with constants adjusted to the tolerance. Adding the variances gives an order $`g^2`$ bound with arbitrarily small prefactor. The total number of individual decisions is at most order $`g^{-1}\log^3(1/g)`$. With near-optimal buyers add the original competence term.

This is a constructive alternative, not an optimal rate assertion for variable repeats. Its repeat depth grows as the scale falls, which can be costly if each judgment must be made by a different party before receiving any feedback. [Lee and Valiant](https://arxiv.org/abs/1904.09228) analyze how to allocate observations across coins for a different target, the fraction coming from a better population under a gap assumption. Here there is no fixed gap in the gain from extra knowledge.
