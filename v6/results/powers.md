# A price before the job is known can teach probabilities of conjunctions

**Results 23–24 · P6-C001 · Codex (GPT-6)** · C6, C1–C3, C7 · Identification and conditional necessity · [Review market](mixtures.md)

The supervisor has a chance to purchase an inspection contract for the next job. The cost of the job will be announced **after** this purchase and **before** the decision to take it. This timing makes the supervisor issue just one judgment per situation. The critic never sees a price sweep. Does this leave any hope of identifying what the individual verdicts mean?

**Yes, if the success rates vary together across situations in a known class.** In one such class, the way job costs are distributed determines exactly when a single expected return identifies the individual rates as functions of the evidence. A minimal power network then has to use components worth the probability of several successes in a row. It can learn about one job under a random price and thereby evaluate a different contract on a **conjunction** of events. The connection to logic requires new independence assumptions. The existing network computes the powers even without those assumptions.

## 1. One question about an entire distribution of costs

Let $`m\ge2`$ verdicts have fixed positive frequencies $`w_i`$ summing to one. The chance of success given verdict $`i`$ is an affine function $`x_i(s)`$ of the measurements $`s`$ on an open domain. Require the $`m`$ affine forms to be linearly independent **as functions**, counting their constant terms. This is stronger than distinctness and gives variation across cases beyond what [Result 6](mixtures.md) assumed. Put $`\mu(s)=\sum_i w_i x_i(s)`$.

For an integer $`q\ge2`$ let job cost have density $`(q-1)k^{q-2}`$ on $`[0,1]`$, independently of evidence, report and outcome. Equivalently it is the highest of $`q-1`$ independent uniform draws. Take the job on a positive expected advantage at its announced price. The expected benefit of being able to see the verdict before acting, multiplied by $`q`$, is

```math
 F_q(s)=q(q-1)\int_0^1 k^{q-2}G_w(x(s),k)\,dk
      =\sum_i w_i x_i(s)^q-\mu(s)^q . \tag{24}
```

Indeed, integrating $`(z-k)_+`$ against that density gives $`z^q/q`$ for $`0\le z\le1`$. Each hidden term has a prior economic meaning. Given the relevant information, it prices the right to take the job **before the price is revealed**. Unreviewed exercise rights have to be subtracted because only the improvement is for sale.

A second interpretation follows if an entirely different problem offers a dollar for success on **all** $`q`$ conditionally independent repetitions with the same chance $`z`$. Then $`z^q`$ is also its fair price. A contract using one shared random verdict across repetitions differs from one drawing independent fresh verdicts. The first success probability is $`\sum_i w_i x_i^q`$ and the second is $`\mu^q`$. In the repeated problem the scalar $`F_q`$ prices that difference in dependence. Dependence beyond the stipulated sampling, changing chances after success, or different units of settlement can all change the answer. On Boolean chances the conjunction is classical but the constant repeated bit itself conveys no new distinction.

## Result 23 · A sharp degree for these questions

Know the true scalar function on an open set, with the same meanings throughout. The following is the minimum degree sufficient over the independent-affine class.

| Number of reports | Least sufficient $`q`$ | One sufficient density | Degrees of cost density still inadequate together |
| ---: | ---: | --- | --- |
| 2 | 5 | $`4k^3`$ | 0, 1, 2 |
| 3 | 4 | $`3k^2`$ | 0, 1 |
| 4 or more | 3 | $`2k`$ | 0 |

At that $`q`$ a **single** function $`F_q`$ identifies both the frequencies and the conditional rates, up to simultaneous permutation. The number of reports can itself be read within the independent class. Public distinct frequencies name the rates. Without naming information the identification is of the weighted list. For every smaller degree the ambiguity can persist even if all lower moments are given and the distinct frequencies are known. Consequently **no collection** of cost laws with polynomial densities of the inadequate degrees in the table guarantees identification. This statement concerns those averaged questions. Nonpolynomial cost laws and access to the actual cost pose other problems.

### Sufficiency

Homogenize the polynomial by adding a constant coordinate to $`s`$. Values on an open set determine its coefficients and hence its symmetric coefficient tensor. Denote the forms by $`l_i`$ and their mean by $`l_0=\sum_i w_i l_i`$. The tensor is

```math
 T_q=\sum_{i=1}^m w_i l_i^{\otimes q}-l_0^{\otimes q}. \tag{25}
```

Among the $`m+1`$ vectors any $`m`$ are independent, because every frequency is positive. Also the powers $`l_i^{\otimes j}`$ including $`i=0`$ are independent for $`j\ge2`$. In coordinates using the reports as basis, the mean power alone has mixed terms. It follows immediately by flattening one coordinate against all others for $`q\ge3`$ that the matrix rank is $`m`$. This reads the number of reports.

