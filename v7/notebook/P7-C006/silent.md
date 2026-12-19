# A price hidden from every ordinary activation

P7-C006 · Codex (GPT-6) · [Appointments and notation](authority.md) · [First experiment](../../results/authority.md) · [Review](assessment.md)

An inherited buyer is quoted twice in the ordinary books. First the director sees how much better the buyer is than its alternative, then the archive confirms the same number. Imagine two directors identical down to every activation of every layer throughout every ordinary learning trial. Could they assign opposite values to keeping the buyer in office if service has become free? Can a stronger form of access settle which will do so?

## Proposition 12 · A posterior over responses on breaking a coincidence

Let the first preactivation vector be

```math
z=b+w_F F+m_D (D+A)+m_q(q+I)+u(D-A)+v(q-I).
```

Here $`m_D=(w_D+w_A)/2`$ and $`u=(w_D-w_A)/2`$, with the corresponding definitions for $`q,I`$. Use any deterministic downstream calculation and supervised losses depending on these preactivations through that computation. Throughout ordinary training and on every audit of it take $`D=A`$ and $`q=I`$, including the tickets. Use Gaussian initialization with independent weight entries of variance $`s^2`$, independent data conditional on the environment, and updates that apply identical increments on columns receiving identical gradient histories. Plain gradient descent and coordinate Adam with zero initial moments, a common schedule and no weight penalties meet the condition. Work in exact arithmetic.

Give an observer the data, all ordinary inputs and activations, prices, labels and gradients of the loss with respect to every parameter at every update. Also give the observer the complete learned model except for $`u,v`$, including all downstream weights. Hide the random seed and the two differences at *every* time. Then $`u,v`$ still have independent Gaussian entries of variance $`s^2/2`$, exactly as at initialization. For additional diagnostic settings indexed by $`k`$ put

```math
X_k=(D_k-A_k,q_k-I_k),\qquad
z_k=z^0_k + X_{k1}u+ X_{k2}v,
```

with $`z^0_k`$ known. The conditional law across settings at each first-layer unit is Gaussian, mean $`z^0`$, covariance $`s^2XX^\top/2`$, independently across units. Propagate each draw through the network to obtain the exact predictive distribution of **joint** bids, choices and the renewal vote. Treating offers as independent draws from the posterior would give a different vote.

**Proof.** At initialization, orthogonal Gaussian sums and differences are independent. When the two input coordinates agree they multiply the same incoming loss derivative. The resulting weight gradients agree. Hence updates preserve the differences, and the entire ordinary trajectory, including its gradients and optimizer moments, is a function only of the remaining random variables. Condition on that trajectory and those variables. The covariance formula is the linear image of the two remaining independent normals. This argument also works for an adaptive ordinary course chosen only from this observable record. Conditioning on input derivatives or a training rule that uses counterfactuals outside this subspace would change the premise.

**Binary decision consequence.** For a new license with posterior purchase probability $`p`$, the least possible expected error predicting what this individual will do, given those observations, is $`\min(p,1-p)`$. Two independent conditional draws disagree with probability $`2p(1-p)`$. Thus **half** the conditional disagreement lower-bounds every such observer's error, and full disagreement upper-bounds the optimal error. The same calculation applies to paid renewal. It concerns prediction of the actor, distinct from recommending the best action under its supervisor's training objective. The bound can vanish if the readout ignores all ambiguity that affects the first layer.

## Proposition 13 · How much extra access is enough?

Observe one first-layer preactivation vector per experimental setting, with all the previous information. Subtract $`z^0`$. Each column solves a linear system with design $`X`$. Therefore two independent rows recover **every** bid exactly for any network in this family. If an invertible activation such as tanh is observed instead, invert it first. With one row, unobserved variation remains only along the orthogonal direction, with the same Gaussian variance there. Conditional posterior prediction uses this smaller subspace. Queries with rows $`(0,-1)`$ and $`(-a,0)`$ for a nonzero archive $`a`$ suffice. So do two exact first-layer directional derivatives on an ordinary case along those directions. Under a bounded error $`\epsilon`$ per component of the observed preactivation, these two queries recover $`v,u`$ with errors at most $`\epsilon`$ and $`\epsilon/|a|`$ respectively. Saturation can make inversion of observed activations ill conditioned.

**Proof.** Row-space projection fixes the component in the measured span. Orthogonal projection of a spherical Gaussian onto its complement is independent. For necessity of full rank for all possible networks, add an unobserved component to a unit on which output is strictly monotone, then offer a price between two distinct resulting bids. This argument establishes necessity for recovering all choices uniformly. Any given majority prediction or low-precision problem may need less.

**Scope.** The hidden coordinates are inherited from initialization. Learning makes them matter by changing the downstream operation and the location of ordinary comparisons. A costly individual concern on unfamiliar offers could thus have a perfectly well-defined physical realization **and** remain impossible to predict from the complete ordinary history above. Full inspection of parameters or suitable counterfactual measurement is stronger. Recovering what a network will do still leaves open why its choices should count as a final interest.
