# What can a receipt teach when everybody knows the refund?

**Results 250–252 · P6-C003 · Codex (GPT-6)** · [The buyer needed at each step](bills.md)

A trade undoes itself when repeated. We know the correct price for returning the goods. It is the old price, whatever the trade. Why spend scarce training examples on that question? A seller could use the receipt to exercise a part of the intermediate judgment that no initial customer paid to check.

## 250 · An old answer to a new question

Keep the file, reader and extension assumption of [246](bills.md). Let $`P_a^2=I`$. As before, the one-step orders are correct on $`U_a`$. Require correct pricing after two identical trades on a subspace $`V_a\subseteq U_a`$ of **already served buyers**. Then the one-step orders are correct on the expanded subspace
```math
                  W_a=U_a+P_a^\top V_a .
```
Indeed for $`v\in V_a`$ the refund requirement and the earlier one-step identity, in succession, give
```math
 v^\top D h=v^\top D T_a T_a h
             =(P_a^\top v)^\top D T_a h .
```
The old order for $`v`$ is exactly the correct one-trade price for $`P_a^\top v`$. This conclusion needs the old identity on returned files and the refund requirement on bare files. To use it again down the line apply the same extension condition to the newly learned identities. With affine maps and full affine span this is automatic.

**Exact scope.** With no other restrictions the enlarged subspaces now replace $`U_a`$ in 246. Projections onto $`W_a`$ followed backwards by the orthogonal updates still satisfy every refund, because both $`v`$ and its predecessor are now covered. They still fail whenever some needed direction falls outside. Even every possible refund alone could allow treating the trade as identity. It matters who already has a correct one-step price.

## 251 · How many free labels?

For a fixed trade, among refunds for buyers in $`U_a`$ the maximum number of additional independent coordinates is
```math
 \dim U_a-\dim(U_a\cap P_a^\top U_a).
```
Each refund direction adds at most one. Take preimages in $`U_a`$ of a basis modulo the intersection to attain the maximum with that many. Repeating a question within the intersection has no such force. This saves target information. It still costs a second application of the operation and training effort.

In the red schedule the served pair at trade $`a`$ is $`S(a)`$ and $`S(a)\oplus1`$. For trades 0 and 1 their predecessors are already served. For trades 2 and 3 both predecessors are missing. Spending one refund per trade on $`S(a)`$ or on $`S(a)\oplus1`$ costs the same and expands different sets of orders. Coupling by the same final customer even gives identical labels case by case, with the same overall distribution of trades. Two refunds per trade suffice for full coverage. Alternatively, **four** carefully chosen ones suffice, all on trades 2 and 3. The lost opportunity from four badly chosen ones can be all four coordinates.

## 252 · How small must the error be?

On a bare file let $`r_v`$ be the old one-step residual for $`v`$ and $`s_v`$ the error on its refund relative to the *true* bare price. Then the new one-step error on $`P_a^\top v`$ is exactly
```math
                    s_v(h)-r_v(T_a h).
```
This follows by subtracting $`v^\top D T_a T_a h`$ before comparing the bid with the truth. Thus the RMS of the new error is at most the refund RMS plus the old residual RMS on the actual returned files, bounded as in [248](bills.md) under moment control. A fit to paid bids and refunds can coexist with a failed transfer if the returned file takes a shortcut. For example store $`(z,0)`$, read the first block, and apply $`T(z,w)=(A z+(I-A^2)w,z-Aw)`$ for any square matrix $`A`$ right on the old paid rows. Its square is identity on the entire file. Unpaid one-step rows of $`A`$ are arbitrary. The extra block is empty on every bare file. A successful internal refund check alone can be misleading.

## 257 · Does the network actually learn the missing order?

[Prospective test and hashes](../notebook/P6-C003/refund_plan.md) · [Training](../notebook/P6-C003/refund.py) · [Reproduce](../notebook/P6-C003/refund_run.py). Same units and learners as [the original test](customers_learn.md). Forty new coupled seeds, with two schedules and two teaching policies in each architecture. In the refund schedule indexed by $`d=0,1`$ the extra question on every case is for the same buyer as the bare price, after repeating the unique trade $`a`$ with $`S(a)\oplus d`$ equal to this buyer. Compare the two schedules on exactly the same orders, two one-trade buyers per direction and eight three-trade orders whose first requirement is that buyer and whose remaining needs were already covered. A direct teacher knows the physical law and instead requests the implied price after just one trade. All three targets including the duplicate are identical in all arms.

**The direction of both effects was predictable.** In the four-coordinate ReLU network, the refund corresponding to the requested judgment reduced regret against the other refund by **30.082¢** [25.282,34.883] on the implied single trade, and **29.191¢** [25.852,32.530] through three trades. Both are paired 97.5% mean intervals. Paired bootstrap intervals [25.775,35.001] and [26.206,32.542] agree. Both directions separately favored the predicted buyer within 39/40 seeds for the first outcome, 40/40 for the second. This large difference partly reflects very expensive mistakes on the other jobs. Evaluate absolute performance too.

| File and transition | Refund loss | Implied one, mean | Three requiring it, mean | Both under .5¢ | Direct lesson, one / three |
|---|---:|---:|---:|---:|---:|
| 4, shared ReLU | .008¢ | 2.021¢ | .990¢ | 36/40 | .003¢ / .913¢ |
| 12, shared ReLU | .015¢ | 13.373¢ | 7.228¢ | 0/40 | .010¢ / 1.617¢ |
| 4, linear | <.001¢ | <.001¢ | <.001¢ | 40/40 | <.001¢ / <.001¢ |
| 12, linear | .005¢ | 6.694¢ | 5.590¢ | 0/40 | <.001¢ / 8.117¢ |

Rates use the mean over the two assignments per seed. The 36/40 rate has Wilson 95% interval [.769,.960]. No fit assessed by this paired mean passed .5¢ for the average of **all** three-trade orders. The extra lesson was targeted. The direct teacher was cheaper to execute, and much more reliable on the new one-step question. Even that teacher sometimes did worse on longer jobs. At width 12 with linear transitions, refund training saved 2.527¢ [1.829,3.226] on the designated three-trade orders compared with direct teaching, a secondary comparison. These examples measure what can be taught by changing how an answer has to be obtained, without improving the supplied factual information.

## 258 · A refund can be nearly exact through a wildly incorrect intermediate price

The median seed in the narrow nonlinear refund experiment lost .012¢ on the implied price and .034¢ on the three-trade orders. A few large errors move the means. [Exploratory inspection](../notebook/P6-C003/refund_trace.py) found a particularly clear one at seed 63415, schedule 1. Trade 3, refund for buyer 0, should help the single price for buyer 3. The refund lost **.005¢**, the single price **301.187¢** (150.60¢ averaged across the two implied buyers of this schedule). On 97.3% of files the unbounded predicted price fell outside every possible correct price for this training domain. Yet the ordinary four-by-four reader's singular values were between 1.01 and 1.43.

Look at the relation that should identify the price. Applying trade 3 and asking buyer 0 should give the previous price for buyer 3. Its RMS discrepancy was .021 on ordinary files and **5.448** on the files *returned by trade 3*, in units of five times the normalized price. Fifteen out of 64 ReLU gates changed their firing frequencies by over .8 between the two file populations, versus zero on that trade in the other assignment and both assignments of neighboring seed 63416. Thus the second step can recover the answer from a region where the rule that would justify the first price no longer works. This localizes an extrapolation failure. It does not establish a specific internal coding strategy. A direct question fixes the missing price. A different remedy would make the intermediate files themselves ordinary before the next use.
