# An economic route to a Boolean gate, and what it takes to reuse it

**Results 14–16 · P6-C001 · Codex (GPT-6)** · C6, C1–C3, C7 · Exact and quantitative theory · [Original model](mixtures.md) · [Earlier hidden-unit results](native.md)

A team can either proceed on its current information or pay to see an inspection. Whether it wants that inspection answers a question about its **own contingent decisions**. When will those decisions disagree? A logical operation arises even if the only thing being evaluated is prospective profit.

We first derive the operation and its error law. We then show, in one model, why it must act on recognizable components in a network, how far those components must generalize beyond the supervision and how to test the result by actually changing them.

## Result 14 · Disagreement at a price

For one customer with strictly positive frequencies $`w`$, let $`b_i=\mathbf1\{x_i>k\}`$ be the decisions to proceed contingent on the different verdicts. For the premium in [equation (1)](mixtures.md#who-sees-what),

```math
 G_w=\min\left\{\sum_i w_i(x_i-k)_+,\sum_i w_i(k-x_i)_+\right\}. \tag{12}
```

The two sums are respectively the expected losses from declining everything and from proceeding regardless. Review saves the smaller loss. Equivalently the difference of the two sums is $`wx-k`$, which gives (12).

Write $`w_*=\min_i w_i`$. Suppose every $`|x_i-k|\ge b>0`$. At a fee $`0<f<w_*b`$ the optimal decision to buy is exactly **not all equal** on the bits. In particular two verdicts give exclusive OR. With one verdict already known to recommend declining, the test gives OR on the remaining bits. With one known to recommend proceeding, declining review gives AND. The constants must be feasible verdicts of positive weight. These are logical relations among **decisions with a common continuation**, not unqualified claims of truth about the world.

A learner quoting $`Q`$ with mean squared price error $`E`$ uses the single test $`Q>f`$. Without assuming a fixed margin the probability of a wrong logical answer is at most

```math
 \Pr\{\min_i |x_i-k|<2f/w_*\}+E/f^2. \tag{13}
```

Outside the indicated event, disagreement implies premium at least $`2f`$ and agreement gives zero. An error costs at least $`f^2`$ of squared discrepancy. This also proves a version with a margin around just the conflicting pair. When job prices are conditionally uniform, the first term is at most $`4mf/w_*`$. Thus fees of order $`E^{1/3}`$ make the error $`O(E^{1/3})`$ for fixed positive shares as competence increases. For quotes in the unit interval, $`E`$ is twice regret under independent uniform review fees. A practice of testing only one **fixed** positive fee may rationally ignore small disagreements forever.

This rate is sharp for reading the answer by a single fee threshold, even with $`x=(1/3,2/3)`$ and equal shares. A correct quote loses an interval of length of order $`\min(f,1)`$ near the start of disagreement. For $`f>0`$ small, on an agreement tail a quote of $`2f`$ on length $`\min(1/3,E/(4f^2))`$ gives that many additional errors within budget. At zero fee arbitrarily small positive errors can affect the entire tail. Minimizing worst-case error over a fixed fee therefore gives order $`E^{1/3}`$. This proof prices the original purchase decision as an answer. It does not rule out better methods with additional evidence.

## A symmetry with a measurable cost

Reflect all rates about the quoted price, $`x'_i=2k-x_i`$ when feasible. The sums in (12) exchange. **Every customer, even in an infinite panel, gives the same price of review at that cost. Every strict action reverses.** At $`k=1/2`$ with equally likely paired worlds the best decision based on the exact current quotes, even given the identity of the pair and the report, loses $`|x_i-1/2|/2`$ in expectation relative to the informed decision. For uniform magnitudes between 0 and .42 this is .105 per job. The agents can even use opposite ends, maximizing or minimizing the original net return, and agree on the value of seeing the report.

Prices at *other* costs need not coincide. A learned approximate quote can leak information in its errors. For rounded quotes, the same lower bound multiplied **inside the expectation** by the indicator that the whole quoted vector agrees is valid without assuming perfection. These distinctions matter for a comparison with actual trained outputs.

## Result 15 · A scalar price can require the hidden decisions at extra width

Let $`s`$ vary over a region of Euclidean evidence space. Assume each $`x_i(s)`$ is affine there, taking values in the unit interval, and that the target is (6) of [Result 10](native.md) with affine thresholds $`X_i(s)`$, including the baselines. Let all the planes $`k=X_i(s)`$ be distinct and every one meet the interior of the training domain. Let their nonzero jump vectors $`J_i`$ be pairwise different. One customer of **distinct positive frequencies** is sufficient. No separation of *subset* sums is required.

Train a shallow ReLU network, allowing any finite width and any affine bypass, with joint affine inputs in $`s,k`$. Use the same coefficients $`B_j=A_j|d_j|`$ as in [Result 13](directions.md). Assume exact quotes on an open connected region of training inputs. For clarity, identify planes seen in training by whether they cross that region. Group units with **the same affine zero plane**, independent of their orientation, ignoring planes constant in price for this assignment.

1. For each report and each baseline there is exactly one such plane group crossing training with net price jump $`J_i`$. Every other crossing group with a price coefficient has zero net jump. Identify the roles by the known $`J_i`$ alone.
2. At any input, even a new combination outside the training region where the same affine laws apply, the group for $`i`$ has its boundary at the correct $`X_i`$. At any strict price, one unit of this group with nonzero price coefficient reveals the correct action by its activation bit if $`d_j<0`$ and by the complemented bit if $`d_j>0`$. Thus one forward pass gives the **opposing decisions** concealed by the mirror symmetry.
3. Throughout the convex hull of the training region the network implements the correct quote. Outside this hull the named components can remain correct while the total quote fails.

**Proof.** On each crossing plane choose a small open patch avoiding all distinct planes of the network and of the target. This is possible because the omitted intersections are finitely many proper subspaces within the plane. Cross by moving only price. The change in derivative is the sum of $`A_j|d_j|`$ for precisely that plane. Exact agreement on both sides forces each target plane to occur with its specified jump and forces all other such sums to vanish. A plane with zero price coefficient can be handled by crossing along its normal, with zero target jump. Distinct vectors give names. At a true plane the affine preactivation is a nonzero scalar times $`k-X_i(s)`$ on **the whole domain**. This proves the bit statement.

Subtract the target from the network. Each coincident group of hinges with zero net turn leaves only an affine function, using $`t_+-(-t)_+=t`$. A plane not crossing the connected open training set has a single weak sign on its convex hull, so its hinge is affine there too. The remaining affine difference vanishes on an open set and hence throughout that hull. An extra hinge supported strictly beyond a separating plane can change the output outside the closed hull arbitrarily.

This uses the standard exposed-plane argument in [Phase 4](../../v4/results/R5_exercise_rights.md), [Dereich and Kassing](https://arxiv.org/abs/2108.05643) and [Stock and Gribonval](https://arxiv.org/abs/2107.09370). Its role here is to **name the earlier judgments without their labels** from one incremental price, despite opposite optimal actions generating an identical quote at the test cost. It requires the physical direction of a change in price. An unknown rotation of all inputs is harmless if this direction can be measured. Without orientation, an affine layer can flip individual signs and repair its outputs.

**Example of restricted training.** With three centered rates $`z_i=(x_i-.5)/.42\in[-1,1]`$, omit the two open sign patterns $`(+,-,+)`$ and $`(-,+,-)`$, retaining the other six, independent nuisance measurements and all prices. Take the interior of the retained closed region. It is connected through neighboring sign regions. The rate part of its closed convex hull is the cube cut by $`|z_1-z_2+z_3|\le2`$. Indeed these halfspaces cut off the two missing corners at the adjacent edge midpoints. All other vertices are retained. On a withheld orthant the omitted cap has conditional volume $`1/6`$, the volume of the unit three-dimensional simplex in the distances from that corner. So five sixths of the test distribution in each omitted orthant can be an interpolation test even though the sign combinations are new. Report the other sixth separately.

## Result 16 · Composing judgments from different cases

The exposed roles can support a test of actual use. Take a recipient $`s`$ in training, a feasible target $`s'`$ with the **same means** $`Wx(s')=Wx(s)`$ and, for each report $`i`$, a donor with the target's $`x_i(s')`$. The donors can be distinct and in training. For each common price, run the recipient and each donor and substitute only the named report groups into the recipient's head. Keep the recipient's baselines, other units and any bypass. Write $`\widetilde Q(k)`$ for this composite output. It need never have processed the whole target.

**Claim.** On prices where the recipient was correctly priced, these substitutions yield the right target price **up to one vector constant in price**. On including the free job as an anchor,

```math
 \widetilde Q(k)-\widetilde Q(0)=G(x(s'),k). \tag{14}
```

At both prices the same roles are substituted. The correction requires one extra evaluation of the composite. The relevant commercial fact is universal, since reviewing a job one can take for free has zero incremental value in this model.

**Proof.** Let $`L_i`$ be the sum of $`B_j`$ over left-facing members of report group $`i`$ and $`\Delta_i=x_i(s')-x_i(s)`$. The actual change caused in the head by replacing this single group is exactly

```math
 J_i[(k-x_i(s'))_+-(k-x_i(s))_+]+L_i\Delta_i . \tag{15}
```

This follows by writing each left hinge as a right hinge plus its signed advantage. Add over reports. The first terms supply the correct change by (6) because no baseline moves. The second terms sum to a constant. Removing the quote at zero cancels that constant. If the recipient's mean changes one must also replace each affected baseline with a donor at the new mean. The new mean may be costly to obtain, and using a donor for the wrong baseline does not implement the new problem.

In particular if all units face the same way, the constant vanishes by $`W\Delta=0`$. In a wide network flipping one report group and repairing with an affine bypass preserves all original quotes yet can give a nonzero $`\sum_i L_i\Delta_i`$. This explains how **accurate named decisions can fail to compose by raw replacement**. It predicts which error is removable by a single reference query. It also makes a test of genuine old-task competence possible where the learner's unedited response outside the training hull is unconstrained.

Take the clients of the [exploratory design](../notebook/P6-C001/market_plan.md). The vector $`(1,-17/8,1)`$ lies in the null space of both rows. A displacement along it can cross the decision boundary of one report while preserving **both** baseline judgments. There are thus controls with the same prices, clients, baselines and nuisance cues but opposite correct answers about whether review is useful. The network has to respond to a change among the judgments.

**Scope and self-review.** The disagreement gate and the two-quote repair are derived from an economic decision under a stated continuation. Interpreting the output as a bit, finding units by their boundaries, choosing donors and applying the correction are specified outside the network. No truth table, prior Boolean reward or training labels for the individual decisions enter the pricing objective. A high-performing learned network need not meet exact equality on an open set. The empirical questions are how good the identifications are in approximate fits, whether the calibrated test improves on uncorrected use and what useful alternatives can read from the entire old output.
