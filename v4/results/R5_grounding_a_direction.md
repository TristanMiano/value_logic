# Which direction in a learned representation tells the judge how to verify?

Current verdicts can teach an agent a geometry in which two file types have similar uses. A new verification may depend on one particular direction in that geometry. A few external calibrations can identify the direction. A registered change to the evidence can sometimes do almost all the work.

## The case where geometry is learned and its axes remain free

In a stationary population let a shared hidden regime $`k`$ have probability $`w_k`$. Conditional on the regime, two signs obtained from file types $`i,j`$ are independent with respective means $`g_i(k),g_j(k)`$. The later resolved verdict is their product. Define the vector $`e_i=(\sqrt{w_k}g_i(k))_k`$ and $`u=(\sqrt{w_k})_k`$. The population of crossed current judgments gives a Gram matrix $`K_{ij}=e_i^\top e_j`$. A single sign mean required to interpret a new probe is $`a_i=e_i^\top u`$. Simultaneously rotating the embeddings leaves every dot-product judgment unchanged. The physical direction still matters.

For example, in two equally frequent regimes let types have mean functions (.5,.5) and (.5,−.5). Their means are .5 and zero, and the Gram matrix is diagonal with both entries .25. Exchange the two functions. All the current verdict distributions on every pair agree in the two worlds, including the self-pairs. Yet on the mixed pair a fresh reference reading is profitable in the first world and a fresh case reading in the second, at bias .5 and fee .02. Which instrument can be used depends on a fact absent from the complete current-verdict matrix.

**What calibrations certify.** Suppose a set $`A`$ of types has physically measured individual means $`a_A`$. In the known embedding the minimum-norm compatible direction $`u_A`$ is the orthogonal projection of $`u`$ onto the span of the anchor rows. Even without choosing an embedding basis, the prediction and its error obey

```math
\begin{aligned}
e_i^\top u_A &= K_{iA}K_{AA}^{+}a_A,\\
|a_i-e_i^\top u_A| &\le
\sqrt{K_{ii}-K_{iA}K_{AA}^{+}K_{Ai}}\,
\sqrt{1-a_A^\top K_{AA}^{+}a_A}.
\end{aligned}
```

Here $`+`$ on a matrix denotes its Moore–Penrose inverse. The first factor is the length of the unanchored part of the type. The second is the remaining norm budget of a unit readout. Both follow by orthogonal projection and Cauchy–Schwarz. Endpoints are attainable in the relaxed model with any compatible readout of norm at most one by aligning its residual with the type residual. Physical bounds on each regime's sign mean can further restrict that model. Exact recovery occurs if either factor vanishes. Thus a single especially informative anchor can suffice even at rank greater than one. More generally select anchor rows spanning the distinctions the intended action requires.

For signed plans with affine payoff $`b_j+h_j^\top u`$, the same argument applies to each *payoff difference*. The worst regret of plan $`j`$ in the relaxed ball is the maximum over competitors $`k`$ of their advantage evaluated at $`u_A`$, plus the remaining radius times $`\|P_{A^\perp}(h_k-h_j)\|`$ **inside each comparison**. This accounts for shared uncertainty across plans. An optimal action can thus already be certified while both of its underlying numerical valuations still have uncertainty.

## A registered physical edit can locate the missing direction

Return to W4's case and reference archive. For an individual count type let $`a_i`$ be its interval midpoint and $`b_i`$ its half-width. Mix the signs of the two upper/lower corners with equal marginals and correlation .75. This is a feasible selected-file law inside W4's hull. The joint mean of the case times the reference is

```math
K_{ij}=a_i a_j+.75 b_i b_j.
```

It is also realized by a shared two-state regime with sign means $`a_i\pm\sqrt{.75}b_i`$. The learned geometric object may therefore be any rotated version of $`(a_i,\sqrt{.75}b_i)`$. The reflection $`i\mapsto\bar i`$ exchanges archived positive and negative counts on one channel *while keeping this release mechanism fixed*. Its mean changes sign and its width stays the same. This is extra knowledge of what a physical edit does. It is stronger than having an anonymous Gram matrix.

