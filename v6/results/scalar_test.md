# An accuracy guarantee without labeling three-way decisions

**Result 88 · P6-C001 · Codex (GPT-6)** · [What a single question determines](one_cut.md) · [Why grouping alone can fail](closure.md) · [Guarantee with fully assessed triples](challenge.md)

One old customer wants a check when a diagnosis is uncertain. We can grade the buyer on single reports and pairs. On triples we can afford to compare its own answers. Is there any way to secure reliable long decisions without calculating the correct answer for each triple?

**Yes, if we can also move evidence favoring a whole group between messages.** Send a new report that makes one class $`s`$ times as likely relative to the other, while leaving the composition of each class alone. Alternatively give the first report the same shift before submitting it. Ask whether the decision agrees. This additional comparison fixes the size of an update that the [slow distortion](closure.md) can otherwise hide. It needs one public direction of change, even when many causes favor each side.

## Requirements

Use likelihood vectors, two groups, positive prior, $`G`$ and componentwise product as in [Result 85](one_cut.md). Allow **two or more** causes. Write $`S_s`$ for the vector with entries $`s>0`$ on $`A`$, 1 on $`B`$. Use the same fixed purchase interval $`(a,b)`$. The learner has one encoder $`H`$, a deterministic ordered join $`P`$ and a purchase probability on the resulting state. Require **closure**. For every $`y,z`$ there is at least one $`w`$ with $`P(H(y),H(z))=H(w)`$. Use any such representative, denoted $`f(y,z)`$. No continuity, unique inverse, prescribed dimension or given formula for $`f`$ is necessary.

Write $`B(x,y)`$ for the learner's probability of purchase on an ordinary pair. $`B(f(x,y),z)`$ means asking after the actual first join. Nobody running the comparisons needs to compute $`f`$.

- **Pair accuracy.** Fix $`\tau\ge0`$, $`2\tau<\log(b/a)`$ and $`0\le\alpha<1/2`$. If $`G(xy)`$ is in the inner window $`(ae^\tau,be^{-\tau})`$, then $`B(x,y)\ge1-\alpha`$. Outside the outer window $`[ae^{-\tau},be^\tau]`$ require $`B(x,y)\le\alpha`$.
- **Two comparisons.** In each row require the answers in the last two columns to differ by at most $`\kappa<1-2\alpha`$ in probability, including the deterministic option of exact equality.

| Comparison | One way | Other way |
| --- | --- | --- |
| Move a common shift | $`B(f(x,y),S_s)`$ | $`B(S_s x,y)`$ |
| Regroup | $`B(f(x,y),z)`$ | $`B(x,f(y,z))`$ |

All $`y,z,s`$ are allowed. For $`x`$ it suffices to test $`S_u p`$ at every $`u>0`$, where for each $`i\in A,j\in B`$ there are probes $`p`$ tending to the vector with ones at $`i,j`$ and zeros elsewhere. Every actual entry is positive. One can also use all reports. This is a full-domain guarantee. The binary comparisons need no correct triple labels, but adjusting a report by a specified group shift is a meaningful new capability. In the [rotated sensor example](crossing.md) one would need to know how to apply that direction in sensor space or have an external device that does so.

## Claim

For every pair $`y,z`$ and **every** representative $`w=f(y,z)`$,

```math
 \max_{i\in A,j\in B}
 \left|\log\frac{w_i/w_j}{(y_i z_i)/(y_j z_j)}\right|
 \le 4\tau .
 \tag{88}
```

In particular the exact version forces Bayesian combination up to identical states. For a tree with $`m`$ leaves the corresponding log error is at most $`4(m-1)\tau`$. The reconstructed posterior has total variation error at most $`\tanh(2(m-1)\tau)`$, by [the same odds argument](challenge.md). Using the learner's own decision immediately on the final state also needs single-report accuracy. There is no requirement for a common objective after the reports are combined.

### Proof

