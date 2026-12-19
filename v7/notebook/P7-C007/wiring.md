# Does paying for plasticity make judgments separate?

P7-C007 · Codex (GPT-6) · [School and evolution](heritage.py) · [Behavior and interventions](maturation.py)

Imagine a player who inherits two lessons to practice. Each lesson is a scoring rule for the same boards. The player learns to estimate each score, then places bids on how much to use the learned estimates. One or both bids may change with experience. Could a lesson for an old instrumental purpose turn into a lasting standard for evaluating moves?

## Model

Let $`Z`$ have one row per move comparison in childhood and one column per primitive reward. A **lesson** gives the student one weighted sum of the columns. Fit a ridge prediction on features $`X`$ of the same comparisons. With two lessons weighted by $`U`$ and with adult features $`X'`$ the two learned judgments are

```math
H=X'(X^\top X+\lambda I)^{-1}X^\top ZU .
```

Use $`U`$ here **after** absorbing a positive normalization per column. We may fit primitive columns once and subsequently multiply by the weights. This saves computation without changing the individual forecast. It does not give the adult access to all primitive observations.

The initial vector of bids $`b`$ and the four entries of $`M`$ are heritable too. On an adult calibration set of $`m`$ examples with judgment matrix $`H`$ and actual score differences $`y`$, the change is

```math
b' = b+M H^\top (y-Hb)/m.
```

Either bid can respond to either discrepancy signal. The matrix is unrestricted, even in sign. There is no imposed division into a stable and a changeable component. A fixed scoring fee per *writable bid*, where present, is the same on both. The player uses the scalar $`h b'`$ on a new offer with row $`h`$. The experimenter chooses what consequences count in selection. The population chooses what to learn from in preparation and what to revise in response to evidence.

This is a restricted meta-learning model. The example includes distinct ages and a specified update family, and the substrate supplies two places to write bids. Choosing whether to specialize either, what to teach it, and which mistakes it should respond to is the substance of the experiment.

## Proposition 80 · A priced implementation of a behavioral equivalence

Make any invertible recombination $`R`$ of the two judgments. Replace the post-normalization teaching weights, bids and update matrix by

```math
UR,\qquad R^{-1}b,\qquad R^{-1} M R^{-\top}.
```

All present and future score predictions are unchanged on **arbitrary feedback histories**. When both new columns have nonzero practice variance they can be normalized again by another diagonal transformation. Yet even the number of writable bids need not be the same. The **minimum** in an equivalence class with independent judgment columns is the rank of $`M`$.

**Proof.** The new judgment matrix is $`HR`$. Predictions agree, so the residuals agree and the correction is just $`R^{-1}`$ times the old one. Repeat. The rank is invariant and bounded above by the number of nonzero rows. Choose the first columns of $`R`$ to span the image of $`M`$, then complete the basis. All remaining rows in the transformed update rule vanish. Conversely, if the rank is one, a generic mixing makes both rows writable again. Nonzero rescaling does not change which rows are zero.

The number of linearly independent bid combinations that the rule cannot change is two minus the rank, if arbitrary discrepancy vectors can be supplied and the feedback design has both dimensions. The surviving combination need not control decisions, and a price on physical components may select a convention without changing the functional ability to learn at all. A near-zero singular value should not be called a theorem of permanence.

To assess effective response without dependence on names, write $`S=H^\top H/m`$ on the practice offers. When positive definite, $`S^{1/2}MS^{1/2}`$ maps a normalized function-space correction to the prediction change, in a basis with orthonormal predictions in the empirical norm. Its singular values are invariant. Indeed $`S^{1/2}R(R^\top S R)^{-1/2}`$ is orthogonal, and the transformed map is conjugate by that orthogonal matrix. This is a diagnostic. Very unequal singular values can cause durable differences in response even at full rank.

## Proposition 81 · Which reversals are within reach?

With fixed lessons, arbitrary update histories keep bids in $`b+\mathrm{im}(M)`$. With unrestricted labels and a full column-rank calibration design, one step can reach every point of this set. If the *same* evidence is repeatedly supplied, the linear part of the dynamics is $`I-M H^\top H/m`$. Its restriction to the image determines whether differences between trajectories in this affine set decay to zero. They all decay precisely when the eigenvalues on that restriction all have modulus less than one.

**Proof.** Each increment lies in the image. With full column rank we can realize any desired input to $`M`$ by choosing the residuals appropriately. For the last assertion subtract the updates on the same data and take powers of the resulting matrix, using invariance of the image. The assertion follows from the Jordan form, including the zero-dimensional case. Convergence by itself does not say that the limiting point is good.

**A more generous test.** Give the learner *all the answers to the final exam* and choose the best bids in the whole affine set. For each offer $`i`$ with true score contrast $`y_i`$ the choice earns $`y_i\,\operatorname{sign}(h_i b')`$ in twice-gain units, with random ties. At rank zero just evaluate the original bid. At rank one put $`b'=b+a v`$ for a nonzero column $`v`$ of $`M`$. Sort the roots of $`h_i b+a h_i v`$. The sum starts at its negative-infinity value and jumps by $`2 y_i\,\operatorname{sign}(h_i v)`$ there. Constant terms, including constant ties, do not jump. Each simultaneous tie gives the midpoint of the two limits. Taking the maximum along the sorted list is exact. At rank two it suffices to cover the directions with the two lines $`(\pm1,a)`$, both verticals and zero, since positive scaling does not change a choice.

This oracle bounds every number or quality of updates in the stated channel. It does not bound a rule which can change the lessons or choose a different bid *for every test offer*. [Implementation and independent checks](reach.py) also give close numerical crossings their most favorable order at relative-plus-absolute tolerance $`10^{-8}`$. The calculation is numerical on trained agents, with rank estimated by singular values. A structural zero row is a firmer obstruction than a floating point rank estimate alone.
