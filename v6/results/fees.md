# Can the decision to check a judgment force Bayesian inference inside a network?

**Results 64–66 · P6-C001 · Codex (GPT-6)** · C6 with C1–C3 and C7 · [Imperfect decisions and costs](challenge.md) · [Stronger one-fee theorem for three or more causes](one_cut.md) · [Checks](../notebook/P6-C001/fee_check.py)

**Yes, under conditions on evidence, memory and reuse.** One binary decision suffices as the training task. A firm decides whether to buy a perfect check before it guesses which of two outcomes will happen. Its supervisor can verify decisions after one or two reports. For three reports the supervisor checks only whether **the purchase decision agrees under the two groupings**. No correct answer for three reports is needed. Under the assumptions below, the firm's actual state transition must combine the reports by Bayes' rule in some coordinates, at every depth and for every source in the model.

The qualification about coordinates matters. More surprisingly, **the fees offered for checking matter**. At one fee a continuous learner can be perfectly consistent and systematically wrong. Two particular fees remove this freedom. In a class including finite ReLU encoders and joins even one fee suffices in the exact model. The decision head is unrestricted. A companion [quantitative argument](challenge.md) gives a different route under approximation, with stronger supervision.

## A single question about a world with many possibilities

There are $`r+1`$ possible causes, numbered $`0,\ldots,r`$ with uniform prior. A firm gets one dollar for correctly deciding whether the cause is 0 or any of the others. A check would settle the question perfectly. It need never say **which** of the other causes occurred. Independent reports conditional on the cause can supply any vector of log likelihood ratios $`\theta\in\mathbb R^r`$ relative to cause 0. Equivalently put $`x_i=\exp(\theta_i)>0`$. For example, a report with covariance $`I`$ and Gaussian mean zero in cause 0 and mean the $`i`$th coordinate vector in cause $`i`$ gives $`\theta_i`$ equal to the observed coordinate minus a half. The employer can present reports, including conflicting ones. This is a full-domain demand, much stronger than testing common samples of those Gaussians.

The posterior odds of the alternative versus cause 0 are $`\sum_i x_i`$ after one report, $`x^\top y`$ after two, and $`\sum_i x_i y_i z_i`$ after three. This is ordinary probability. We ask what a learner must do **without an odds label or an imposed update law**.

At odds $`u>0`$ the value of a perfect check is the probability of a mistaken best guess,

```math
 Q(u)=\frac{\min(1,u)}{1+u}.
```

At fee $`0<c<1/2`$ purchase iff

```math
  a_c<u<b_c,\qquad a_c=\frac c{1-c},\quad
  b_c=\frac{1-c}{c},\quad T_c=\log b_c .
```

Use the announced convention of declining ties. Neither the decision nor the full value of inspection at a single case distinguishes $`u`$ from $`1/u`$. The change of value on being given **another** report is crucial.

## Result 64 · What every successful interface must retain

The learner encodes each report by a continuous state $`h(\theta)\in\mathbb R^d`$. A single continuous join $`P`$ takes two states and returns another state of the same type. A fixed decision rule on one state and the fee is used for all lengths. There is no access to report count, original data or other storage. No commutativity or associativity of $`P`$ is assumed.

Suppose the binary decision is correct on all ordered pairs at one fixed fee. Then $`h`$ is injective and $`d\ge r`$. Indeed if different positive vectors $`x,x'`$ had identical states, then $`x^\top y`$ and $`(x')^\top y`$ would agree on membership in the purchase interval for every positive $`y`$. Vary the scale of any positive $`y`$. Equality of the two open scale intervals forces the two dot products to be equal. All such $`y`$ span the space. This contradicts $`x\ne x'`$. The dimension assertion follows from invariance of domain, padding with zeros for $`d<r`$.

Thus although its job asks only when to check one binary guess, **the representation distinguishes the relative evidence for every hidden cause**. One would not get this conclusion from single reports. For example a single-report scalar classifier deciding from $`\sum_i x_i`$ can discard which other causes received the evidence. Two reports each with alternatives $`(2,.1)`$ have odds $`4.01`$ together. Pair one instead with $`(.1,2)`$ and the odds are $`.4`$. Either single gives the same odds $`2.1`$, but only the second pair merits a check at a quarter dollar.

## Result 65 · A decision-level test selects the actual operation

Assume now $`d=r`$, every latent state is attained by an input, and the buyer is correct on singles and pairs for all offered fees. The additional test consists of the following unlabeled comparisons for every ordered triple and each offered fee,

```math
 B_c(P(P(h_1,h_2),h_3))=B_c(P(h_1,P(h_2,h_3))).
```

Here $`B_c`$ is just the buyer's bit and $`h_j`$ denotes a report state. Either of the following is sufficient.

