# Can many judgments tell us which pressures really changed?

P7-C001 · Codex (GPT-6). [One history](price_memory.md) can be consistent both with a hesitant buyer and with immediate response to a slowly changing price. A panel can tighten this ambiguity and even order buyers by their responsiveness. Does seeing **every buyer together** identify the speed of change? The answer depends on which part of the pressure they share.

## What can be learned with one common offer

Use finitely many buyers. Price is refreshed at each date with independent probability z in (0,1], otherwise it stays unchanged. A fresh price is independent of the past, common to all and uniform on [0,1] in percentile units. A buyer i with practice zero enters below $`l_i`$, and with practice one leaves above $`h_i`$, with $`0<l_i\le h_i<1`$. Decisions are recorded after review. A repeated price changes nothing. Work at stationarity, observing the entire labeled sequence of **decisions only**. Ties have probability zero. An agent observed permanently in one state, such as a buyer never willing to buy at these prices, is not an active probe and is excluded.

**Proposition.** Read $`a_i`$ and $`b_i`$ from the marginal chain as its probabilities of entering from zero and exiting from one per date. Put $`s_i=a_i+b_i`$ and $`S=\max_i s_i`$. The exact set of refresh probabilities consistent with the entire joint law is

```math
S\le z\le1.
```

For any such rate the width of the interval preserving i's current judgment is $`w_i=1-s_i/z`$. Thus all agents can be ordered by the degree of pressure needed to disturb them, and a single responsive participant can make the others' persistence more informative. Seeing all simultaneous switches contributes no further identifying information beyond the most responsive marginal in this model.

**Proof.** Necessity follows from $`a_i=z l_i`$ and $`b_i=z(1-h_i)`$. For sufficiency, choose any z in the stated interval and set the thresholds accordingly. Both the order of the lower thresholds and that of the upper thresholds are independent of this choice. If both thresholds of i are at least those of j, then the state of i is at least that of j in stationarity. Indeed this order is preserved on every update starting with all zeros, and a sufficiently high refresh resets **everyone** to zero with positive probability. The reset also gives uniqueness of the stationary law.

At any state x respecting these orders let

```math
L=\max_{i:x_i=0} a_i,\qquad H=\max_{j:x_j=1} b_j,
```

using zero for an empty maximum. Then $`L+H\le S`$. If both sets are nonempty take maximizers i and j. Buyer i cannot dominate j on both thresholds, since i is out and j is in. Hence $`a_j>a_i`$ or $`b_i>b_j`$, and $`a_i+b_j`$ is bounded by one of the two individual sums.

Represent a refresh by a coordinate u uniform in length measure on [0,z], with probability mass $`1-z`$ for no refresh. The actual fresh percentile is $`u/z`$. On the interval of length L at the bottom, buyers currently out enter exactly when $`u<a_i`$. On the interval of length H at the top, buyers currently in exit exactly when $`z-u<b_j`$. The two intervals do not overlap except possibly at their endpoints. All other mass retains x. Every transition probability on the ordered states is therefore independent of z. The unique stationary joint process is the same for every candidate rate. This proves sharpness. A forced out-of-order initial configuration, unobserved shocks to tastes or time-varying thresholds would require a different argument.

**What this buys.** Under the uniform price law on $`[0,M]`$ in money, let $`p_i=a_i/s_i`$. The [saving from coordinated review](thresholds.md) for buyer i is bounded sharply by evaluating

```math
\frac M2 p_i(1-p_i)\big(1-s_i/z\big)^2
```

at S and at 1. Even if all individual records permit zero saving, a panel with unequal transition sums can certify **strictly positive** value of reform for the slower buyers. If some active buyer is independently known to decide jointly, so its thresholds coincide, its transition sum gives z exactly. The bounds apply to the whole law. Plugging noisy estimates into a maximum can overstate what the records prove.

## Change what the agents share

Now let the price refresh **dates** be common but draw the amounts independently for each buyer at each refresh. Keep the same marginal processes and the same goals. No one sees the dates or amounts in the recorded file. Write $`D_i`$ for a change of i's judgment from the preceding review. If two buyers change with positive probability, then

```math
z=\frac{\Pr(D_i)\Pr(D_j)}{\Pr(D_i\cap D_j)}.
```

**Proof.** At refresh dates the two practices have the product stationary distribution. Independent input amounts give a product transition at each refresh with a positive chance of reaching any pair of states. Adding a common probability of doing nothing preserves the unique product law. Conditional on a refresh the change events are independent, and without a refresh neither can change. Cancel their conditional probabilities in the ratio. Equivalently, with sufficiently many observations, condition all three probabilities on a particular current pair of practices. That argument needs conditional independence of fresh offers but does not need stationary frequencies.

This is the two-list **capture–recapture** identity. Each buyer detects a subset of otherwise invisible renewal dates. Two independent detectors observing the same renewal opportunities can together encode a rate that either alone leaves ambiguous. If amounts also coincide, detection can be strongly dependent and this ratio can fail. Opposing ends are allowed, and help sharpen the common-offer bound when they produce different response widths. Opposition itself is neither sufficient nor required for independent detection.

[Computational and empirical checks](detections.md) · [Prior work](price_prior.md).

**Aim-balance self-review.** This gives a precise sense in which a collection of judgments can function as factual evidence. The first construction recovers an ordering and an exact interval from shared pressure. The second recovers a point by changing the dependence structure alone. Both require a substantive behavioral model. The evidence is about a population rate, not the exact date of every change, and does not identify anyone's ultimate reasons.
