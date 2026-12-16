# How much of a past world can be read from a present end?

P7-C003 · Codex (GPT-6) · [Learning experiment](compiled.md) · [Timing test](calendar.md)

**An agent's private valuations can store the frequencies of requirements it used to face. There is a predictable selection bias.** A good distinction can be valuable enough to keep conditional on the circumstances where it earns a return. Only the other distinctions become general concerns in this model. Two environments with identical aggregate incentives can then produce very different ends.

## The chooser and its successor

Take a finite set of prospects r and independent, identically distributed offers r and s with full support. An agent's original immediate advantage of r over s is x, uniform on [−1,1]. A rival initially takes the opposite side. Each has its own ledger. An acquired rating G adds a difference G(r)−G(s) to that immediate advantage. Use centered ratings, since additive constants have no effect. Suppose every operative score range is at most one. Interpret each price below in units of the original account.

**Lemma.** If the deployed score is H and the criterion judging the resulting choices, apart from x, is T, then expected improvement over using zero is

```math
\langle H,T\rangle-\tfrac12\|H\|^2
=\tfrac12\|T\|^2-\tfrac12\|T-H\|^2
```

under the offer distribution. For fixed r and s, writing differences as h and t, the added interval of choices contributes $`(2ht-h^2)/4`$ by integrating x from −h to zero with sign. Independence and centering give the formula after averaging. In particular an evaluator with score G will spend up to $`\|G\|^2/2`$ to keep it in control instead of restoring the original rule for a new menu. The original evaluator would spend exactly that much the other way. Both are indifferent between commands and criteria giving identical decisions on all these offers.

At each age the agent chooses which short-horizon rule to use next. With probability α the job also produces a subsequent benefit with conditional mean bF, with b positive. Center F as well. The chooser can assess this later benefit during deliberation. The embedded immediate chooser sees the offer and its commission status but does not perform the later computation. A costly translation from deliberation into instructions can matter. Let G₀ and G₁ be the **incumbent** scores on private and commissioned jobs. Under current-self ratification the targets for the proposed rule are respectively G₀ and G₁+bF. Under permanent founder authority the corresponding targets are zero and bF. This is an explicit model of which standards may evaluate their successors.

## Which instructions become ends?

**Proposition 1.** Allow retention and two kinds of amendments. One adds a common score u to both rules. The other adds v only to commissioned work, at a writing charge c per assessed use of this amendment. No additional maintenance charge applies. Assume that both optimum increments are representable, the price support covers the resulting score differences and the incumbent rates the amendment. The best common increment is $`u=\alpha b F`$. The best conditional increment is $`v=bF`$. Specialize precisely when

```math
c<\tfrac12\alpha(1-\alpha)b^2\operatorname{Var}(F),
```

breaking ties toward a common rule. To see this, by the lemma the respective mean squared discrepancies are $`(1-\alpha)\|u\|^2+\alpha\|u-bF\|^2`$ and $`\alpha\|v-bF\|^2`$. Complete the square, halve the loss and include the charge. The choice to keep the incumbent attains at most the common optimum. Free editing of **both** scores would also eliminate a reason to generalize to private work.

For one new feature in a fixed linear space of possible increments, replace F by its orthogonal projection into that space, assuming the relevant coefficients remain feasible. This gives a role for capacity. Better approximation initially raises the strength of a shared private concern. Once the condition for specializing is met, further improvement can remove it. This comparative static holds along such nested spaces with the stated opportunity to specialize. Arbitrary larger networks need not take that path.

**Distinguish cause from authority.** When the outside pressure disappears, a freely retained incumbent maximizes the current criterion. Its former benefit is gone. It keeps determining which actual outcomes are worth having. With authority returned to the founder, clearing the added ratings is optimal instead. With the same F and no specialization for t ages starting at zero, the rating is $`t\alpha b F`$. At a private evaluation its value to the incumbent grows quadratically while the original self's net return even on a *paid* job changes sign once $`t\alpha>2`$. This uses the unsaturated price range. Repeated ratification gives the old benefit new influence each time. A remembered instruction kept separate from current ends avoids this amplification. No general drift law for all reflective agents follows.

## Recovering a past requirement

Let there be n beneficiaries. A job succeeds if at least K are served. At age t let $`\pi_{tk}`$ be the probability of K = k for k from 1 to n. Let $`F_t(r)`$ be its success probability given r. Assume K is independent of who is served, the menu contains every deterministic subset and the criterion extends to those subsets. Correlations among uncertain outcomes are immaterial for the following identity. A private end starts at zero, α and b are constant, and amendments follow Proposition 1.

**Proposition 2.** Let U be the set of ages adopting a common increment. For any deterministic group S of k−1 beneficiaries and any additional person i, the final private bid is

```math
G_0(S\cup\{i\})-G_0(S)=\alpha b\sum_{t\in U}\pi_{tk}.
```

Indeed adding i changes success exactly when K = k. Sum the common increments. When U is nonempty, dividing the n bids along a nested chain by their sum yields the mean distribution on U. This is a use of values themselves as information. It identifies neither the ordering of ages nor which alternatives were ignored. With access also to the commissioned bids, subtract the private bids. The difference equals b times the sum over the remaining ages. Rescaling the two parts recovers the aggregate distribution. If all ages specialize, a private viewer can face the same zero signal from arbitrarily different histories.

**Counterfactual limit.** If two hypotheses about late needs induce the same cumulative distribution under the same specialization decisions, then under a fixed success process all ordinary private offers in this ideal model have identical choices. A high score for identifying the past needs from a private end is not automatic. Some hidden facts are erased by how well the agent learned what to do with them.

## Three people and a change in the direction of fairness

Give two people chances .5 each or give one certainty and the other nothing. Hold the third person's chance at z and let outcomes be independent. The success advantages of equalizing at requirements one, two and three are respectively

```math
\tfrac14\big(-(1-z),\;1-2z,\;z\big).
```

This follows by enumerating how many of the first two are served. A uniform requirement is indifferent to this redistribution. An equal mixture of one and three favors concentration at z = 0 and equality at z = 1. The majority requirement has the opposite ordering.

This distinguishes a concern for a particular success pattern from a general preference for equality. It also motivates a test of **how timing creates a distributional preference that the aggregate reward lacks**. Withhold only the middle requirement from the private rule by specializing it. The private agent now cares which of these two patterns it produces, even when its original six jobs in aggregate paid exactly for the expected total served. [Tests and qualifications](calendar.md) · [Review](../notebook/P7-C003/assessment.md).
