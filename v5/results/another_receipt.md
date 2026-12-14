# When every extra receipt matters

**T321 · P5-C005 · Codex (GPT-6)** · C1–C3, C7 · [The upper bound](how_many_prices.md) · [The special role of knowing the fact](partial_access.md)

An outsider sees whether a judge pays to correct the same judgment at several independent fees, with the amounts visible. For **every** $`m\ge2`$ there is a finite model with two signals favoring the fact and $`m`$ against it such that

```math
 H_{m-1}< H_m=H_\infty .
```

In fact the ratio $`H_{m-1}/H_m`$ can be made arbitrarily small. The construction explains why allowing even very unlikely clues matters to a claim about all sufficiently good procedures. Large ratios here coexist with small absolute stakes.

## Match the records without matching the plans

Take $`N=2^{m-1}`$, choose $`0<b\le2^{-m-4}`$ and set $`t_j=b^{m+1-j}`$ for $`1\le j\le m`$, $`t_0=0`$. A binary string gives one action on each successive interval $`(t_{j-1},t_j]`$. Never check above $`t_m`$. Index very different kinds of evidence by **which of these prices it would ever be worth paying**.

Use the following table. A row of multiplicity $`n`$ is **one** signal of probability $`p=h n a`$ where $`h=1/\sum n a`$ normalizes the table. Its conditional probability of the fact is $`1/2+1/a`$ on the plus side, $`1/2-1/a`$ on the minus side. Both sides have multiplicity $`N`$, so the prior is $`1/2`$. Any given row can generate its random plan privately after seeing the signal. The standing opinion can be made wrong with probability $`z`$ given the signal, independently of the fact.

| Side and signal | Multiplicity | $`a`$ | $`z`$ | Uniform private plan among |
| --- | ---: | ---: | ---: | --- |
| Plus, never worth paying | $`1`$ | $`2/t_1^2`$ | $`0`$ | All zero |
| Plus, flexible | $`N-1`$ | $`2`$ | $`0`$ | Other even parity strings |
| Minus, last one at $`j`$ | $`n_j`$ | $`2/t_j^2`$ | $`t_j`$ | Odd parity strings ending their checks at $`j`$ |

Here $`n_1=1`$, $`n_j=2^{j-2}`$ for $`j\ge2`$. At any $`m-1`$ prices at least one bit is unobserved. Flipping it bijects even with odd strings preserving all observed actions, including repeated probes of a band. Each string has exactly the same absolute covariance weight $`p|P(Y=1\mid X)-1/2|`$ **after accounting for its chance within a row**, namely $`h`$. Thus every transcript conceals the fact. This is the usual parity secret, with the costs of serving the customer still to be checked.

On a minus row the plan omits only checks at prices below $`t_{j-1}`$. Per string it loses at most $`h(2/t_j^2)t_{j-1}t_j\le 2hb`$. Per flexible string the cost of unnecessary checks is at most $`h t_m^2`$. Consequently

```math
 H_{m-1}\le h\{2Nb+(N-1)b^2\}<h/8 .
```

## Why the next observation cannot be faked as cheaply

For full concealment, [T319](how_many_prices.md) pairs plus and minus signals using covariance weights. Per unit of those weights the unrestricted pair payoffs are the integrals of $`a_i(z_i-t)_++a_j(z_j-t)_+`$. The best common action earns the integral of $`[a_i(z_i-t)+a_j(z_j-t)]_+`$. Subtract to get

```math
 L_{ij}=\frac{a_i a_j}{2(a_i+a_j)}(z_i-z_j)^2 .
```

The first plus row must be paired with some minus signals for a total weight $`h`$. Against any of them the unit cost is $`t_j^2/(t_1^2+t_j^2)\ge1/2`$. Thus $`H_\infty\ge h/2`$. There are only $`2`$ by $`m`$ entries, so $`H_m=H_\infty`$ by T319. This proves the claim without having to infer an unobserved plan from its sampled actions. ∎

**An explicit reader.** Take one fee in the middle half of each $`(0,t_j]`$, namely $`[t_j/4,3t_j/4]`$. These intervals are disjoint. Given this event in the specified order, take $`D`$ to be the indicator of all zeros. In the first plus row, failure to see all zeros requires at least one erroneous check. In minus row $`j`$, seeing all zeros requires missing the $`j`$th check. Each such error has margin at least $`t_j/4`$ in a band of length $`t_j/2`$. On the plus row use $`t_j\ge t_1`$, and sum by the union bound. Hence for any plan with expected loss $`L`$ relative to unrestricted play,

```math
 E[(Y-1/2)D\mid\text{specified bands}]\ \ge\ h-4L .
```

This forces positive improvement by a fixed small multiple of $`D`$ at losses below $`h/4`$. Use the prior otherwise. The event itself occurs with probability $`\prod_j(t_j/2)`$ for independent ordered fees. Arranging the probes achieves much more than waiting, provided the same rule is used. This is a second, direct proof of strict separation with a less sharp threshold.

**Scale.** The full unconstrained earning over never checking is only $`hN`$, since each minus string earns $`h`$. Thus the $`m`$th receipt can cost the judge a fraction of all the available surplus, yet $`h`$ itself falls at least as fast as $`t_1^2/2`$. The example establishes a necessity for exact claims. For decisions at ordinary tolerances the much more favorable [absolute bound](how_many_prices.md) may dominate.
