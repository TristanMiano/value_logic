# Can a system of mutually reinforcing judgments keep working under permanent pressure?

P7-C006 · Codex (GPT-6) · [Competing accounts](regulation_prior.md)

Imagine three service desks. Starting a repair at one often allows additional repairs at others. A desk registers outstanding requests $`x_i\ge0`$. The system learns which repairs tend to unlock which others. It receives neither an episodic target nor a survival reward. An outsider can measure accumulating backlogs. Local pressure, sensor meaning, learning, scarcity and the scheduling mechanism are all engineered. A direct concern with backlogs or a higher purpose of maintaining the system are live interpretations.

## Two reasons to care what happens to the next desk

Let $`P`$ be a row-stochastic matrix of conditional next desks. Each repair continues with probability $`\gamma`$ up to a cap $`K`$. The expected numbers of service visits from one initiative are the rows of

```math
F=I+\gamma P+\cdots+(\gamma P)^{K-1}.
```

Measure raw work offered, even when a queue happens to be empty. For physical marginal prices $`p`$ the value of starting a repair is $`w=Fp`$. This uses predictions of delivered work, with current prices held fixed. It can price work at an empty destination too highly. The matrix is invertible. Both $`I-\gamma P`$ and $`I-(\gamma P)^K`$ have convergent inverse series for $`0\le\gamma<1`$.

For ordinary response take $`p=x`$. For the feedback response each desk voices its local current demand $`h_i=\min(1,x_i/k)`$ together with a fraction of the concerns other desks send back. With nonnegative respect $`b`$, row-stochastic communication matrix $`A`$ and $`0\le d<1`$, use

```math
z=(1-d)h+dAz,\qquad
p=x+bAz=x+bGh,\qquad G=(1-d)A(I-dA)^{-1}.
```

The update for $`z`$ contracts and $`G`$ is row-stochastic, so the extra credit at any one desk lies in $`[0,b]`$. We can learn both $`P`$ and $`A`$ from the same successful handoffs, then intervene on them separately. This is deliberately a test of an installed capacity for reinforcement. It does not assume that such a rule arises spontaneously.

## Proposition 28 · Stability does not require integrating the local prices

At time $`t`$ observe a random menu of initiatives, with each option offering a nonnegative random service vector $`S`$ with bounded sum $`M`$ and known conditional mean. Menus are iid, service randomness is fresh and the controller maximizes expected $`p^\top S`$ over the menu. New demand $`D`$ after service is iid with mean $`\lambda`$ and finite second moment, independent of history. Update $`x'=(x-S)_++D`$. Suppose some randomized menu rule independent of backlogs offers at least $`\lambda_i+\epsilon`$ in expectation to every desk, $`\epsilon>0`$. Then for **any** adapted credit process with $`0\le p_i-x_i\le b`$,

```math
\frac1T\sum_{t=0}^{T-1}\mathbb E\|x_t\|_1
\le
\frac{(M^2+\mathbb E\|D\|_2^2)/2+bM}{\epsilon}
+\frac{\mathbb E\|x_0\|_2^2}{2\epsilon T}.
```

**Proof.** On any menu the offered service loses at most $`bM`$ in expected $`x`$-weighted service against the comparison, since only the chosen action's added credit has to be subtracted. Expanding squared backlogs, the conditional expected change of $`\|x\|_2^2/2`$ is bounded above by the constant in the numerator minus $`\epsilon\|x\|_1`$. Sum and use nonnegativity. If predicted conditional mean service has worst coordinate error $`\eta`$ uniformly over actions, subtract at most $`2\eta\|p\|_1`$ more for the two forecasts. Thus $`\epsilon-2\eta>0`$ suffices by adding $`2\eta b`$ per desk to the numerator. This does not assert that a finite fitted controller always meets that uniform tolerance.

The proof is a bounded perturbation of standard MaxWeight drift. The analyst's scalar certificate gives a strong reason to take a homeostatic interpretation seriously. Does this mean the controller itself must be *pricing* the decrease of a scalar?

## Proposition 29 · Even ordinal marginal judgments can come apart

In the positive unsaturated region suppose $`p(x)=Jx`$, as here with $`J=I+(b/k)G`$. At an equal positive backlog, $`p`$ is proportional to $`(1,1,1)`$. If

```math
(J_{21}-J_{12})+(J_{32}-J_{23})+(J_{13}-J_{31})\ne0,
```

no twice continuously differentiable scalar cost has a nonzero gradient in the direction of $`p`$ throughout any neighborhood of the point. Even a state-dependent positive rescaling cannot fix this.

**Proof.** All halfspace comparisons of differential service determine a positive ray. For a candidate gradient $`f p`$, zero curl gives $`0=p\cdot(\nabla f\times p+ f\,\mathrm{curl}\,p)=f p\cdot\mathrm{curl}\,p`$, impossible by the displayed condition (the opposite sign convention gives the same test). The multiplier inherits differentiability by taking a ratio of nonzero coordinates. At known cardinal scale symmetry of $`J`$ is necessary and sufficient in this region, by equality of mixed partials and the quadratic cost $`x^\top J x/2`$.

A literal **direct-service** comparison between states $`x,y`$ can quote the integrated pressure for easing $`x`$ into $`y`$ along the straight segment. Here it is exactly $`p((x+y)/2)^\top(x-y)`$. Any observed strictly approved closed walk of these comparisons rules out even a discontinuous strict ranking of the states. This requires the agent to participate in the integral protocol. Merely watching which repair it initiates would not give the same evidence.

**Crucial control.** With $`p=x`$, direct service is priced by the exact cost $`\|x\|_2^2/2`$. Yet $`w=Fx`$ can violate the very same curl test if mistaken for direct prices. Discounted future uses create an apparent circulation. Known delivery converts initiative prices back to $`p`$ and erases that one. In the other direction, any observed price field on initiatives admits many factorizations if we can freely change the physical story. Collect evidence of deliveries or test direct offers. The analogy to the educational comparison is that the same number can refer to quite different objects of judgment.
