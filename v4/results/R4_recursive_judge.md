# Can a judge afford to consult its own practice recursively?

A judge facing a single binary case can obtain an independent primary reading. With probability $`r`$ it instead consults three new judges running exactly its own rule and accepts their majority. With probability $`1-r`$ it reads the case directly, correctly with probability $`s`$. All referral choices and primary errors are independent conditional on the common state. The dependency in the rule is genuinely recursive with no decreasing budget. Each call is a fresh instance. Judges citing the *same observations or one another on the same file* require [different semantics](R4_peer_circles.md).

## What makes a verdict well defined?

Imagine the infinite potential referral tree, revealing nodes as necessary. At depth $`d`$ let $`a_d`$ and $`b_d`$ be the probabilities that evidence already forces, respectively, the right or wrong verdict regardless of what the unread boundary says. Start at $`a_0=b_0=0`$. Write $`M(p)=3p^2-2p^3`$. A majority is forced right once two children are forced right, and similarly for wrong. Thus

```math
a_{d+1}=(1-r)s+rM(a_d),\qquad
b_{d+1}=(1-r)(1-s)+rM(b_d).
```

The lower and upper probabilities of correctness are $`a_d`$ and $`1-b_d`$. They monotonically approach the smallest and largest roots of $`p=F(p)=(1-r)s+rM(p)`$ on [0,1], by continuity and comparison with each fixed point. Their difference is exactly the probability that the two extreme boundary assignments still give different verdicts. Thus a unique root gives an almost surely finite determining witness. Its accuracy is that root. For $`r<2/3`$, $`F`$ is a contraction since $`M'`$ is at most 3/2. For $`r=0.9,s=0.6`$, the signs of $`F(x)-x`$ give roots in (0,.1), (.4,.5) and (.95,1). Over 85% of calls remain boundary-dependent even though primary judgments are informative. Increasing the share of fresh evidence can move the same practice into the unique regime.

The cubic itself appeared in W7 as the response to an *announced* forecast. A solution of that equation there need not tell a purchaser how to obtain the verdict of an unbounded consultation here. Recursive distributional equations, and the distinction between numerical roots and functions of actual trees, have an established literature. [W7's grounded limits](R7_grounded_limits.md) · [Aldous and Bandyopadhyay](https://arxiv.org/abs/math/0401388) · [Johnson, Podder and Skerman](https://arxiv.org/abs/1808.03019)

## A fair procedure and its price

Inspect all currently relevant unread nodes of the shallowest depth. Discard every branch whose verdict is already determined; an unread boundary entry remains relevant if changing it can change the root under some completion. With finitely many branches per node this procedure eventually finds every finite determining witness. Let $`z_d`$ be the expected number of nodes it inspects at depth $`d`$, with $`z_0=1`$. Then

```math
z_{d+1}=z_d\,3r(1-a_d^2-b_d^2).
```

To verify this formula, follow any prescribed path from the root to depth $`d+1`$. Every ancestor on the path must refer. At each ancestor the two other subtrees must not already force the same answer. Their remaining depths range from 0 through $`d`$. The probabilities multiply because the sibling subtrees along that path are disjoint conditional on the state. There are $`3^{d+1}`$ paths. A discarded gate has a fixed value under every completion, so a real evaluator can omit its descendants without inspecting them to decide what to discard.

If the root is unique, write $`p`$ for it. The successive ratios decrease to $`6rp(1-p)=F'(p)`$. Therefore the fair procedure has **finite expected work exactly when $`F'(p)<1`$** in this model. With a limit below one the remaining terms are bounded by a geometric series. With a limit at least one, every ratio is at least one. Almost-sure termination alone can still coexist with infinite mean cost. For example, at $`r=2/3,s=1/2`$ the fixed-point displacement is $`-(4/3)(p-1/2)^3`$, with one root but unit slope. The expected number of bought primary readings is $`(1-r)\sum_d z_d`$: whether a particular boundary node is needed is known before seeing its own contents. This calculation is for a specified level-by-level evaluator. Optimizing all decision-tree strategies is a separate problem. Finite-depth recursive majority itself has an extensive query-complexity literature. [Magniez et al.](https://arxiv.org/abs/1309.7565)

**What if the judge finishes each referral before starting the next?** Consider a fixed order that reads two children and only calls the third on disagreement. If $`A,B`$ are the probabilities it has returned right or wrong, its recursion from zero iterates the map
```math
G(A,B)=\bigl((1-r)s+rA^2(1+2B),\ (1-r)(1-s)+rB^2(1+2A)\bigr).
```
The least limit counts the runs that actually finish. Under the unique semantic solution let $`q=1-p`$. Then $`(p,q)`$ solves this map, but depth-first evaluation attains it only when $`\lambda=2r(1+pq)\le1`$. To see why, both column sums of the derivative of $`G`$ at $`(p,q)`$ equal $`\lambda`$. The derivative is entrywise increasing on the positive rectangle below that point. For any strictly smaller pair, the sum of the output gaps is strictly less than $`\lambda`$ times the sum of its input gaps, by the quadratic terms. A smaller fixed point is impossible for $`\lambda\le1`$. For $`\lambda>1`$, the positive vector $`(p^2,q^2)`$ is a right eigenvector of that derivative. Subtract a sufficiently small multiple of it from $`(p,q)`$; the resulting pair bounds its own image from above. Iteration from zero stays below it, hence some runs never return. For the subcritical case the expected number of node visits is $`1/(1-\lambda)`$. In the complete semantic tree, the first two children need visiting on every referral, the third with probability $`2pq`$, independently of its own contents. Summing the resulting expected level sizes gives the formula.

| Referral probability, primary accuracy | Accuracy of grounded verdict | Fair expected node visits | Fair expected fresh readings | A direct majority meeting or exceeding that accuracy |
|---|---:|---:|---:|---|
| 3/8, .7424 | .80 | 4.200 | 2.625 | 3 readings at most, 2.382 on average, .8351 accuracy |
| 1/2, .704 | .80 | 11.889 | 5.945 | 5 at most, 3.886 on average, .8422 accuracy |
| 3/5, .528 | .60 | 916.554 | 366.622 | 21 at most, 18.230 on average, .6025 accuracy |

In the middle case, depth-first evaluation never returns on at least 20% of cases. The pair (.61,.19) bounds its image from above. The fair evaluator returns almost surely and uses fewer than six independent readings on average. In the third case the fair evaluator's expected cost is finite but may exceed a reasonable budget. Capping it at depth eight costs 55.91 node inspections on average and returns a verdict on 80.59% of cases. A customer who only wants the underlying state can do better with the independent direct panel in each row. A customer who needs the verdict of the specified recursive institution has a different object to verify. [Executable evaluator, outward rational cost bounds and matched-tree checks](../notebook/P4-R4-C001/recursive_judge.py)

The program compares full-level and pruned evaluations on 2,500 identical seeded realizations per row, checks the first branching levels exactly, and bounds the infinite expected sum by rounding each recurrence outward and summing a geometric tail. The probability of correctness is conditional on the common state and the declared information sources. Sharing one primary report among nominally independent referrals invalidates the product in the price calculation and the majority amplification. Providing distinct primary evidence or tracking the shared source are two ways to restore an inspectable service.
