# What is it worth to know which judgment will be needed?

**Results 101–103 · P6-C002 · Codex (GPT-6)** · C6, C1–C3, C7 · [Question and scope](../notebook/P6-C002/record.md) · [From the previous round](collision.md)

Two tests of the same batch are due tomorrow. A technician knows the grade of the batch now. She can answer one question before her records disappear. An inspector will eventually know **which two neighboring grades** the batch could have had, and will need to distinguish them. It could be any pair. A direct pass or fail on a specified test separates just one such pair. An answer about **the value of advance notice** can separate many. The technician can be answering a perfectly ordinary question about her own work, with no interest in the inspector's purpose.

How many distinctions can the inspector buy this way? And how hard does the technician have to try to get an answer this informative right?

## A market in early notice

At grade $`x`$, a base job offers a choice with expected payoff difference $`v(x)`$, taking action 1 minus taking 0. For example, guess whether $`x`$ reaches a given standard $`t`$. A correct guess earns one and a mistake earns zero. Then $`v_t(x)`$ is 1 above or at the standard and $`-1`$ below. The technician knows $`x`$. A different unit, the inspector, can learn one bit of her decision at a quoted communication price. That price is distinct from any fee in her job. We will use the actual decision an optimizing technician would make. The decision may also be elicited hypothetically.

A manager has to choose 0 or 1 on a job to be assigned at random. The distribution over the two or more possible jobs is independent of grade. Assignment will be revealed anyway. For a price $`c`$ the manager can learn the assignment **before** committing to the action. The net advantage of ordering notice is

```math
 v_{\rm parent}(x)=G(x)-c,\qquad
 G=\mathbb E[v_+ ]-(\mathbb E v)_+
   =\min\{\mathbb E[v_+],\mathbb E[v_-]\},
 \quad v_\pm=\max(\pm v,0).
 \tag{101}
```

Both alternatives receive the same expected baseline for action 0. Conditioning lets one take the positive part separately. Precommitment allows only the positive part of the mean.

Now the action a manager must commit to may itself be *whether to buy early notice on the next job*. Compare two possible departments. Would it pay to learn which department will get the order before committing to fund its notice? Even when the department arrives too late to change that commitment, its identity is revealed before the next lower decision. All remaining decisions can be made optimally with the same opportunities conditional on that commitment. This timing gives (101) at every node by backward induction. Only one path of assignments is realized. The fees are fixed amounts in one currency. There is no multiplication of the stakes at higher levels.

## Result 101 · A practical implementation of any even list of changes

With two equally likely jobs, $`G`$ is zero for matching signs and half the smaller magnitude for opposite signs. A pair of standards $`t_1<t_2`$ gives $`G=1/2`$ on $`[t_1,t_2)`$ and zero elsewhere. At fee $`1/4`$ the answer is yes exactly in that interval. Recursively at height $`h`$ charge $`4^{-h}`$, with leaves at height zero. Each child then has magnitude $`4^{-(h-1)}`$ with either sign. The parent earns gross $`2\cdot 4^{-h}`$ exactly when the children disagree. Thus the sign of the new judgment implements exclusive disjunction and the absolute net advantage is $`4^{-h}`$ everywhere.

Take a complete binary tree of height $`d\ge1`$ with $`K=2^d`$ different standards in any order. Its final answer changes at every standard. Conversely an arbitrary answer changing at exactly $`K`$ specified positions and starting at zero is obtained by using those standards. Repeating a standard twice cancels both changes. A comparison outside the relevant grade range can absorb an extra leaf. On a finite range any subset of at most $`K`$ intervening gaps can therefore be targeted. One can reverse the meaning of a reply in reading it.

**How this becomes a choice of what to buy.** Let the inspector's future pair be $`(i,i+1)`$ with public probabilities $`w_i`$ for $`0\le i<n`$. Conditional on it the two grades are equally likely. The assignment of a pair is known only after transmission. Equivalently the grade is drawn first and a neighboring pair is subsequently drawn from the induced conditional law. For that pair earn $`s_i`$ for a correct choice and zero otherwise. Let $`b_i=w_i s_i/2`$. The inspector chooses a question before seeing either variable. A known deterministic answering rule gives exactly

```math
 {\rm value\ above\ no\ message}
    =\sum_{i:\,f(i)\ne f(i+1)} b_i.
```

If both grades give the same answer the prior is unchanged. Otherwise the bit recovers the grade exactly. Reversing the inspector's preference within any pair leaves the price of knowing it unchanged. The optimal tree earns the sum of the largest $`\min(K,n)`$ numbers $`b_i`$, less the cost of the question. Any tree over $`K`$ step standards is constant between them. The direct case with one standard therefore earns at most the single largest $`b_i`$. If different offers are priced differently, maximize those surpluses and zero. If a constant reply error rate $`\eta\le1/2`$ independently flips the bit, multiply the gross gains by $`1-2\eta`$. These formulas also apply to unequal conditional odds with equal stakes and noiseless answers after replacing $`1/2`$ by the probability of the less likely grade.

For $`n=8`$, unit stakes and equal weights, a direct answer is worth 6.25 cents, an answer about one early notice 12.5 cents, and one about a three-level assignment 50 cents. If communication costs ten cents and the full computation costs an additional $`a`$ per standard used, the last offer wins over silence for $`a<5`$ cents. A freely chosen parity bit of the grade ties the full tree. A three-way direct menu can reproduce the two-change decision by reporting whether the middle action wins. A single threshold chosen **after** the pair appears would also earn the whole 50 cents. The result depends on the timing, available jobs and cost of the interface.

## Result 102 · The best possible assurance in a balanced hierarchy