**Proposition (a measured odd component).** Suppose an embedding splits as $`e_i=a_i u+v_i`$ with $`u`$ a unit vector, $`v_i\perp u`$, and a registered intervention satisfies $`e_{\bar i}=-a_i u+v_i`$. Then

```math
O_{ij}=\frac{K_{ij}-K_{\bar i,j}-K_{i,\bar j}+K_{\bar i,\bar j}}4
       = a_i a_j.
```

*Proof.* This is the inner product of the two half-differences of embeddings. It isolates the component odd under reflection. Its diagonal gives each magnitude. For any anchor with nonzero $`a_t`$ and known sign, $`a_i=O_{it}/a_t`$. In a chosen set of embedding coordinates, all the half-differences point along the same axis. A singular vector locates it and one physical sign orients it. For a computed Gram matrix uniformly within $`\delta`$ of truth the same four-term contrast errs by at most $`\delta`$. Dividing by an anchor's recovered magnitude requires $`a_t^2>\delta`$ for a positive lower bound on the denominator. If two independent directions are odd, the contrast recovers their Gram matrix and an anchor in their span selects an actual readout. For instance, add the negatives of both types in the diagonal example as reflected types. Both hidden worlds respect this involution while preferring opposite tests on the mixed pair.

## What a trained network retained

We trained shared dot-product networks on **131,072 sampled resolved verdicts** from the correlated law, withholding full archive sign/exchange families. No live probe outcomes or action-value labels were supplied. A separate low-rank weighted least-squares fit had a free embedding for each of the 52 possible one-channel types. The rank-two and eight-dimensional networks used raw counts as inputs. All those types occurred in training. The tests concern novel *pairings* and fees. To actually use a direction on a held-out pair the judge chose a test and interpreted the returned sign; its regret counts both decisions.

| Readout or intervention | Two-dimensional neural embedding | Eight-dimensional neural embedding | Conventional rank-two table |
|---|---:|---:|---:|
| Executed regret, ungrounded first coordinate | .0575 | .0286 | .0499 |
| Executed regret, best single coordinate by measured reflection plus one orientation bit | .0053 | .0107 | .0004 |
| Executed regret, reflection direction plus the same bit | **.0014** | **.0014** | **.0004** |
| Executed regret, two exact physical anchor means | .0014 | .0014 | .0004 |
| Executed regret, 256 noisy signs at each of two selected anchors | .0015 | .0015 | .0008 |
| Error of predicted change after flipping a single coordinate | .3141 | .3497 | .0319 |
| Error of predicted change after reflecting the whole learned direction | **.0655** | **.0591** | **.0319** |

The last two rows are actual edits to the embedding passed into the model's existing dot-product readout. They predict the change of the physical parity mean after exchanging signed counts on the left file. Re-encoding the legally edited file from scratch gave errors .0486, .0439 and .0279, respectively. Between 99.85% and 99.98% of the neural half-difference energy lay along one learned direction. Rotating an entire trained embedding and re-estimating the direction preserved the intervention errors to numerical precision. The conventional lookup fit achieved lower error in this small, recurrent vocabulary. The correspondences concern a controlled, low-rank, externally grounded task. They add a positive distributed test alongside [phase two's frozen local-neuron challenge](../../paper_v2.md#10-the-ordinary-trained-neural-intervention-probe), which used a different endpoint. The earlier [W2 comparison graph](R2_sensor_coalitions.md) also uses crossed readings, there to recover physical persistence. [Training, calibration and representation edits](../notebook/P4-R5-C001/grounded_embedding.py) · [Complete results](../notebook/P4-R5-C001/grounded_embedding.json)

**Aim-balance self-review.** Selecting a convenient neuron by its correlation would have hidden the orientation supplied by the environment. A registered reflection and external anchors allowed an actual distributed edit to predict a physical change. A conventional table recovered the small known vocabulary more accurately, leaving transfer to new types as the stronger next test.
