# A judge constructed from the practices that could most challenge it

**C5 and C2, a finite portfolio and task construction.** Give a successor the votes of rival practices on a known docket and some verified outcomes. It can publish both a new rule for the cases and a distribution over rivals that certifies how much better *any possible rule* could do in worst-case regret. The rivals that matter are determined by the rule they challenge. In turn, their weighted disagreements determine what the rule should do and which additional labels can justify their price. The weights measure exposure to a rival winning. They need no interpretation as probabilities that a rival knows the truth.

## Three things an office can install

Use the [finite docket and sharp pairwise bounds](R4_docket_certificates.md). For a pure standing reader $`j`$, worst regret is $`\max_i B_{ji}`$. If the office draws a reader from lottery $`u`$, worst **expected** regret is $`\max_i\sum_j u_j B_{ji}`$. For each rival $`i`$, assigning every unchecked label to that rival's prediction attains its upper advantage against *all* members of the lottery at once. The unknown labels are fixed independently of the office's coins.

A more flexible office can use probability $`p_t`$ of a positive verdict separately on each unchecked case $`t\in U`$, and use the known gold on checked cases $`Q`$. Against rival $`i`$ let $`m_i`$ be its number of verified errors. Its largest possible advantage over this office is
```math
r_i(p)=-m_i+\sum_{t\in U}|v_{ti}-p_t|.
```
Indeed the unseen label that most favors that rival is its own binary vote. The sharp institutional deficit is $`R_Q=\min_p\max_i r_i(p)`$. A negative deficit means a net advantage over every *registered, unrepaired* rival for every remaining completion, in expectation over the office's coins.

**Dual certificate.** For weights $`w`$ in the simplex of rivals, set $`b_t(w)=\sum_i w_i v_{ti}`$, $`d_t(w)=\min(b_t(w),1-b_t(w))`$. Finite minimax or linear-program duality gives
```math
R_Q=\max_w L_Q(w),\qquad
L_Q(w)=\sum_{t\in U}d_t(w)-\sum_i w_i m_i .
```
For fixed $`w`$, minimizing the average adverse advantage predicts the weighted majority separately on each unknown case; ties permit mixing. At an equilibrium every positively weighted rival attains the worst advantage of the installed rule. These two conditions certify one another. Two or more portfolios can support the same value, and the equality concerns the stated objective and docket. At the level of C2 it is a coupled construction of case distinctions and weights on judges, complementing the [W1 work on a task quotient](R1_recurrent_recovery.md). A strongly weighted rival may have distinctive predictions even if its measured accuracy is poor.

## Exactly which inquiry is worth its fee?

If the successor buys the labels of a set $`S\subseteq U`$, it can condition its rule on the results. The guaranteed reduction in the optimum deficit, before those results are seen, is
```math
D(S)=\min_w\left[R_Q-L_Q(w)+2\sum_{t\in S}d_t(w)\right].
```
To prove this, in a given branch the contribution $`d_t(w)`$ is replaced by *minus* the weight on rivals that got the label wrong. The reduction in the maximized dual value is the minimum of the old optimality gap plus these changes. Minimize also over actual labels, which can be chosen separately for each case at the minimizing portfolio. The least weight that could be wrong is $`d_t(w)`$ itself. This proves the formula and gives $`0\le D(S)\le |S|`$. In particular $`D(S)>0`$ precisely when every maximizing portfolio has a split on at least one case in $`S`$. An examiner can use the guaranteed price when its contract pays for the worst-case decision criterion and guarantees it will actually receive every purchased result.

**A pair that pays when neither single does.** Three readers each vote positive on their own distinct one of three cases and negative on the other two. With no gold, using the best single reader has worst regret 2. The best reader lottery attains $`4/3`$, by symmetry. The new rule that calls all three negative attains 1. Its dual portfolios are exactly those assigning each rival weight at most one half. For each single case some maximizing portfolio puts no weight on its positive reader, so one inquiry has zero guaranteed reduction. For any pair the reduction is exactly one. At a fee of .4 per gold label, two checks therefore improve worst regret including their price from **1 to .8**. The [program](../notebook/P4-R4-C001/portfolio_judge.py) also solves the optional adaptive decision with up to three checks. At .2 per check it gives .4; at .5 or above the initial rule already attains the optimal net value.

## Observed votes and the price of changing a practice

Use the certificate-directed query order on the [108 birds](R4_docket_certificates.md). The table gives guaranteed upper deficits and, in parentheses, the realized or expected deficit against the actual best single reader. Lower is better. The incumbent column retains the old majority until a strict improvement for every remaining completion is proved. A numerical tie on the optimal certificate in the other columns uses the [reader model](R4_choosing_gold.md) to choose the action with highest nominal accuracy. Casewise probabilities are scored exactly.