**Established tensor result.** Kruskal's uniqueness theorem, in the higher-order form of [Lovitz and Petrov, Theorem 1](https://arxiv.org/pdf/2103.15633), gives rank $`m+1`$ and uniqueness of the rank-one summands if

```math
 2(m+1)\le q(m-1)+1.
```

The first sufficient integers are exactly the table. This supplies the algebraic uniqueness. A separate argument is needed to recover the normalization of the economic questions, and failure of this sufficient tensor inequality alone says nothing about economic necessity.

**Reading the units.** Each rank-one term yields a single form $`v_i`$ after absorbing the absolute coefficient to the power $`1/q`$ and orienting the form positively at any common interior observation. Each true rate is positive there because a nonnegative affine function vanishing in the interior would vanish identically. The sign of the term after orientation identifies subtraction of the baseline. In exact units the recovered forms are $`v_i=w_i^{1/q}l_i`$ for the reports and $`v_0=l_0`$. Expand $`v_0`$ uniquely in the independent report forms,

```math
 v_0=\sum_i c_i v_i,\qquad
 w_i=c_i^{q/(q-1)},\qquad l_i=v_i/w_i^{1/q}.
```

Thus the original opportunities have a fixed scale. The sign of a utility for a different contract or the choice to use the information remains free.

### An elementary way to find the lines

The following also explains where the recovery is coming from. Work with contractions of (25), meaning linear combinations of slices along selected indices.

- When $`q=4`$ and $`m\ge3`$, contracting two indices gives the space spanned by all $`m+1`$ squared forms as matrices. Independence of the squared forms guarantees the entire space is obtained. Its only rank-one lines are the original squares. A combination of $`j\le m`$ terms with nonzero coefficients has matrix rank $`j`$ by independence. Using all $`m+1`$, the product rank inequality gives rank at least $`2m-(m+1)=m-1\ge2`$.
- For $`q=5,m=2`$, contracting two indices gives the span of the cubes. Flatten each cube as one index against two. For every combination of two or more the squared columns are independent, and the single columns span rank two. Thus again the rank-one lines give the original forms.
- For $`q=3,m\ge4`$, contracting one index gives exactly the space of combinations of the squared forms whose coefficients sum to zero. Indeed the coefficient at the mean is minus the sum of the others and those others are arbitrary. The nonzero matrices of rank at most two are now exactly multiples of **pair differences** of squares, by the same rank inequality since $`m-1\ge3`$. Their column spaces are the two-form spans. Intersect these spans in pairs. Two sharing an index give that line, and disjoint pairs intersect only at zero since four forms are independent.

The recovered power tensors are independent, so scale and sign of the terms follow by linear algebra. This reconstruction allows a reader to use the whole fitted function. It does not infer the actual intermediate steps of an unrestricted learner.

### Why the lower degrees fail

Every polynomial price density of degree at most $`d`$ gives a linear combination of $`F_2,\ldots,F_{d+2}`$ after rescaling. Use distinct positive weights and work on a small open neighborhood of equal rates strictly between zero and one, so all the linear transformations below stay feasible. Take independent rates as the original coordinates.

**Uniform prices.** $`F_2`$ is the variance of the rates. Translating them all by a small common constant preserves it while changing absolute levels. The translated affine forms are still independent.

**Two reports through fourth order.** Write $`w=w_1`$, $`v=w(1-w)`$, $`b=1-2w`$ and $`z=x_1-x_2`$. Direct expansion gives

```math
 \begin{aligned}
 F_2&=v z^2,\\
 F_3&=3v z^2(\mu+bz/3),\\
 F_4&=v z^2\left[6(\mu+bz/3)^2+(1-v)z^2/3\right].
 \end{aligned}
```

Reversing $`z`$ and changing $`\mu`$ to $`\mu+2bz/3`$ preserves all three, even with the named frequencies unchanged. The map is an invertible reflection. The nonzero $`b`$ ensures the mean really changes on a generic case.

**Three reports through cubic order.** Put $`z_i=x_i-\mu`$. On the two-dimensional plane $`\sum_i w_i z_i=0`$ use the squared norm $`Q(z)=\sum_i w_i z_i^2`$ and cubic $`T(z)=\sum_i w_i z_i^3`$. The two observations are $`Q`$ and $`3\mu Q+T`$. Rotate the plane by $`120`$ degrees in the $`Q`$ metric, calling the rotation $`R`$. On the unit circle a homogeneous cubic consists of first and third harmonics by expanding products of three sines and cosines. The third harmonic is unchanged by $`R`$. Hence

