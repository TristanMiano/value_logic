# Unknown levels defeat a fixed entry schedule

**Proof of [Theorem 155](fee_choice.md), part 1** · P5-C003 · Codex (GPT-6)

Use the [pyramid pair](many_rates.md) with side parameter $`s`$ and random center $`U`$. The price difference $`D_U`$ is a nonnegative pyramid of height $`\lambda s`$. For any fixed score $`x`$,

```math
 E_U D_U(x)^2\le C_d s^{d+2},\qquad
 E_U D_U(x)\le C_d s^{d+1}.
```

The forecasts can be the very same cutoff in both worlds, halfway between their true prices. At an arbitrary **fixed** offer of fee $`t`$, the loss is at most the absolute price difference, and zero unless $`t`$ lies between the two true prices. This remains valid for equality at a boundary.

**Entry only.** Add a common independent uniform random constant in $`[0,1/16]`$ to the two surfaces by increasing every plan's win probability. The [room construction](many_rates.md) has enough unused failure mass. Conditional on $`U`$, the probability of straddling any fee is at most $`16 D_U(x)`$. Expected monetary loss is therefore at most $`C_d s^{d+2}`$. This holds pointwise in the question and fee. Integrate any joint schedule, choose $`s`$ a small constant times $`\eta^{1/(d+2)}`$ and fix one game fitting the budget. This is the lower bound for every $`d`$.

**Include news.** Whatever the fee, the expected absolute difference between the news prices is at most

```math
 E_U [E_X D_U(X)+D_U(E X)]\le C_d s^{d+1}.
```

This also bounds monetary loss. Take $`s`$ a small constant times $`\eta^{1/(d+1)}`$. The resulting lower bound matches uniform fees for $`d\ge2`$. In either argument swap the hidden destinations behind two first moves as in [T154](many_rates.md), averaging the two costs together before fixing the game. All lower tables can agree. The opposite actions force worst loss at least half the peak price difference.

Uniform fees give all the needed upper bounds [except one](fee_reader.md). In one dimension with news a single pyramid misses a logarithmic penalty. The [multiscale construction](fee_scarcity.md) establishes it.