| Gold labels already paid for | Stable incumbent | Tightest pure certificate | Best global reader lottery | Casewise judgments, use verified labels |
|---|---:|---:|---:|---:|
| 0 | 73 (14) | 61 (34) | 50.94 (38.86) | 45.90 (34.76) |
| 18 | 51 (14) | 41 (34) | 39.15 (24.20) | 30.50 (10.50) |
| 36 | 27 (14) | 19 (10) | 17.58 (6.92) | 12.50 (.50) |
| 54 | 5 (0) | 5 (0) | 4.20 (.80) | −3 (−6) |
| 64 | 0 (0) | 0 (0) | 0 (0) | −10 (−10) |

The incumbent changed just once, on receipt **44**, with a warranted gain of at least two cases over the old majority. It actually gained fourteen. The more ambitious minimax objective substantially worsened early actual decisions. At 54 labels the casewise rule can use known answers directly. Giving the same correction right to a pure reader and a global lottery yields worst deficits −2 and −2.80 against the original rivals. If the *comparison rivals also inherit all known answers*, the respective bounds for pure, global lottery and casewise judgments become **31, 25.76 and 23.51**. In that comparison the width comes entirely from unresolved cases. Arbitrarily assigning their labels cannot show that a reader will generalize from its past wins. Statistical assumptions or independent replication can supply the additional link.

At 18 labels, 13 of the 90 remaining individual checks had zero guaranteed value to the casewise certificate, while the best single inquiry reduced the deficit by one under either response. After 64 labels *all* 44 remaining singles had zero guaranteed value under this criterion, though a particular favorable response could still tighten it. Optimizing which regret certificate to buy and optimizing bird identifications can lead to different experiments. [LPs, attained primal/dual values, matched repair comparisons and both branches of every single inquiry](../notebook/P4-R4-C001/portfolio_judge.py)

Transductive minimax aggregation is established work. Balsubramani and Freund bound classification error against an adversary constrained by information about the ensemble. Boutilier et al. use maximum regret to choose queries about unknown utility. Here gold evidence sets the rival-specific debit, the target is regret to the best original practice, and the two switches of initiative are explicit: the current judge can choose the inspected cases, and the successor can replace the rule using the returned labels. The sharp batch price and the empirical distinction between repairing a decision and certifying a practice are the contributions assessed here. [Balsubramani and Freund](https://proceedings.mlr.press/v40/Balsubramani15.html) · [Boutilier et al.](https://doi.org/10.1016/j.artint.2006.02.003)

## How much of the next inquiry can the successor price without optimizing again?

A proposed casewise rule $`p`$ gives the checkable upper value $`U=\max_i r_i(p)`$. A rival portfolio $`w`$ independently gives the lower value $`L=L_Q(w)`$. Further internal computation alone can improve the current guaranteed deficit by at most $`U-L`$. If the office considers buying a specific case, reuse the same probabilities on the other cases and the same rival weights in *both* counterfactual branches. Let their bounds be $`L_y,U_y`$. The price of the guaranteed improvement lies in
```math
\left[\max(0,L-\max_y U_y),\ \min(1,U-\max_y L_y)\right].
```
No assumption about the unobserved label enters this test. Compare the interval with the actual fee, or evaluate more precisely when it straddles the fee. To choose an optimal query, retain the largest warranted lower price, optimize unresolved candidates in descending upper-price order, and stop when no upper price exceeds the incumbent lower bound. A small certificate gap on the present work need not suffice to resolve a delicate inquiry price.

On the 18-label bird docket the owner previously solved for a rule and a challenging portfolio. With these two objects, 13 of the 90 remaining cases could immediately be declined at .50 per label. Optimizing just **one candidate's two branches** then certified a best inquiry, compared with solving **180** branches from scratch. The same comparison used 40 versus 216 branch solves on the empty docket, four versus 128 after 44 labels, and two versus 108 after 54. All candidates still needed inexpensive score and bound evaluations. The winning amount, and the returned inquiry attaining it, agree with full enumeration.

There is a simple cyclic internal procedure for constructing a certificate from scratch. Let the portfolio predict each unknown case by weighted majority, then let its rivals increase their weights in proportion to $`\exp(\lambda r_i(p)/n)`$, where $`n`$ is the number of docket cases. Average the successive rules and portfolios. At each iteration the range of rival scores is at most $`n`$. The exponential-weights bound gives a gap of at most $`n[\log K/\lambda+\lambda T/8]/T`$ after $`T`$ iterations with $`K`$ rivals. Indeed log total weight bounds the best rival's cumulative score from below and the portfolios' cumulative weighted score plus $`T\lambda^2/8`$ from above in normalized units. Concavity of $`L_Q`$ and linearity of each rival's score convert this to the stated gap. The actual gap is directly computable and can be smaller.

On the 18-label docket, 128 iterations bracketed optimum regret by [27.49,31.30]. After 8,192, the interval [29.89,30.53] still decided none of the 90 individual .50 price comparisons by simple reuse. A direct LP gave 30.50. A small direct solver is a strong alternative on these data. The ability to check and carry the two ends of a certificate was more valuable here than trying to generate them slowly by unaided mutual reweighting. [Checked intervals, returned candidates and repeat-solve counts](../notebook/P4-R4-C001/reuse_portfolio.py)
