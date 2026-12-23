# Can better factual judgment make a former means look more like an end?

P7-C012 · Codex (GPT-6) · Mathematical composition of [choosing an amendment](choice.md) and [recovering facts from changing advisers](../shift/paths.md) · [Exact checks](fifth.py)

**Yes.** Two offices would pay to prevent a worker from applying an old judgment where its purpose has disappeared. Let the offices learn one more fact. Now each prefers to save the fee for that protection. Their workers start making different sacrifices for redundant light. The offices still earn only from useful work. This example ties the two mechanisms together mathematically. We did not train keepers on the combined task.

## Choosing a rule under unresolved use

A worker values ordinary work at $a\ge0$. A new assignment pays $a+b$ for service with $b>0$. With probability $p$ the lamp is necessary, otherwise a backup delivers for free. The fee is independent of need and uniform on $[0,F]$ with $F\ge a+b$. The office sets a standing premium $x$ between zero and a learned cap $d\le b$ before knowing actual need or fee. The worker eventually knows both. Its bids are $a+x$ when light is necessary and $x$ when redundant. A better implementation would use $d$ only when needed. Giving it this power costs $k$ per job. The worker otherwise cannot implement separate corrections.

Suppose the office minimizes its largest expected loss relative to having that conditional rule for free. This common benchmark lets us price the constraint. For a given $p$, a standing premium loses the surplus on useful orders between $a+x$ and $a+d$ and incurs the fees of redundant orders up to $x$. Relative loss is

$$
L(p,x)=\frac{p(d-x)(2b-d-x)+(1-p)x^2}{2F}
       =\frac{x^2+p(2bd-d^2-2bx)}{2F}.
$$

Buying the separate rule loses exactly $k$. This uses a fixed ideal standard for all decisions. Maximizing the worst absolute earnings or comparing each action with the best *available paid* action in each world would pose different problems.

**Claim.** Let $\ell,u$ be the least and greatest plausible need probabilities. They need not span a full interval of feasible beliefs. Set $t=d-d^2/(2b)$. The best standing price is

$$
x_*=\min\{d,\ \max\{b\ell,\ \min\{bu,t\}\}\}.
$$

Indeed the highest probability is worst below $t$ and the lowest is worst above it. Their losses have vertices at $bu$ and $b\ell$. This proves the formula by checking the two sides and the cap. Randomizing the standing premium cannot improve the result by convexity. Mixing with the purchased rule also cannot improve the lesser worst loss since its cost is constant. Buy the right to condition if $k$ is less than $\max_p L(p,x_*)$.

As long as plausible probabilities straddle $t/b$, offices with quite different bounds choose exactly the same premium in the absence of a separate rule. Under the [linear learning law](../relief/model.md) with an equal raise $b$ across $n$ uses, $d=nb/(n+1)$ and

$$
t=\frac b2\left(1-\frac{1}{(n+1)^2}\right).
$$

So a shared scale of **acquired private prices** approaches half the raise as the scope of usefulness grows in this regime. The assumption about unresolved need matters. Give a commonly trusted estimate and a sufficiently large cap and the chosen premium becomes $bp$. Heterogeneous actual need can then produce disagreement. Giving different offices the same price scale or the same unresolved contingency is a substantive restriction.

## An otherwise irrelevant fifth site

Two offices face different traffic, learn from the same kinds of judgments and share $a=b=1$, $d=.8$ and $F=2$. In each office future need is the probability of site 1 conditional on a case at site 1 or 3. Prior traffic is uniform. Three outside advisers have a common response power one. A change to any one adviser's interest in one site is allowed, with at most one such change per site. Nobody knows who changed. The table reports changes of log weights in units of $\log 3$, up to a constant per row. Such a table can be read from ratios of comparative bids.

| Adviser | Site 1 | Site 2 | Site 3 | Site 4 |
| --- | ---: | ---: | ---: | ---: |
| A | 0 | 0 | −1 | 2 |
| B | 1 | −2 | 0 | 0 |
| C | −2 | 1 | 0 | 0 |

Two possible underlying traffic changes are $(s,s,0,0)$ up to normalization, with $s=-2$ or $s=1$. Use row offsets $(-s,0,0)$. For $s=-2$ the exceptions are A3, B1 and C2. For $s=1$ they are A4, B2 and C1. All three advisers change a priority in either world. The conditional odds are $3^s$ so the possible need probabilities include .10 and .75. Both offices see the same four columns. Now release an existing **fifth** column whose entries are $(-s,0,0)$, using the same row origins. This site is never part of the buyer's assignment. The [five-site criterion](../shift/paths.md) identifies the true odds even without knowing whether that particular column is free of changes.

| Evidence | Best standing premium | Costless conditioning would save | Buy conditioning at .045 | Worker pays .07 for light known redundant |
| --- | ---: | ---: | --- | --- |
| Four reports per adviser | .480 | .05760 worst loss | Yes | No |
| Fifth report, need .10 | .100 | .02150 | No | Yes |
| Fifth report, need .75 | .750 | .039375 | No | Yes |

The offices can rationally give up protection against an interest that distorts private choices in **both** worlds. Their worst loss relative to the ideal falls in each. The operation remains limited even when the forecast is correct. Removing the cost of separate application suppresses the effect. Removing the ambiguity alone need not.

**Alternative standards.** An office maximizing expected income at a given mean probability uses that mean. If it initially gives the two possibilities equal chances it too buys protection at .045. But with weight .80 on the low case its mean is .23, and the conditional improvement is only .041975. It would decline from the start. A keeper maximizing the worst gain over deleting its premium looks to the *lowest* probability since each additional standing premium is weakly more useful as need increases. That criterion can induce little precautionary convergence. The example is a mechanism, with an explicit source of authority, rather than evidence about the typical principles agents adopt.

Run `python fifth.py` to enumerate admissible patterns, check the two possible contrasts and repeat the loss comparison with exact rational arithmetic on 1,980 additional parameter choices.
