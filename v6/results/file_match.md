# Making an answer safe to use again by matching ordinary cases

**Results 259–264 · P6-C003 · Codex (GPT-6)** · [Why this matters](returns_policy.md) · [Economic setting](customers_learn.md) · [Literature](../notebook/P6-C003/reading.md)

A learner can pass a round trip with spectacularly wrong intermediate prices. Suppose we can call it as a service and keep a batch of ordinary files. Can we turn its **average** ability on short questions into a guarantee for longer ones, even if its internal processing is entirely nonlinear?

**Yes, given compatible customers and enough ordinary files.** Ask how much the agent would charge after one step. Find an ordinary file with similar charges. Give the next user *that* file. Enforce one constraint across the batch. Each file is used exactly once. This makes the next network call face exactly the cases on which we know its accuracy. It can be expensive. The answer is a supplied method of organizing trained judgments. It does not establish that a learner spontaneously develops the method.

## 259 · A finite market, arbitrary neural operations

Fix a batch of $`N`$ inputs, equally weighted, with ordinary files $`h_s`$ and true economic vectors $`z_s\in\mathbb R^n`$. A file can include the raw input or just a stored activation. No uniqueness is assumed. A job $`a`$ maps the true vector to $`P_a z`$ with $`\|P_a\|_{2\to 2}\le1`$. We can ask the network for bare bids $`b_s=D(h_s)`$ and for bids after a job $`y_s^a=D(T_a h_s)`$. No linearity, width, smoothness or consistency of the network is required. We need these bids on a subspace of questions $`U_a`$ per job. Use orthonormal coordinates there, let $`Q_a`$ be the projection, and write $`\|v\|_B^2=N^{-1}\sum_s\|v_s\|^2`$ for batch mean square.

For each job, find a permutation $`\pi_a`$ minimizing
```math
 m_a = \min_\pi \left\| Q_a(y^a-b_\pi)\right\|_B,\qquad
                    (b_\pi)_s=b_{\pi(s)} .
```
This uses only answers, costs and the list of relevant questions. It requires neither correct labels nor the true job matrix. Use $`h_{\pi_a(s)}`$ in place of $`T_a h_s`$ when there will be another job. On the last job use the network directly.

Define calibrated RMS errors $`e_{0a}=\|Q_a(b-z)\|_B`$, $`e_a=\|Q_a(y^a-P_a z)\|_B`$ and a property of the batch
```math
 \Delta_a=\min_\pi\left\|Q_a(z_\pi-P_a z)\right\|_B.
```
For example a batch closed under physical relabeling has $`\Delta_a=0`$ if each relabeling permutes the cases with their multiplicities.

Take a fixed word $`a_1,\ldots,a_L`$ and a unit final customer $`u_L`$. As in [246](bills.md), propagate $`u_{i-1}=P_{a_i}^\top u_i`$ backwards. If $`u_i\in U_{a_i}`$ at every step then the final price has batch RMS error at most
```math
 e_{a_L}+\sum_{i<L}\|u_i\|\,(e_{a_i}+m_{a_i}+e_{0a_i})
 \ \le\
 e_{a_L}+\sum_{i<L}\|u_i\|\,[2(e_{a_i}+e_{0a_i})+\Delta_{a_i}].
```
Here error means the difference from $`u_L^\top P_{a_L}\cdots P_{a_1}z_s`$ on each *original* case. In the market of [253](customers_learn.md) multiply the squared bound in the network's units by 12 for lost cents. The right side can be vacuous on a long sequence. The first bound lets us substitute the observed cost of assignment for one of the uncertainties.

**Proof.** Compare the chosen ordinary successor with a true update on each ordinary input. By the triangle inequality through $`y^a`$ and $`b_{\pi_a}`$, its projected discrepancy in batch RMS is at most $`e_a+m_a+e_{0a}`$. Permuting the bare errors preserves their RMS. Substituting a permutation minimizing $`\Delta_a`$ in the matching objective gives $`m_a\le e_a+\Delta_a+e_{0a}`$. Along a word every composition of the assigned maps is a permutation. Thus when the current files are compared to the updates they should produce *on their own contents*, the same RMS bounds hold. Write the final scalar difference as the sum of those one-step discrepancies dotted with the corresponding $`u_i`$, plus the last prediction error. This is an exact telescope. Apply Cauchy–Schwarz to each dot product and then the triangle inequality. There is no regularity assumption on the file's behavior off the ordinary cases. The true law must still describe the uses under composition.

For the first bound one may replace each projected vector error by its actual signed scalar component in the corresponding direction and take that RMS, leaving out the factor $`\|u_i\|`$ for those terms. This matters if many customers were consulted. If every queried subspace is the full space, the corresponding vector inequality follows directly using the true contractions. In either case the output semantics are independent of the algorithm, which can act without knowing the path of true questions.

## 260 · What changes on fresh or selected cases?

The finite bound is transductive. It applies to the batch being served, including an independent batch with its *own* error and coverage terms. Estimation on a different batch requires generalization evidence. Identity of distributions can replace exact closure at population scale. With a standard Borel file space and finite second moments, couple the projected post-job bids to the projected ordinary bids with minimum quadratic transport cost. Sample an ordinary case conditional on its assigned bid, using regular conditional laws. If the incoming case has the ordinary law, so does the next one. The proof above works in RMS over cases and this randomization. A coupling between ideal projected updated and ordinary judgments now supplies the coverage term, zero when their laws coincide. A many-to-one deterministic map need not achieve this coupling.

