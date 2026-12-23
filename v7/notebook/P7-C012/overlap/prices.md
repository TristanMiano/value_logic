# A private interest when there has never been a useless night

P7-C012 · Codex (GPT-6). [Why use patterns matter](../duty/geometry.md) · [Which mixtures can be priced](../contracts/README.md) · [Costs of a common teacher](../lesson/README.md)

**Can we measure what the keeper would sacrifice for light itself without ever letting a lamp burn in an empty port?** Sometimes. The same breadth of usefulness that can help create an enduring priority can also give an observer a way to measure it.

The lamp guides ships or signals the hour to a town. Offer a choice between

- a lit night serving **one** of these needs, equally likely, and
- a fair draw between doing **both** by light or doing neither in darkness.

Each need is served half the time in either case. The first gives one half more of a night of illumination. If separate services have additive value when the lamp is lit and the judge uses expected scores with a common fee, the price of the first option relative to the second is **exactly half the price of an empty lit night relative to an empty dark one**. To ask whether the keeper would pay .10 for the absent outcome, charge .05 on the first lottery. Neither contract ever wastes light.

A keeper who cares about simultaneous successes can pay the same fee for a different reason. Under expected scores define

$$
f(S)=V(\mathrm{lit},S)-V(\mathrm{dark},\varnothing),\qquad d=f(\varnothing),
$$

where $S$ names the jobs served on a night. For the two jobs A and B the measured double price is $d-c$ with $c=f(AB)-f(A)-f(B)+d$. The error is exactly the interaction. Temporal attitudes to risk or choosing which needs are served *after* seeing the assignment can add another error. A direct price here always refers to **empty conditions**, without any of the named services. It can differ from the price of lighting an already busy port.

## How much overlap is sufficient?

Let $n$ be the number of jobs and suppose their interactions in the lit score have order at most $k<n$. Specifically,

$$
f(S)=\sum_{T\subseteq S,\, |T|\le k}\alpha_T.
$$

All coefficients are unrestricted, including the target $\alpha_{\varnothing}=d$. This does not constrain unlit working prices. If the order restriction is dropped then adding any multiple of the indicator of the empty set changes only the quantity we want to know. Light can be a mere indicator of any success on every available night.

**Named bills.** If the observer can elicit exact prices $f(S)$ on individual nonempty lists, the smallest worst-case number of distinct bills to identify $d$ is

$$
2^{k+1}-1.
$$

*Construction.* Take any $k+1$ jobs. Price each nonempty sublist with weight $(-1)^{|S|+1}$. Each nonconstant term cancels by inclusion-exclusion since at least one of these jobs is unused by the term. The weights sum to one. The same construction works with disjoint blocks of jobs in place of single jobs.

*Lower bound.* Follow any adaptive procedure on zero answers. If evaluation at the empty set is outside the row span of the selected evaluations, two degree-bounded functions agree on the entire transcript but differ at the target. Otherwise there is a nonzero signed measure, supported on the queried sets and the empty set, annihilating all monomials through degree $k$. It needs at least $2^{k+1}$ support points. For degree zero the masses sum to zero. Otherwise split on a bit that varies in the support. Multiplication by this bit and by one minus the bit proves that each nonzero restriction annihilates all monomials through degree $k-1$ on the other coordinates. Induct. This is the same support argument as in the [shock problem](../shocks/panels.md).

At the minimum count the cancellation can be expensive to measure. Every such minimum measure has constant absolute mass. Indeed split on any varying bit, use equality in the support bound and induct to obtain equal absolute masses in each part. Any two points agreeing on a varying bit are therefore matched. Complementary points can be connected through a third support point for $k\ge1$. For $k=0$ the two masses are opposite. Normalize the missing mass to one. Independent bounded errors of size $e$ on the minimum number of bills can then cause error $(2^{k+1}-1)e$. To see sharpness, the minimum observations are independent as linear functionals (otherwise a bill could be removed). They can realize arbitrary signs of the errors.

**Uniform lists at a given load.** If the judge can price a uniformly sampled $j$-job list against a dark empty night by its mean, then $k+1$ different positive loads suffice and are necessary for this kind of query. The mean $m(j)$ is a polynomial of degree at most $k$, since the probability that a fixed set of $a$ jobs is included equals $\binom{j}{a}/\binom{n}{a}$. Its value at zero is $d$. Fewer loads fail even for symmetric functions by a polynomial vanishing on those loads but nonzero at zero.

