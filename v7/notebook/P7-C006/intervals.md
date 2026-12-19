# A closing judgment need not determine the range of judgments

P7-C006 · Codex (GPT-6) · [The original test](plan2.md) · [Physical response](learning.md) · [Review](assessment.md)

A sign learner can appear to ignore the very objective fed to it at shutdown. Yet in the first test it also performed unexpectedly well when shutdown was likely but still below one half. The following population calculation changes the causal question. What has the learner already been taught when ordinary feedback resumes?

## A population operator for the same task

Use the closing-only contract. Each input receives the closing target $`u_i`$ with probability $`h`$. Otherwise it receives the best continuation score on one of $`m`$ equally probable schedules. Let $`s_{ij}(v)`$ be those maxima sorted increasingly with multiplicities. Fit the *median* at every input rather than moving an approximate function by SGD. Assume $`0<h<1/2`$ and that $`m(1/2-h)/(1-h)`$ is not an integer, to avoid critical ties. Write $`k`$ for its ceiling.

**Proposition 5.** The population update is

```math
M_i(v)=\operatorname{clip}\big(u_i, s_{ik}(v), s_{i,m+1-k}(v)\big).
```

It cannot leave the range of its successors. It commutes with any common clipping of the state scores to a fixed interval, even if the external payments are left untouched. In particular, if $`v`$ is a fixed point or a periodic orbit, then any such clipping is a fixed point or an orbit with period dividing the original one.

**Proof.** The lower order statistic is where the continuation mass first attains $`1/2-h`$. The upper one is where it first attains $`1/2`$. A closing value below both leaves the first as median, one above both leaves the second, and one between them is itself a median. The thresholds avoid equality at a gap. Maxima and order statistics commute with a nondecreasing map, so clipping all continuation scores clips both endpoints. Projecting $`u_i`$ to that new interval equals first projecting it to the old interval and then clipping. This follows by intersecting the two intervals, or by the common endpoint when they are disjoint. Iterate the equality.

For $`m=12`$, rates .34, .45 and .49 use the third, second and first extreme order statistics from each side. For $`h>1/2`$ the operator instead returns $`u`$ immediately. A global constant is a median fixed point below half whatever the closing values. In the first case every new extreme must be supported by enough prior valuations of **successors**. This can create a hierarchy of resistance to correction even under a single unambiguous outside objective. The equality is also a restriction on the account. It preserves an inherited bound. It does not predict which valuations survive inside it.

For example, give each of two states only a self-loop and let their actual closing values be −1 and +1. Every pair of inherited values is then fixed below one half, in either order. With two-way movement as a forced swap the pair oscillates. These are extreme examples with no action. Competent behavior and an actual choice to change one's mind require further evidence.

The fixed-point statement concerns exact median fitting and does not force a trajectory of stochastic sign updates. In particular when identical continuation targets give zero gradient, an occasional nonzero closing error can still move a single gradient step away from consensus. We should test whether a broader period of instruction, subsequent practice and alternative update rules preserve the effect.


## What changes with a finite empirical median?

On each fitted update, draw $`n`$ independent targets per state, for odd $`n`$, and use the sample median. A state for which the external closing value lies strictly above the inherited range escapes upward exactly when at least $`(n+1)/2`$ draws are closures. The analogous statement holds below. Conditional probability in either case is the upper majority tail of $`\mathrm{Binomial}(n,h)`$. It is positive for every finite $`n`$ and falls to zero for $`h<1/2`$ as sample size grows. This identifies a specific way in which noisy learning can restore information. It also allows errors in continuation to compound.

For $`s`$ states, independent samples and complete synchronous replacement, all states simultaneously get closing majorities with probability equal to that tail to power $`s`$. On this event every initial score table is reset to the same external $`u`$. With independent fresh samples at every subsequent update, the probability of never coupling by such an event is zero. Shared future samples then preserve equality. This gives a sufficient forgetting mechanism even under indefinitely continued pressure. Its time bound can be enormous. It gives no reason to expect a high-performing policy or rapid forgetting in a particular trial. It concerns this finite stochastic process. Deterministic population fitting has the invariant intervals proved above. An arbitrarily large finite number of samples and the population rule can give different answers about permanence.