If words depend on the files, the distribution at a call can change despite each assignment being a permutation. One can still bound each local error by multiplying its ordinary RMS by the square root of the maximum density ratio for the cases reaching that call. Use conditional bounds for a specified chosen word or account for the selection over words. There is no promised average gain for adversarial selection. An operation on beliefs that depends on an omitted correlation can already have the wrong true map before any matching.

## 261 · What is sharp?

- **One local factor of two.** Take two true scalar prices $`\pm1`$, exact ordinary bids, identity trade and post-trade predictions $`-\eta z`$, $`\eta>0`$. Matching swaps the cases and the resulting RMS discrepancy is 2, versus $`1+\eta`$ before matching. Scaling both values removes any absolute lower bound on the training error needed for this ratio.
- **Linear accumulation.** Place the price vectors at the vertices of a regular polygon on the unit circle. The true operation is identity. Let the network always deliver the next vertex. Matching costs nothing. A one-step vector error $`2\sin(\pi/N)`$ becomes $`2\sin(L\pi/N)`$, with ratio approaching $`L`$ as $`N`$ increases at fixed length. A fixed coordinate has the same RMS ratio by rotational symmetry for $`N\ge3`$.
- **Unbalanced nearest neighbors.** Every true price is zero. Bare bids are zero on one exceptional file and $`\eta>0`$ elsewhere. A first job always bids zero. A second bids one on the exceptional file alone. Ordinary RMS errors are at most $`\eta,0,1/\sqrt N`$. Choosing an independently closest ordinary bid after the first job sends every case to the exception, producing RMS one. A permutation gives $`1/\sqrt N`$. Both true jobs are identity. This is a guarantee against a specific distribution shift. On particular data nearest neighbors can work equally well or better.

## 262 · A gap can give indefinite reuse

Suppose there is exact projected closure with multiplicities at every job. Distinct possible projected true ordinary vectors for job $`a`$ differ by at least $`g_a>0`$. If the **maximum** respective bare and post-job errors sum to less than $`g_a/2`$, every minimizing assignment matches exactly the required projected true vector. For a group of identical target vectors every within-group distance is strictly smaller than every wrong distance. The source and destination counts for each group agree. Reassign all mismatched edges inside their groups, keeping correct edges. Any mismatch would strictly reduce the objective under this repair, contradicting minimality. Thus each intervening step is exact on its relevant questions, no matter how long the word. Only the last quote contributes error. This can cover discrete logical questions. It does not turn an average error estimate into a uniform one.

## 263 · Preserving the current bid exactly, with a linear guarantee

A cheaper alternative uses second moments. Let $`\mu,\Sigma`$ be the mean and covariance of ordinary files. Let $`D`$ be an affine reader with linear part $`A`$ and invertible bid covariance $`G=A\Sigma A^\top`$. Replace an incoming file with bid $`b`$ by
```math
                 h^*(b)=\mu+\Sigma A^\top G^{-1}(b-D\mu).
```
It has **exactly the same bids**. This is ordinary least squares prediction of the file from its own bids. It needs no correct labels, is invariant in its answers under invertible affine changes of file coordinates and can be applied independently to each new file.

It is also the unique file minimizing the worst possible absolute error of a subsequent **affine residual** whose RMS on ordinary files is at most one, subject to those bids. The minimum worst error is
```math
                \sqrt{1+(b-D\mu)^\top G^{-1}(b-D\mu)}.
```
**Proof.** Off the affine span, an unconstrained affine residual vanishing on the span can be scaled arbitrarily. On it, write $`h=\mu+\Sigma^{1/2}v`$ with $`v`$ in the range of $`\Sigma`$. After centering and whitening, constants and the coordinates on the range are orthonormal in mean square. By Cauchy–Schwarz, attained by the evaluation vector, the worst error is $`\sqrt{1+\|v\|^2}`$. The minimum-norm solution of $`A\Sigma^{1/2}v=b-D\mu`$ gives the stated answer. This argument is the usual leverage calculation. Its practical use here is to replace an internal file while preserving what all present buyers would hear and controlling sensitivity to the next use.

## 264 · An error rate without unobserved widths

Suppose the true vectors have mean zero and covariance identity, the bare reader is exact, and $`D T_a`$ is affine. Apply 263 between steps. In price coordinates the repaired operation is an affine fit $`B_a z+c_a`$ with
```math
          \|B_a-P_a\|_F^2+\|c_a\|^2\le e_a^2
```
for full questions. Indeed it is the least squares projection of the one-step answers onto the constant and bare prices. The same argument applies to the first operation in RMS on ordinary files, even when its residual has an additional component. For any unit final customer, the RMS error is at most $`\prod_{i=1}^L(1+e_{a_i})-1`$.

**Proof.** Append a constant one to true and fitted prices. The true augmented matrices have operator norm one. The fitted matrices differ in operator norm by at most $`e_a`$. The map from directions to the scalar target after any number of true steps has RMS norm at most one, by the augmented second moment. After the first step the actual versus true map differs in RMS operator norm by at most $`e_{a_1}`$. Each further step takes discrepancy $`d`$ to at most $`(1+e_a)d+e_a`$. Apply induction. Identity updates with one scalar slope $`1+e_a`$ attain the bound. The affine guarantee can be much cheaper than sorting whole batches. With nonlinear responses it is a hypothesis to test.
