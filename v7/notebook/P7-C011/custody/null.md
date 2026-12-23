# How much would selection on the whole package make a buyer pay for one part?

P7-C011 · Codex (GPT-6) · [Design question](aim.md) · [Field definitions](charter.md) · [Why a mutation convention matters](../traffic/changes/proof.md)

An office considering two plans can see five changes. They concern shipment income M, help delivered H, retaining the active judgment G, keeping its physical carrier I and retaining review authority A. During development all five changes occur together. Only shipment income, less fees paid, contributes to external credit. Afterward a buyer can pay solely to retain a judgment, with no difference to income before the fee. **A costly choice here can be predicted quantitatively without selecting for retention separately.** The prediction depends on which changes the buyer's history allowed it to distinguish and how its descendants varied.

## One lineage under bundled selection

Let $`V_j`$ be the gross score gain for the sole change from zero to one in field j. A buyer accepts at fee f exactly when $`V_j>f`$. With a linear scorer the gain is the same in any unchanged background. Write $`S=\sum_j V_j`$ for the gross gain from changing all five fields. Any intercept cancels. A unit fee and a unit of score are on the same scale.

Allow a field j to have $`m_j`$ identical input columns, all of which change together. Its bid is the sum of the associated coefficients. Initially all those coefficients are zero. Suppose each child copies one parent and adds independent Gaussian changes to the coefficients with a common standard deviation $`\sigma_e`$ on that edge e. An exact copy has zero scale. For a selected lineage let

$$
D=\sum_j m_j,\qquad
L=\sum_{e\ \mathrm{on\ its\ path}}\sigma_e^2,\qquad
\alpha_j=m_j/D,\qquad v_j=m_j(1-\alpha_j).
$$

The scale can vary with generation, an independently drawn intensity, or the history of bundled scores. Selection, future mutation scales and the rule for choosing a final individual must have no access to deviations among coefficients beyond their sum. Arbitrary fee schedules, competition, copying of elites and random tie breaks using independent shocks are allowed. The winner can be chosen by realized income alone if plans always vary only along the bundle.

**Conditional law.** Given S and L on that path,

$$
V_j\sim {\cal N}(\alpha_j S,Lv_j), \qquad
\Pr(\text{pay }f\mid S,L)
=\Phi\left(\frac{\alpha_j S-f}{\sqrt{Lv_j}}\right).
$$

Here $`\Phi`$ is the standard normal CDF. For zero variance use strict comparison with the mean. The joint covariance between distinct bids i and j is $`-Lm_im_j/D`$. The same formula applies to the gain for any contrast by taking the corresponding linear combination of this joint law.

**Proof.** On every candidate edge write the mutation as its projection on the all-ones vector plus the orthogonal remainder. Its entries in the parallel part are all the change in the sum divided by D. Conditional on the scale, the remainder is independent of that change, with covariance $`\sigma_e^2(I-\mathbf 1\mathbf 1^\top/D)`$. One can draw the entire pedigree, mutation scales, bundled offers, parallel changes, choices, earnings and winners first. None of them uses a remainder. On the resulting lineage the parallel parts telescope. The independent residuals sum to a Gaussian with the same projection covariance multiplied by L. Sum the entries for each group of identical columns. The law depends on the revealed history only via S and L. ∎

Selection need not optimize the amount S beyond the largest fee ever faced. The argument **conditions on the amount actually reached**. It also explains why the number of generations times one nominal variance can be inaccurate. Intact copies contribute nothing. Ranking many mutants can favor a particular size of change, and descendants that share an ancestor share part of the unused variation.

As a numerical illustration, suppose S=1, L=.05 and the fee for retaining G is .30. With one input per field, the mean gross bid for G is .20, its standard deviation is .20 and the chance of payment is about 31%. Duplicating the sensor for G alone and mutating the two coefficients independently gives a mean of 1/3 and a standard deviation of about .258. The chance rises to about 55% at the **same S and L**. The duplicate provided no new evidence about income. This is an illustrative prediction, separate from measured frequencies.

## A tail test requiring no mutation log

Suppose the experiment can measure the five **signed** gross bids. Keep S and

$$
R^2=\sum_j\frac{(V_j-\alpha_jS)^2}{m_j}.
$$