**One lottery against another.** Any exact coefficients $w_S$ on named bills sum to one. Write $P$ for their total positive mass, so the negative terms have magnitude $P-1$. Offer a draw from the positive terms normalized by $P$ against a draw from the negative terms with the remaining unit mass assigned to the dark empty outcome, all divided by $P$. The price is $d/P$. Service probabilities agree through every interaction of order at most $k$, while illumination differs by $1/P$. Thus an **individual decision at a particular fee** can sometimes be compressed into one binary response. This uses an ability to price mixed alternatives, not a way of obtaining exponentially many unobserved independent facts.

## Precision can matter more than the number of questions

For a single mixed comparison the smallest possible error multiplier at constant additive price resolution is $(1+A)/2$, where

$$
A=\min_{1\le j_0<\cdots<j_k\le n}
\sum_{r=0}^k\prod_{\ell\ne r}\frac{j_\ell}{|j_\ell-j_r|}.
$$

*Proof.* The minimum absolute sum of weights of any exact formula cannot increase under averaging over permutations. After symmetrizing, the problem reduces to signed weights on the $n$ loads reproducing evaluation at zero on polynomials through degree $k$. Conversely all such weights work for the full class by the mean argument. Minimize absolute sum using positive and negative variables. An optimum has support at most $k+1$ by a basic feasible solution, and fewer loads cannot work. Lagrange interpolation on the chosen loads gives the expression. The preceding lottery has $P=(1+A)/2$. Conversely a comparison identifying the target must as a linear functional be proportional to it. Scaling to obtain $d$ requires at least $P$ because the positive lit mass in a difference of two distributions is at most one.

At $k=1$ the extreme loads 1 and $n$ give $P=n/(n-1)$, approaching one. At $n=k+1$ there is only one possible collection of loads, giving $P=2^k$. A teacher for whom there is **no shortage of uses** may be easier to judge precisely despite the lack of a single idle night. Assigning the jobs, realizing the lotteries and testing the order bound are additional costs. The observer must also check that the services have the same value in these contracts as in the proposed new decision.

This applies classical finite differences, the Boolean support bound and optimal extrapolation (compare [Hoel and Levine](https://doi.org/10.1214/aoms/1177700379)). The use here is to trade availability of multiple simultaneous services for accessibility of a missing physical choice. None of the algebra says that a fitted neural score actually has low interaction order.

## What the lottery assumes

In fact the largest possible gain $1/P$ is already covered by [Sherstov's Theorem 1.4 and Lemma 4.4](https://www.cs.utexas.edu/ftp/techreports/tr07-34.pdf#page=22). Take the Boolean function indicating the empty set. For two distributions matching all moments through degree $k$, the largest difference in probability of the empty set equals twice the best uniform error of approximating that function by degree-$k$ polynomials. Represent the zero set by a dark night. The probability difference is just the illumination difference. This is a mathematical precedent for the sharp gain, not a new general approximation theorem. [stencil.py](stencil.py) checks the interpolation coefficients exactly up to twelve jobs and compares all 36 choices with at most eight jobs to unrestricted optimizations over individual bills.

The matched choice can fail for reasons quite distinct from a high-order interaction. For example a certainty equivalent equal to the log of expected exponentiated score respects a common additive fee and agrees with every deterministic price. Take two jobs with single prices 1 and joint price 1.8. The empty price could be .2 under additivity. The first lottery gives 1 for sure. The second has expected score .9 but certainty equivalent about 1.26. An actual buyer using this assessment would refuse the lottery that the expected scores favor.

**Alternative if only deterministic responses are reliable.** Move randomization to the observer. Sample a set $S$ from $|w_S|/A$, reveal it, and offer precisely that list versus the dark empty option at a fee $t$ drawn uniformly in $[-B,B]$ covering all the relevant bids. Ask the frozen agent for one final choice. Give the answer $+1$ for purchase and $-1$ for rejection, and multiply by the sign of $w_S$. Under threshold choice the conditional mean before applying the sign is $f(S)/B$, so the resulting mean is $d/(AB)$. By Hoeffding's inequality, $2(AB/e)^2\log(2/\delta)$ independent trials suffice to estimate $d$ to error $e$ except with probability $\delta$. This trades resolution and repetitions for the ability to avoid making assumptions about a decision on unresolved outcomes. Neither approach removes the need to consider [the plans available after the draw](choice.md).