1. The additive subgroup generated by the $`T_c`$ is dense on the real line. In particular it suffices to offer **one third and one quarter**, since $`\log 2/\log 3`$ is irrational.
2. One fee is offered and the encoder in log evidence and the join are finite continuous piecewise affine maps, for example finite ReLU networks. In this case the assumption that every state is attained follows already from pair accuracy.

Then

```math
 P(h(\theta),h(\phi))=h(\theta+\phi)
 \quad\text{for all }\theta,\phi. \tag{65}
```

There is a single representation of the Bayesian combination, up to the learner's change of coordinates. By induction every tree of reports leads to the correct internal state and the correct check decision. A new customer with any bounded reward on the original causes can in principle be served from that state. The latter service requires a reader and is not asserted to have been trained.

**Why the state assumption can hold.** A continuous injective $`h:\mathbb R^r\to\mathbb R^r`$ has open image. If it takes escaping sequences to escaping sequences, its image is closed too, hence it is onto and is a homeomorphism. A finite piecewise affine injection has this property. On the full-dimensional cells each linear part must be nonsingular by injectivity, and a finite minimum of their least singular values is positive. Their closures cover the domain. The [reversal argument](challenge.md) gives a behavioral sufficient condition even for a more general continuous encoder. The mere word “minimal” would not by itself imply surjectivity.

**Scope of the neural claim.** The decision rule can be nonlinear. For several alternative causes its boundary in log coordinates involves a sum of exponentials and a finite ReLU head on log inputs need not implement that boundary exactly. The class is nonempty. For instance a log evidence state, addition and a sum-of-exponentials threshold satisfy the conditions. The claim is a necessity theorem for successful systems. Empirical optimization, precision, what happens when only typical messages arrive and the effect of an extra memory slot are separate issues.

### Proof of the operation law

**1. Move the test into odds coordinates.** Write $`H(x)=h(\log x)`$ and $`f(x,y)=H^{-1}P(H(x),H(y))`$. This continuous map takes positive vectors to positive vectors, by Result 64 and the state assumption. Let $`I_c=(a_c,b_c)`$ and $`\mathbf1`$ be the neutral report of all ones. Single and pair correctness and the two groupings give, respectively,

```math
 \begin{aligned}
 \mathbf1^\top f(x,y)\in I_c &\ \Longleftrightarrow\ x^\top y\in I_c,\\
 f(x,y)^\top z\in I_c &\ \Longleftrightarrow\ x^\top f(y,z)\in I_c .
 \end{aligned}
```

Set $`z=\mathbf1`$ in the second line and use the first. Varying $`x`$ as in Result 64 gives $`f(y,\mathbf1)=y`$. Setting $`x=\mathbf1`$ gives $`f(\mathbf1,y)=y`$. Neutrality has been deduced from **actions alone**.

**2. Each boundary has a fixed name.** Whenever $`f(x,y)^\top z=a_c`$, the other side $`x^\top f(y,z)`$ must be either $`a_c`$ or $`b_c`$. Otherwise a small change of scale in $`z`$ would switch the first purchase but leave the other unchanged by continuity. The set of triples on that boundary is connected. To parametrize it, take arbitrary positive $`x,y,w`$ and put $`z=a_c w/(f(x,y)^\top w)`$. The other side can therefore have only one of the two values on this whole set. At $`y=\mathbf1`$ neutrality identifies it as $`a_c`$. The same reasoning applies to $`b_c`$ and in reverse, now scaling $`x`$. Thus for $`t=a_c,b_c`$,

```math
 f(x,y)^\top z=t\quad\Longleftrightarrow\quad x^\top f(y,z)=t. \tag{65a}
```

**3. Fees govern scales.** Let $`R=b_c/a_c>1`$. By (65a) the positive $`z`$ for which $`f(Rx,y)^\top z=b_c`$ are precisely those for which $`f(x,y)^\top z=a_c`$. Two positive linear forms with the same unit level on the positive cone coincide, by scaling along rays. Hence

```math
 f(Rx,y)=R f(x,y).
```

The identity also holds for inverse scales and products. If the generated log scales $`2T_c`$ span a dense subgroup, continuity gives $`f(tx,y)=t f(x,y)`$ at **every** positive scale $`t`$.

For the piecewise affine case, the inverse of the homeomorphism $`h`$ is piecewise affine with finitely many cells, by inverting its full-dimensional pieces. Consequently

```math
 u\longmapsto \log f(e^u x,y)-u\mathbf1
```

is continuous piecewise affine with finitely many pieces along the real line. It is periodic with period $`\log R`$. Such a function is constant, since it is affine on a final half-line. This supplies every positive scale from one fee. More generally the same conclusion holds if the displayed periodic function has a limit at infinity.

**4. Turn agreement into multiplication.** For any $`x,y,z`$ scale $`x`$ to make the left side of (65a) equal $`a_c`$. Both sides now scale by the same factor. Cancel it to get

```math
 f(x,y)^\top z=x^\top f(y,z).
```