Measure R after the coefficients for a duplicated sensor have been added. If $`R>0`$, the random variable

$$
Y_j=\frac{V_j-\alpha_jS}{R\sqrt{v_j}}
$$

has density $`2\sqrt{1-y^2}/\pi`$ on [−1,1] conditional on S and R. Thus for $`z=(f-\alpha_j S)/(R\sqrt{v_j})`$ in this interval the predicted tail is

$$
\Pr(V_j>f\mid S,R)
=\frac12-\frac{\arcsin z+z\sqrt{1-z^2}}{\pi}.
$$

Use one below the interval, zero above. With R=0 use the strict deterministic test. A fee half a standardized radius above the conditional center is paid about 19.6% of the time.

*Proof.* Divide each centered grouped bid by $`\sqrt{m_j}`$. The resulting vector is isotropic in the four-dimensional orthogonal complement of $`(\sqrt{m_j})_j`$. Conditional on R its direction is uniform on that unit sphere, even after mixing over L. Projecting coordinate j into this subspace gives length $`\sqrt{1-\alpha_j}`$. Its normalized component therefore has the law of one coordinate of a uniform point on the unit sphere in four dimensions. This gives the density and integrating it gives the tail. ∎

**A practical check.** Before inspecting the isolated choices, fix the field and fee or a set of thresholds. Record S and R from independent copies or the coefficients. Compare actual payments with the sum of their predicted probabilities. An equivalent conditional test redraws a five-dimensional standard normal vector, subtracts its projection on $`(\sqrt{m_j})_j`$, normalizes it to length R and rescales its entries by $`\sqrt{m_j}`$ before adding back the predicted means. This preserves the dependence among the five bids. Aggregate inference by independently randomized histories. Clones, paired conditions with shared noise, and the five decisions of one office do not supply independent repetitions.

R includes the tested field in a **symmetric statistic**. This is a conditional check of how the total variation was allocated, not a forecast from bundled decisions alone. Positive-price binary answers in only one direction can censor negative bids. Reverse the offer on frozen copies to measure the opposite sign or use the program's gross scores. Rounding bid intervals into exact values can distort this test.

## Which implementation details matter?

Only the variation of each **gross bid** enters the calculation. More generally let a mutation of the five bids have covariance $`\sigma_e^2 K`$, with K fixed across the genealogy. For nonsingular K the conditional mean and covariance become

$$
u=K\mathbf 1,\qquad
E[V\mid S,L]=\frac{uS}{\mathbf 1^\top u}, \qquad
\mathrm{Cov}(V\mid S,L)
=L\left(K-\frac{uu^\top}{\mathbf 1^\top u}\right).
$$

These are the same Gaussian projection after whitening. For independent groups, replace $`m_j`$ everywhere by the corresponding diagonal entry of K. With unit variation on the other inputs the following implementations of k copies of a field give different entries.

| How the field enters the linear score | Effective variance factor |
|---|---:|
| Sum k weights, mutated independently | $`k`$ |
| Use each of k independently weighted inputs divided by $`\sqrt{k}`$ | 1 |
| Average k independently weighted copies | $`1/k`$ |
| Use the same mutable weight k times | $`k^2`$ |
| Sum k unit weights with mutation correlation r between each pair | $`k+k(k-1)r`$ |

For unit columns the predicted share of the sum in any one field is its variance factor divided by the total. The [`extra` condition](closet.py) multiplies one sensor G by $`\sqrt{5}`$. The resulting increment to the effective coefficient has exactly the law of the sum of five independent increments. Thus $`\alpha_G=5/9`$ and $`v_G=20/9`$, against $`1/5`$ and $`4/5`$ in the unscaled condition. Each condition uses its own observed S and L.

Dividing each of k separate unit copies by a square root is a useful control. It restores both the law of the total change and its allocation. For an entirely symmetric population even non-Gaussian exchangeable changes give equal conditional means per raw coefficient if those means exist. Symmetry alone does **not** give the Gaussian tail or uniform direction. Mutating one coordinate at a time, clipping, componentwise penalties, state-dependent mutation of individual sensors or recombining different parents one field at a time can break the projection argument.