The $`4^{-d}`$ margin is optimal with common fees, even allowing varying assignment probabilities. The cost of this uniformity can be large. If fees can vary between departments, the best possible *minimum* absolute net advantage simultaneously at **all** decisions in the complete binary tree improves to

```math
 m_*=\frac{1}{3K-2}.
 \tag{102}
```

Both statements require each internal purchase to occur and be declined at some grades, with the margin measured over all grades and nodes. Each leaf has $`|v|\le1`$. The constructions attain the bounds while still changing the root at all $`K`$ prescribed positions. The common fee comparison means the same fee at a given height, with different heights allowed different fees.

**Upper bounds.** For a random advantage in $`[-B,A]`$, $`A,B>0`$, write $`p`$ for the probability it is positive. Its gross information value is at most

```math
 \min(pA,(1-p)B)\le\frac{AB}{A+B}\le\frac{A+B}{4}.
```

The same zero bound holds if one side is absent. Thus the maximum gross opportunity at height one is $`H_1=1/2`$. With common child fee $`c`$, all child advantages lie in $`[-c,H_h-c]`$, so $`H_{h+1}\le H_h/4`$. A root that buys and declines has margin at most $`H_d/2`$. This gives $`4^{-d}`$.

With different fees and every node reliable to margin $`m`$, every fee at height $`h`$ lies between $`m`$ and $`H_h-m`$. Both signs of every child are bounded in magnitude by $`H_h-m`$. It follows that

```math
 H_{h+1}\le (H_h-m)/2,\qquad
 H_d\le 2^{-d}-(1-2^{1-d})m .
```

Now $`H_d\ge 2m`$ gives (102). For intermediate policies allowing a difference of at most $`\delta_h`$ between sibling fees one also has $`H_{h+1}\le(H_h+\delta_h)/4`$, by using the smallest and largest child fees as the two endpoints in the preceding argument.

**Construction.** Start with $`H_1=1/2`$ and take equality at each step in the tighter of the two bounds, with unrestricted differences for (102). Suppose height $`h`$ can deliver gross $`H_h`$ on any desired alternating union with $`2^h`$ boundaries and zero elsewhere. Group the $`2^{h+1}`$ desired parent boundaries in consecutive fours $`a<b<c<d'`$. The left child's union $`L`$ contains each $`[a,d')`$. The right child's union $`R`$ contains each $`[b,c)`$. Thus $`R\subset L`$. Use those as the two unions, with equal assignment weights. Charge the left child $`u=\max(m,(H_h-\delta_h)/2)`$ and the right $`H_h-u`$, using $`u=m`$ without a spread constraint.

On $`L\setminus R`$ the left advantage is $`H_h-u`$ and the right is its negative. Elsewhere the signs match. Thus the gross parent value on the desired set is exactly $`(H_h-u)/2`$, attaining the claimed bound, with zero off the set. No node has margin below $`m`$ when $`H_d\ge 2m`$ and the root fee is $`H_d/2`$. The two-leaf case starts the induction. With eight boundaries the margin can rise from $`1/64`$ to $`1/22`$ without rescaling any terminal stake. If we require margin only at the root the same construction with intermediate $`m=0`$ gives $`1/(2K)`$ there. Some earlier choices then tie. Arbitrarily small positive margins approach this value without ties.

## Result 103 · Widening the assignment can preserve the incentive

Changing the organization of the jobs can be as important as changing their prices. For **any** finite tree of these advance-notice questions with single-step leaves in $`\{-1,1\}`$, any fees independent of grade, and fixed assignment probabilities, $`K`$ changes in the root answer with margin at least $`m`$ require $`2Km\le1`$, provided there is at least one purchase level. This bound can be approached even with common fees and only two levels.

**Proof.** At the first level the gross value has total variation at most one across the ordered grades. For upward steps it is the smaller of the cumulative weight passing and failing, hence first rises and then falls within $`[0,1/2]`$. More generally each leaf can change its contribution to either sum by at most its weight at one position, giving the same variation bound even for mixed orientations. At higher levels the change in the minimum is at most the larger of the changes of the two sums. Across any partition this is bounded in total by the expected child variation, because taking the positive or negative part is 1-Lipschitz. The constant fee has no effect. For a mixture of leaf and internal children use the variation of the two parts separately for each leaf, bounded together in the maximum norm by one. Thus the bound propagates. Each sign change costs at least $`2m`$ in variation.

For $`K=2N`$ and $`N\ge2`$, assign uniformly among $`N`$ distinct first-level departments. Their positive intervals are the disjoint intervals between consecutive pairs of desired boundaries. Each charges $`1/(2N)`$. At any grade in the union just one wants notice. The average positive and negative parts there both equal $`(N-1)/(2N^2)`$. Elsewhere the positive part vanishes. Charge half that amount at the root. The minimum margin over the entire system is then

```math
 \frac{N-1}{4N^2}=\frac{K-2}{2K^2}.
```

Its ratio to the upper bound tends to one. With eight boundaries it is $`3/64`$. At two boundaries just use the original pair. The two-level version requests a potentially much richer assignment in one step. The binary version needs more occasions to revise. Both use $`K`$ primitive standards, and a literal evaluation of all alternatives can cost that many calls.

**What changes for a learner?** If the technician loses expected reward at most $`\epsilon`$ at the root on the inspector's distribution, with a root margin $`m`$, her wrong-bit probability is at most $`\epsilon/m`$. The inspector following the exact bit's decoding rule loses at most this probability on a unit stake. This statement concerns the regret of the quoted decision with continuations valued optimally. It does not identify a trained network or bound cheaper direct codes. [Neural binning, selective decisions and existing depth results](../notebook/P6-C002/reading.md) are important comparisons. The next question is what can be made cheap by composing the judgments themselves.