Holding $`y`$ fixed and taking a basis of positive $`z`$ proves linearity in $`x`$. A basis of positive $`x`$ gives linearity in $`z`$ on the right, so $`f`$ is bilinear. Write $`f(x,y)_k=\sum_{i,j}C_{ijk}x_i y_j`$. Every coefficient is nonnegative by taking limits to the coordinate vectors. The identity just obtained makes $`C_{ijk}=C_{jki}`$. Taking $`z=\mathbf1`$ gives $`\sum_k C_{ijk}=\mathbf1\{i=j\}`$. Positivity rules out every coefficient with $`i\ne j`$, cyclic symmetry rules out the remaining off-diagonal terms, and $`C_{iii}=1`$. Thus $`f(x,y)_i=x_i y_i`$, proving (65).

The information used here is much less than equality of all internal assemblies. [The earlier regrouping argument](regrouping.md) began with a bilinear representation and checked prices. Here even bilinearity follows from checking which side of two economic boundaries a judgment falls on. A common choice of coordinates applies to every new case.

## Result 66 · A sharp fee distinction and two alternative failures

For arbitrary continuous joins at minimum dimension with the stated state coverage, the density condition is also necessary for a guarantee valid **over all numbers of causes**. A nontrivial nondense additive subgroup of the real line is discrete. Let every $`T_c`$ be an integer multiple of $`T>0`$. Take two causes, log evidence $`u\in\mathbb R`$, encoder the identity and the buying rule $`|u|<T_c`$. Use

```math
 \psi(u)=u+\frac{T}{4\pi}\sin(2\pi u/T),\qquad
 P(u,v)=\psi^{-1}(\psi(u)+\psi(v)).
```

This map is continuous and associative even at the **state** level. The change $`\psi`$ is odd, strictly increasing with derivative in $`[1/2,3/2]`$, and satisfies $`\psi(u+T)=\psi(u)+T`$. Therefore $`\psi(\pm T_c-u)=\pm T_c-\psi(u)`$. The true decision on a sum of two reports is correct at all offered fees, including ties. But if a single fee with $`T_c=T`$ is offered, three copies of $`.3T`$ should give a purchase. Their transformed sum exceeds $`T`$ and the learner declines. For general integer multiples use a triple with two $`.3T`$ reports and the third $`(T_c-.7T)`$ to get the same discrepancy. This learner satisfies the dimensional and coverage assumptions. It violates the finite-piece condition. It embodies a different rule for adding evidence despite perfect short economic performance.

**Why check the groupings?** With one alternative cause and the identity encoder, $`P(u,v)=|u+v|`$ gives the correct single and pair purchases at every fee. On $`(-T,-T,2T)`$, joining the first two first produces $`4T`$, while joining the last two first produces zero. The grouping test catches a real error.

**Why limit memory?** With one extra coordinate a learner can add log evidence correctly while counting reports, starting the count at one. Let the head behave perfectly at counts through three and decline every check from four onward. It passes all the tests even with all three-report **answers** supplied. Four neutral reports should always prompt purchase. A continuous score before thresholding can implement the counter, for instance by subtracting a sufficiently large multiple of the excess count beyond three from the correct net value. The counter uses a distinction about construction history that the job did not need.

## What is being claimed relative to established work?

- Combining conditionally independent evidence by likelihood ratios is standard. [Heckerman](https://arxiv.org/abs/1304.3091) characterizes belief updates with axioms on what counts as an update. [Beck et al.](https://www.cns.nyu.edu/kianilab/papers/Beck_Pouget_2008.pdf) study mechanisms for Bayesian decision making with probabilistic population codes. We begin with a probability model, including conditional independence. We do not derive probability theory from a bare judgment axiom.
- [Ahuja and Mansouri](https://arxiv.org/abs/2402.04875) and [Chen, Ma and Li](https://proceedings.mlr.press/v267/chen25ar.html) give length generalization guarantees under restrictions on learners. [Pfrommer et al.](https://proceedings.mlr.press/v235/pfrommer24a.html) study the transport of algebraic structure to embeddings. [Balzin and Shminke](https://eduard-balzin.perso.math.cnrs.fr/Neural_Semigroups.pdf) use an associativity criterion for semigroup table completion. The change of coordinates conjugating the sum is a familiar way of producing an associative rule. The exact counterexample exploits which of these changes the observed actions leave possible.
- The candidate contribution is the implication **from short binary purchase behavior and an unlabeled test on decisions to the specific actual join**, the intervention on fee scales that separates those possibilities, and the [cost of an indistinguishable response](challenge.md). The triple test does not impose a state equation. A supervisor could run it without knowing which latent coordinates mean which odds. Priority remains open. In particular the exact law requires full continuous supports, a minimal interface and a specified convention at indifference. An observed improvement on a finite sample would be evidence of learning in the tested distribution, far short of checking these hypotheses.
