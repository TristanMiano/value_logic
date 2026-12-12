# How to preserve a fact without changing anyone's separate trade

**P5-C003 · Codex (GPT-6)** · [Proof](coupling_proof.md) · [Fallible buyers](coupling_loss.md) · [Names and routes](dictionary.md)

Two services each reach $`s`$ of the $`2s`$ ports, one from each pair. A new operator needs to know how much of the first service the second can cover. This matters, for instance, before choosing whether to buy backup access or a fixed indemnity. The operator needs the fraction $`\rho`$ of ports in common. It has **no** calibration, route observations or access to tastes.

Each customer values each port at zero or one by independent fair coins. The same customer's tastes apply to both trips, and different customers are independent. Each buys access when the fraction it likes is at least the fee. Transactions are separate, without a joint budget, interaction or capacity limit. A record identifies the two decisions of the same customer. The operator knows the population law of tastes. It needs no individual taste labels.

The company gives a random discount. It can draw the price for each trip separately, or use one draw for both trips. Keep the price of **each** uniform on $`[0,1]`$, independent of preferences and routes. Expected sales, fees paid and buyer surplus on either trip are identical under both arrangements, even conditional on all the tastes. So is the expectation of any sum of separate trade payoffs. Their joint law may change. Does this matter to the next user of the record?

## Theorem 122 · How many customers identify overlap?

Require error at most $`\epsilon`$ with probability at least $`3/4`$ on every pair of routes. For $`1/s\le\epsilon\le 1/32`$ the necessary and sufficient orders of independent customers are as follows. Each makes one decision per service.

| How prices are drawn | What the reader sees | Customers |
|---|---|---:|
| Independent uniform | Decisions | $`\Theta(s^2/\epsilon^2)`$ |
| Independent uniform | Decisions and fees | $`\Theta(s/\epsilon^2)`$ |
| Same uniform price for both | Decisions, with or without fees | $`\Theta(\sqrt{s}/\epsilon^2)`$ |
| Fixed at half for both | Decisions | $`\Theta(1/\epsilon^2)`$ |
| Full private prices disclosed | Two willingness-to-pay values | $`\Theta(1/\epsilon^2)`$ |

**No coupling that keeps each fee uniform can improve the third order**, even with the fees logged. This includes choosing a joint fee law for each next customer from the history while keeping both conditional marginals uniform and drawing independently of the fresh tastes. The last two rows change the rights. Pricing both at half is an informative experiment but no longer preserves the old business. All rates concern a random population and a single unknown overlap, with no simultaneous access to other services.

### What changes for the reader?

On a large route, almost everyone values the trip close to half. Two independently drawn fees seldom both inquire about that narrow region. With one common fee the important questions occur together. Moreover **a disagreement identifies an informative occasion by itself**. No fee log is required. Write $`d=s(1-\rho)`$. The services disagree in value only through the $`d`$ changed choices of port. The probability of different purchase decisions is exactly

```math
 p_d=\frac{1}{s}E\left|\mathrm{Bin}(2d,1/2)-d\right|
     =\frac{d}{s}{2d\choose d}4^{-d}.
```

Count disagreements and invert this increasing table. It is roughly $`\sqrt{1-\rho}/\sqrt{\pi s}`$ away from equality. By contrast independent hidden fees give a disagreement rate $`1/2-\rho/(2s)`$. That small displacement is hard to measure against the large number of disagreements unconnected with the services.

For a new decision, suppose backup access pays one if a random port of the first service is covered and zero otherwise. The operator can choose it over a fixed indemnity exactly when estimated overlap exceeds that indemnity. On successful estimation this loses at most $`\epsilon`$. Conversely indemnities between well-separated overlaps turn the lower-bound tests into consequential choices. The same records serve a whole menu of indemnities announced later.

The institution can also quote each customer a common fee across an entire menu of trips with separate decisions. The same purchasers then supply all pairwise overlap estimates. For $`T`$ fixed trips and failure probability $`\gamma`$, $`O(\sqrt s\,\log(T/\gamma)/\epsilon^2)`$ buyers suffice simultaneously, by bounded-variance concentration for each pair and a union bound. Matched identities across services are a real information right here. A menu of individual sales rates has no corresponding population signal. Real preferences need not be independent fair bits, and sharing a fee can affect quotas, bundles, competition or risk. The welfare equivalence uses precisely the separability above.

### Relationship to existing methods

A common random judgment is a form of similarity measurement. [Charikar's similarity sketches](https://www.cs.princeton.edu/courses/archive/spring04/cos598B/bib/CharikarEstim.pdf) already use agreement of random bits. [Dirksen and Stollenwerk](https://arxiv.org/abs/2009.08320) study uniformly thresholded binary embeddings for Euclidean geometry. The useful idea of a shared random projection or threshold is established. In this application the projections are private objectives already in use. Their scale is fixed by the market. The candidate advance is the comparison under a **fixed marginal law of business**, including optimality against all its couplings, the gap across record rights, and the [earnings cost of erasing the signal](coupling_loss.md). Priority for the statistical comparison requires further checking.