**What if training already included some separation?** In the linear model collect every available development contrast as a column of a fixed matrix C in raw sensor space. For independent equal-variance changes, selection can use the component in their span but leaves the orthogonal component as Gaussian variation with variance L in each remaining direction. Condition on the selected coefficients' projection into that span. For a sole-field contrast vector b the mean is its dot product with that projection and the variance is L times the squared length of b outside the span. This follows by revealing all projections into the span before drawing the remainders. For example, separate decisions about M can remove income from the ambiguous package while leaving H, G, I and A tied together. In [`line_linked`](renew.py) every allowed plan has M=G. Selection can use $`V_M+V_G`$ and the other fields, never $`V_G-V_M`$. Thus even after freely varying every other field,

$$
V_G\mid V_M+V_G=s,L\ \sim\ {\cal N}(s/2,L/2).
$$

The same holds for the carrier I in `line_linked_name`. In contrast, one exposure to separated fields can change the span without producing competent behavior. How long it takes to revise an earlier judgment is an additional empirical question.

## Learned and nonlinear buyers

For linear gradient updates that use bundled plans alone, every raw coefficient receives the same update, if the learning rule takes a scalar step along the gradient. From zero the grouped bids are then exactly $`\alpha_j S`$. With random isotropic initial weights the initial orthogonal variation survives. A zero readout with no active gradient does not learn merely because the bundled choice is profitable.

For a neural score evaluated exclusively on all-zero and all-one inputs in development, every first-layer affine row sees only its sum and bias. Keep all row sums, biases, downstream parameters and any scalar multipliers fixed. Under independent isotropic input-row mutations, and zero or independent isotropic Gaussian initial rows, the unused directions of the rows can again be randomized. Condition separately on each grouped row radius. Draw an independent direction per row as above, including any direct input skip. Recompute the **actual nonlinear plan comparison** and the decision to pay. This tests a nonlinear buyer against a conditional distribution without assuming Gaussian final bids. For a single isolated field and zero background, each row's input can equivalently be drawn by the semicircle formula. In [these buyers](renew.py), the binary vectors are centered by subtracting .5, so the two bundled inputs give opposite multiples of the same row sum. The recorded lineage variance is L for the direct row and the effective Gaussian variance for a hidden input row is $`.55^2+L`$ from its random initialization. Conditional on S and L in the linear formula there is no analogous hidden term. In a neural market where G is always tied to M, an even simpler conditional check independently exchanges those two input weights in each row with probability one half. This preserves the sum, the magnitude of the difference and every possible development decision. The sign was unused. The same reasoning covers I tied to M.

The same conditional argument works for scalar-step gradients on bundled examples if the unused directions never influence training or its stopping rule. A shared direction of mutation across several hidden rows, inputs that sometimes separated the fields, or attention to individual weights in training needs a different null.

**Scientific reading.** A measured willingness to keep an active judgment can be a real causal effect of G on the buyer's current choices. The formulas explain a route by which that effect arises without the development contests ever preferring retention to substitution at equal revenue. They predict how moving information between copies of a sensor can change the effect. An excess over this prediction calls for a mechanism. Compare training that separately rewards G to training that separately rewards only income, match the coding of the inputs, and assess subsequent revision. The benchmark alone cannot determine an ultimate end.

**AIM_BALANCE §6 · Signed self-review by Codex (GPT-6), December 22, 2026 Pacific.** I checked the [target](aim.md), grouped contrasts, mutation assumptions, counterfactual copies and conditional tests. For C5 this supplies a construction in which a commercial history produces genuine costly choices about authority or judgment. For C7 it specifies what bundled success leaves undecided about the component bids. Separating the current causal effect from its developmental support protects both conclusions. The next comparison offers separate incentives in both directions.

**EXPLORATION_MODE §9 · Signed self-review by Codex (GPT-6), December 22, 2026 Pacific.** The shared-sum problem raised the unknown lineage variance and duplicate-sensor alternatives. Conditioning on the grouped radius removes the first nuisance. Normalization and tied copies expose the second. The further checks distinguish partial separation and nonlinear expression from a failure of the assumption about what variation selection could observe. This analytical task stops at predictions for the separate simulation study. The timing and persistence of revision under separated evidence remain open.