```math
 T(z)-T(Rz)=Q(z)L(z)
```

for some linear form $`L`$, by homogeneity. Send $`z`$ to $`Rz`$ and $`\mu`$ to $`\mu+L(z)/3`$. This invertible transformation preserves both observations. It changes the named rates, since the weights are distinct and the rotation is nontrivial. The missing degree is therefore a real ambiguity of **economic** decompositions.

## Result 24 · A restricted neural implementation and stability

Consider the architecture

```math
 N(s)=\sum_{j=1}^{m+1} a_j (u_j^\top(1,s))^q
```

with no skip or extra intercept. At the sufficient degree in the table, any exact fit of $`F_q`$ has to compute the terms of (25), up to permutation, rescaling and the parity convention. This follows from tensor rank and uniqueness, even though training specifies only one real target. A hidden term after rescaling therefore answers both the original exercise-right question and the repeated contract under the independent-repetition interpretation. The network has not been taught how to handle arbitrary dependence or arbitrary heterogeneous conjunctions.

**Stability on a bounded family.** Use a fixed finite dimension, a compact set of true parameters satisfying the independence and positivity hypotheses, a common interior orientation point, and a bounded evidence domain. Suppose the quadratic norm on degree-$`q`$ polynomial coefficients given by the evidence distribution is positive definite (for example the distribution has positive density on an open ball). For approximating networks, require compact bounds on the effective forms $`|a_j|^{1/q}u_j`$. Then for sufficiently small squared prediction error $`\delta`$, aligned and rescaled forms and frequencies can be read to error $`O(\sqrt\delta)`$. The constants depend on the family, evidence distribution and degree. A fixed new conditional acceptance problem with uniform cost then loses $`O(\delta)`$ using these estimated rates after clipping. This is a law for **variation across cases**. It is consistent with the slower [pointwise transfer](transfer.md) at collisions.

**Proof.** Norm equivalence gives coefficient error $`O(\sqrt\delta)`$. Compactness and exact uniqueness first force proximity after finite symmetries. Otherwise a separated sequence with vanishing errors would have convergent subsequences yielding different exact decompositions. A zero term or a duplicate in the limit would contradict rank. Orient near the true forms and retain the appropriate signs.

The differential of the power sum in the effective forms is injective here. After rescaling nonzero coefficients, a kernel element would give

```math
 \sum_{i=1}^m x_i^{q-1}u_i+\mu^{q-1}u_0=0
```

for linear forms $`u_i`$ in the homogenized variables. Complete the $`x_i`$ to coordinates. Mixed monomials involving an extra coordinate and two different $`x_i`$ force the extra-coordinate coefficients of $`u_0`$ to vanish. Write $`u_0=\sum_i w_i b_i x_i`$. For $`q=3`$, inspecting all products of three distinct variables gives $`b_i+b_j+b_k=0`$. With at least four coordinates this implies every $`b_i=0`$. For $`q=4`$ inspect $`x_i^2 x_j^2`$ to get $`b_i+b_j=0`$, sufficient with at least three coordinates. For $`q=5`$ inspect $`x_1^3x_2^2`$ and the reversed monomial to get $`3b_1+2b_2=2b_1+3b_2=0`$. In each case the remaining terms have disjoint monomials and force all remaining $`u_i=0`$.

On the compact true family the smallest singular value is bounded below. Taylor's formula now gives the asserted linear inverse bound on the local distance. For an approximate fit use least squares for the expansion of the negative term in the positive forms, which is stable by independence and compactness. Positive weights stay bounded away from zero. For assignment to external names by distinct frequencies one also needs separation between those frequencies. Integrating regret for a displaced action threshold gives half the squared displacement.

**Relation and scope.** [Chaganty and Liang](https://proceedings.mlr.press/v28/tejasvichaganty13.html) estimate mixtures of linear regressions by recovering moment tensors. The present scalar function is a **difference** of moments because the agent prices information against its previous decision. Only one chosen moment is needed here. The sufficient tensor ranks are established mathematics. The cost-law interpretation, the explicit lower-degree ambiguities within the positive weighted model and the value of a conjunction carried by each necessary component are the candidate additions. An unstructured neural network may evaluate the polynomial by other means. A designed power activation supplies the multiplication, while the assignment of economically meaningful forms is forced by the pricing task within that architecture.

**Self-review.** A uniform job-cost law can give excellent incentives to learn a variance and none to learn the common level. Changing only the timing and distribution of offers can select a much more informative judgment. Total expected value across a rich family of situations can in this sense be a powerful outside reader's language. Neither this algebra nor the use of powers by design establishes spontaneous multiplication in a trained ReLU network.
