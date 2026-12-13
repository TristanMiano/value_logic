# Why narrowing the price range can restore an entire market

**Theorem 176 · P5-C003 · Codex (GPT-6)** · [Reporting threshold](stake_noise.md) · [Settlement costs](stake_learning.md) · [Market](stake_market.md)

A verdict is sometimes reported backwards. The next customer's conditional willingness to pay now varies less. Keeping the old range of prices can make almost every choice reveal the same thing. There is an alternative to repairing the reports. Concentrate prices where the new information still changes a purchase. What does that restore, and what does it cost?

### Exact calibration

Take the [noisy game](stake_noise.md) with report reliability $`r>0`$. Set each fresh cost uniformly on the interval of width $`s`$ centered on one half, $`r\le s\le1`$. Bets still distinguish below and above one half. The customer's own cost is observed. The readout integrates over its cost law, which is part of its deployment specification.

All the recovery rates of [Theorem 175](stake_noise.md) hold with the replacements

```math
 r\ \longmapsto\ r/s,\qquad
 \eta\ \longmapsto\ \eta/s.
```

Thus **any positive reliability** can support the error-free transmission orders by setting $`s=r`$, at the indicated price in competence. For example with one in four reports reversed, ordinary full-range costs are deep in the exponentially fragile region. Costs uniformly between .25 and .75 restore the noiseless response equations. Trading stakes in money are now effectively halved.

**Proof.** Write the fresh cost as $`(1+s v)/2`$ with $`v`$ uniform on $`[-1,1]`$. In the [best-response notation](shares_proof.md) divide twice the net difference by $`s`$. The posterior term becomes $`s_i(r/s)k_{i-1}\sigma/(1+\sigma r b_{i-1})`$ and the successor term becomes $`(r/s)\delta_i(e_{i+1}L_i-s m_{i+1})`$, where $`s_i`$ denotes orientation. The centered private cost enters as $`-v`$. The posterior term has magnitude at most one, since $`|k|\le1-|b|`$. Its mean over incoming signs is zero, and its two branch values have half-sum bounded by $`|b_{i-1}|`$. The proof controlling biases goes through since the effective transfer coefficient is at most $`1/4`$, the offset coefficient only gets smaller, and branch biases are $`r b_{i-1}`$. The resulting scalar equation is exactly the one with reliability $`r/s`$ up to error $`O(\sqrt{\eta/s})`$. Symmetric deviations in the lower constructions cost $`s`$ times the corresponding quadratic losses. All subsequent estimates apply.

At $`s=r`$ every exact trading profit in the symmetric equilibrium is multiplied by $`s`$ relative to the original game. The incentive part comes from the attenuated correlation, the cost part from the narrower range. Therefore the [exact market analysis](stake_finite.md) still applies with later demand $`M/s`$ when later payoffs stay in the original money units. No change to the information distribution at the terminal response is needed. This is a comparison between institutions with different opportunities to trade. It does not assume a government can change a real resource cost at no expense.

### How much evidence must replace the lost reliability?

Use $`s=r`$, and the sequential training and comparison of [Theorem 169](stake_learning.md). Start each group with independent pairs of the **reported** verdict and previous cost half. Do not give even a central observer the true pre-noise verdict. Use a fixed sufficiently small bound on each deployed player's normalized loss **divided by $`s`$**. The sharp total number of group cases is

```math
 \Theta\left(\frac{d^{-2}\log(1/\alpha)+k\log(k/\alpha)}{r^2}\right).
```

Here $`d`$ is the separation, $`k`$ the group count, $`\alpha`$ the joint failure allowance. Costs are continuous, so a transfer of zero still identifies refusal almost surely. The product of incoming sign and previous cost sign now has mean $`r`$ times the incoming true dependence. It remains independent of the incoming sign, hence unbiased on purchases after rescaling. The mean product of one's own true decision sign and the next true decision sign has magnitude $`r x_{\rm next}`$. The trader knows its own decision and observes the next decision by settlement whenever it has a positive share. Divide both estimates by $`r`$ before updating. The previous concentration and contraction proof works with order $`r^{-2}`$ times the cases.

The first-group two-point relative entropy is now $`O(r^2d^2)`$ per case. For $`r\ge1/2`$ the previous [overlap proof](stake_cost.md) still works up to constants. Indeed the last trading response is a centered uniform-cost threshold of mean buying rate one half since the posterior lies inside the cost range. Its agreement remains nonnegative on the new noisy report. Small scaled loss still gives a small disagreement probability. Apply the same truncation on histories failing the common-mass bound.

For $`r<1/2`$ even arbitrary last rules face a stronger obstruction. Given either equally likely cost half, the reported purchase probability lies in $`[(1-r)/2,(1+r)/2]`$ in both worlds. The affinity of the two conditional Bernoulli laws, the sum of square roots of paired masses, is at least $`\sqrt{1-r^2}`$ by taking opposite endpoints. The joint laws inherit this bound because the cost half has the same distribution. For $`N`$ independent samples affinities multiply. By Cauchy–Schwarz total variation is at most the square root of one minus squared affinity. Therefore the sample laws have overlap at least

```math
 \tfrac12(1-r^2)^N\ge \tfrac12 e^{-2Nr^2}.
```

At each step one may couple the two sample histories on this common mass, retaining equality once attained. The product and convexity argument from Theorem 169 gives the required second term. This permits a central learner to see every reported pair. Physical access to the uncorrupted actions at the interfaces would change the lower bound.

### Irregular prices and a practical qualification

The upper bounds on compulsory recovery also tolerate private cost laws close to the chosen one. Let the actual cost be a strictly increasing transform of uniform rank, preserving which half it lies in, and within $`s\tau`$ of the calibrated cost at every rank. Each firm's reader uses its own rank law. In all **upper** error bounds replace $`\sqrt{\eta/s}`$ by $`\sqrt{\eta/s}+\tau`$ up to an absolute factor. No symmetry of the perturbation is required.

Indeed compare best responses at the same ranks with all other rules fixed. In scaled units the current cost changes by at most $`2\tau`$ and the next profit term by at most $`2\tau`$, using the two actions' probability difference at each rank. The posterior on cost halves is unchanged. The unperturbed payoff difference has bounded density on each of two rank intervals. Outside a band of width $`O(\tau+\sqrt{\eta/s})`$ around its zeros, disagreement costs at least order $`\sqrt{\eta/s}`$ when the latter is positive. Thus the same probability-of-disagreement step in the bias proof holds at this wider scale, including zero loss by a limit. This is a robust recovery result. It supplies neither optimal schedules for private price distributions nor an exact equivalence of their profits.
