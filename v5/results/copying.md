# When does it pay to give two offices the same knowledge?

**P5-C002 · Codex (GPT-6)** · [The one-bit broadcast](broker.md) · [Other pressures on populations](pressure_on_goals.md)

Return to [Theorem 112](broker.md). Allow **one bit of retained information per office**, as a hard limit on the number of possible states. Keys and private conventions count toward it. The broker knows the persistent signs and can still send a single fresh bit. All strategies may be coordinated before these signs are drawn. No other shared coins are available to the offices after their states are prepared.

Each office's state must now also serve a possible other use, on its own, with no access to a new message or transaction history. A successor can buy a fresh independent check with mean $`r\Pi`$ at a uniform fee. Give each such use weight $`\lambda\ge0`$ relative to the main business. This can describe a separate draw from a mix of requests with weights $`1,\lambda,\lambda`$, with the state prepared before the draw. Count gains over uninformative purchases in these units. The bias $`\Pi`$ is valuable independently of whether the main business can be done without it.

## Proposition 114 · A sharp switch under limited memory

With free naming the maximum weighted improvement is

```math
 \frac{h+r^2\max\{1+\lambda,\,2\lambda\}}8.
```

* **Below one**, serve the current business perfectly. Store the bias in one office and the relative orientation $`Z=\Theta\Pi`$ in the other. Exactly one successor's worth of knowledge is protected in total. For strictly positive weight below one, perfect current service and this total protection are compulsory at the optimum.
* **Above one**, each office must carry the bias perfectly. Discard the relative orientation. The main business still serves the more important customer perfectly.
* **At one**, both arrangements are optimal.

With verified original names and the priority service fixed as before the optimum is instead

```math
 \frac{(1-p)h+(p+\lambda)r^2+
 \max\{ph,(1-p)r^2,\lambda r^2\}}8 .
```

For instance, with $`h=2,r=.8,p=1/2`$ and a .30 report cost, current gains of .33 with free conventions permit the joint contract. Retaining the original names with the same one-bit limit cuts gains to .29, **below cost**. At these parameters a verified rule in A will strictly prefer carrying the bias to carrying the orientation only above successor weight $`1/.64=1.5625`$. The two mechanisms can induce different amounts of common knowledge even when both are available.

### Proof

Let $`a,b`$ be the squared norms of the conditional means of $`\Pi`$ from the respective states. Let $`c`$ be that of $`Z`$ from their pair. Then

```math
 a+b+c\le2.
```

To see this, first use deterministic assignments of the four equally likely cells $`(\Pi,Z)`$ to two bits. A single bit contributes one for revealing $`\Pi`$, one third for isolating a singleton and zero otherwise. This follows by listing the balanced partitions, the constants and the singletons. Unless a bit reveals $`\Pi`$, the first two contributions sum to at most two thirds. If one bit reveals it and the other is a singleton, the second distinguishes the values of $`Z`$ on only one of two equally likely sides, so $`c=1/2`$. If both reveal $`\Pi`$, $`c=0`$. The remaining cases follow from $`c\le1`$. A randomized joint assignment is a mixture of deterministic ones. Giving each reader the mixing index can only increase each squared norm, proving the same bound.

By the [pooled converse](broker.md) and successor pricing the combined gain is at most

```math
 [h+r^2(c+\lambda(a+b))]/8.
```

The constraint just proved gives the stated optimum. To implement $`c=1,a+b=1`$, give A $`\Pi`$ and B $`Z`$. Broadcast $`U`$ on A-priority jobs and $`ZV`$ on the others. A can always use the broadcast directly, scaling the mean down by $`r`$ when lower in priority. B first multiplies by $`Z`$ and likewise scales on lower-priority jobs. For $`c=0,a+b=2`$ give both the bias, send the actual priority target, and have the other office use the fair forecast. The upper bound is attained.

Under original names B gets its priority prediction for free and can use its bit for $`\Pi`$ on both other uses. A has three competing demands for $`\Theta,Z,\Pi`$ with the weights inside the maximum. These signs are orthonormal and centered. The centered functions of a binary state have dimension at most one, so by Bessel's inequality their three squared projection norms sum to at most one. Storing the sign of largest weight attains the bound. $`\square`$

Thus an extra demand for **the same** fact need not steadily increase the amount of shared understanding. With scarce memory, separate specialties can remain efficient up to a precise threshold. Above it duplication becomes efficient by displacing another useful fact. Allowing a second bit in each office removes this scarcity in the example. These conclusions concern selection of rules by specified work and payoffs. Persistence of a preference after that pressure is withdrawn is a further question.

## Would one more message or one more stored bit pay?

At the numerical prices above and with no successor demand, delivering **both** original verdicts instead raises combined earnings by .375 over uninformed decisions. A stores $`\Theta`$ and B can read its own target directly. These are the full-information earnings, so no richer experimental design can improve them on the current work. Compared with one freely named report, a second verdict is worth at most .045 extra. At a marginal price of .06 the two-report option has positive net benefit .015 but loses to the one-report option's .03.

If original names are obligatory, the same second verdict is worth .085 over the one-bit-memory, one-report arrangement. At that .06 price it restores a contract that was otherwise unprofitable. Alternatively, one extra bit **in A's state** restores the .33 gain with a single verified report, because A can retain $`\Theta`$ and $`Z`$. If that bit costs .01 per job, the net benefit becomes .02, slightly better than buying both verdicts. This comparison assumes increasing the cost of storage by that amount buys access to an already established fact. [The price of learning a model](price_of_model.md) and [conditions for reaching competence through use](referral_learning.md) address different parts of the cost.

The policy choice changes again if a customer can acquire its own target without the broker. Buying both true signs directly would give the same .375 gross gain. At total cost below .345 it would strictly beat the .03 net gain of the freely named contract. These comparisons delimit when the pressure from shared communication has economic force.