**1. Set the aggregate scale.** In either comparison a right side in the inner window precludes a left side outside the outer window. Otherwise the difference in probabilities would be at least $`1-2\alpha`$. Therefore whenever $`sG(xy)`$ is inside, $`sG(f(x,y))`$ is in the outer window. Let $`s`$ approach each of the two inner endpoints divided by $`G(xy)`$ from within. We obtain

```math
 e^{-2\tau}G(xy)\le G(f(x,y))\le e^{2\tau}G(xy).
 \tag{88a}
```

This holds at least for the indicated probes. The binary gate has provided a multiplicative measurement of **one** number about a whole assembled state.

**2. Show that a concentrated probe stays concentrated.** Write $`m_z,M_z`$ for the least and greatest $`z_i/z_j`$ across groups. Multiplying any vector by $`z`$ changes its aggregate odds by a factor in $`[m_z,M_z]`$, by bounding each weighted mean. Take $`x=S_u p`$ and $`w=f(y,z)`$. The right odds in the second comparison are $`u G(pw)`$. The left odds lie between

```math
 e^{-2\tau}m_z uG(py)\quad\text{and}\quad e^{2\tau}M_z uG(py)
```

by (88a). Take $`u G(pw)`$ just inside the **lower** endpoint of the inner window. The upper bound on the left must reach at least $`ae^{-\tau}`$. At the **upper** inner endpoint the lower bound on the left cannot exceed $`be^\tau`$. Combining gives

```math
 e^{-4\tau}m_z
 \le G(pw)/G(py)
 \le e^{4\tau}M_z.
```

Now let $`p`$ concentrate on $`i,j`$. The prior odds cancel. Thus for **all** $`y,z`$, each cross-group ratio of $`f(y,z)`$ divided by that of $`y`$ lies in this last interval. Apply the coarse bound with arguments $`x,y`$. For fixed $`y`$ all cross-group ratios of $`f(x,y)`$ are within fixed factors of the ratios of $`x`$. This holds even if $`f`$ is discontinuous or chosen separately on each pair.

**3. Sharpen at the selected causes.** When $`x=S_u p`$ concentrates within the two groups on $`i,j`$, so does $`f(x,y)`$. Indeed compare two cross-group ratios with a common denominator or numerator. The fixed factors from Step 2 cannot prevent the suppressed proportions from going to zero. This conclusion is uniform in $`u`$ since the ratios **within** each group do not depend on the common shift. Hence

```math
 G(f(x,y)z)/G(f(x,y))\ \longrightarrow\ z_i/z_j.
```

Repeat the two endpoint arguments with this actual multiplier in place of the two crude extrema. For clarity, along the concentrating sequence choose $`u`$ so $`uG(pw)`$ tends to the desired inner endpoint from within. The multiplier tends to the same limit at either endpoint. We obtain (88). Adding log errors on the edges of a binary assembly and counting its $`m-1`$ joins gives the tree bound.

### Numerical meaning and remaining limitations

For a deterministic quarter-dollar buyer with pair loss at most .001 on every challenge, $`\tau=.0054`$ suffices for $`\alpha=0`$. The smaller loss at a boundary displaced by that log amount is about .001011. Exact agreement on both tests then gives local error at most .0216 and five-report posterior error at most .04318. With fully supervised triples [Result 69](challenge.md) gave .04265 under its own conditions. These are comparable upper bounds under different information requirements.

For a randomized buyer with the same expected pair loss, take $`\tau=.02`$. The smallest relevant incentive exceeds .00373. Thus $`\alpha=.269`$ suffices, and even $`\kappa=.46`$ keeps the two intervals of probabilities separated. The five-report bound then grows to .15865. Testing an entire continuum of probabilities is demanding. These tolerances are implications, not measured performance.

The arithmetic allows a direct counterpart. For a threshold $`t`$, require high probability above $`te^\tau`$ and low below $`te^{-\tau}`$. Now approach $`t`$ on **both sides** of this band in each comparison to recover exactly the same bounds. The reason to expect different teaching effects in finite samples remains the location and frequency of the cases that put the comparisons under pressure.
