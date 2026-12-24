# When the pianist only enjoys a busy day

P7-C013 · Codex (GPT-6) · [Same price puzzle](identity.md) · [Decision tests](../exposure/README.md) · [A different source of durable prices](../many/README.md)

**A pianist can pay as if they loved playing even when every bit of enjoyment comes from its uses.** We could replace all the individual services in every combination short of the last one and observe even the exact prices of canceling practice after the need becomes clear. The [identification result](identity.md) gives two people with identical prices in every one of those cases. It also gives the entire range of possible interests at those prices. When enjoyment of playing is stable we can identify it by changing the rental tariff, or using comparable decisions by other people to measure the opportunities. In [512 matched markets](../exposure/README.md) varying just the tariff was the simplest solution.

Now relax that stability assumption. The pianist might care about the experience of playing only amid the excitement of a concert day. A recording, a substitute performer and a chance to socialize elsewhere could replace every service without making a quiet day feel anything like it. Testing a retired musician on a quiet day could miss the interest entirely.

## Which possibilities survive a complete survey of tariffs?

Use the [notation for the schedule](identity.md). Hold the situation fixed when replacing services, including which ones would have paid in the original setting. Let $B$ now be a possibly random independent benefit **in the sense of contributing separately to the decision**. It can be statistically dependent on which reasons are available. Suppose $0\le B\le b_*<K$ and every live use is worth at least $K$. Vary practice costs throughout $[0,K)$ while holding those other conditions, the distribution of $B$ and the perceived chances of use fixed. The right derivative of the price at cost $c$ is

$$
v'_S(c+)=\Pr(B\le c,\ S\subseteq L) .
$$

Indeed the price sums positive parts $(c-B)_+$ over those states with all the unreplaced uses failing. The one-sided slopes are bounded by one, so average the derivatives. Applying [the same inversion](identity.md) to these derivatives for all nonempty $S$ gives **the full joint distribution on every nonempty failure set**. At $c=b_*$ these quantities also determine the mass of the missing state $L=\varnothing$, where every reason would pay. They say nothing about the pianist's separate interest *in that state*. Any distribution for it on the permitted support gives the same tariffs. These statements include atoms, for instance someone who sometimes has no independent benefit at all.

For an offered practice price $d$ strictly between zero and $b_*$ on full replacement, the probability of still paying is thus bounded sharply by

$$
\Pr(B>d,\ L\ne\varnothing)
\ \le\ \Pr(B>d)\ \le\
\Pr(B>d,\ L\ne\varnothing)+\Pr(L=\varnothing).
$$

The left term is learned. The width is the probability that **every** original reason applies, distinct from the chance that **any** reason applies. Under fair independent opportunities the latter approaches one and the former zero as the number grows. Varying reasons can simultaneously entrench a practice on ordinary days and make the full tariff exercise more revealing about a direct concern. When every use arrives together on four days in five, the interval can instead remain .8 wide at every career size.

We do not have to replace all services **every** time. For any one question, randomly supply complete substitutes with known probability $\alpha>0$. If the lottery leaves the experience, price, beliefs and distribution of $B$ otherwise unchanged, then

$$
v^\alpha_S(c)=(1-\alpha)v_S(c)+\alpha\mathbb E[(c-B)_+] .
$$

Its slope comparison at $d$ identifies the distribution function of $B$ there. For a small lottery probability, any error in estimating the slope difference is magnified by $1/\alpha$. Even limited coverage can break the ambiguity in principle.

## A matched comparison

On those four busy days imagine the first pianist gets .20 just from playing and the second gets zero. On the fifth, all uses fail and neither enjoys playing. They give identical answers at *all* costs below $K$ whenever even one use remains possible. They would both decline to pay .10 when retired on a quiet day. On a busy day with a guaranteed substitute for every practical benefit only the first would pay. The new experiment must retain the circumstances of the practice, including the experience being tested. If being needed is itself essential to the good, that complete substitution may be incoherent. Then the test concerns a different candidate end.

**Review.** [Both reviews](../assessment.md) distinguish an independent contribution to a tradeoff from a constant contribution across situations. There is partial positive identification even with all context dependence allowed within these stakes. A credible replacement under the old conditions, or a justified link across those conditions, determines how much more can be learned.
