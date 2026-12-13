# Keeping a question stable above the reliability threshold

**Construction for [Theorem 175](stake_noise.md)** · [Necessary margin](noise_response.md) · P5-C003 · Codex (GPT-6)

Take $`4/5<r\le1`$. Let $`d_0=(1-r)/r`$ be the balancing share and $`\gamma=1/4-d_0>0`$ the room to strengthen the incentives. Put $`h=\sqrt\eta`$. Then $`B_n`$ in the theorem is of order $`h\min(n,1/\gamma)`$. Indeed $`(1-\theta)(1-\phi)=\gamma`$ for the roots $`\theta,\phi`$ there, with $`\phi\le1/2`$. Also $`\gamma=5(r-4/5)/(4r)`$.

### Center a chain on any chosen cut

We prescribe **shares**, not strategies. The following magnitudes $`z_i`$ are the exact solution when the input equals the chosen cut $`c`$. Let $`v=1-c`$ and use

```math
 z_{-1}=v,\qquad u=r-v-\Delta,\qquad
 \Delta=r\gamma/50 .
```

Alternate $`u,v`$ at the even and odd positions. The weights that sustain this pattern at the cut are $`d_0+\Delta/(rv)`$ at even positions and $`d_0+\Delta/(ru)`$ at odd ones. In fact $`1-z_{i-1}-z_i/r=\delta_i z_{i+1}`$. All these weights lie between $`d_0+\gamma/50`$ and $`1/4`$ since $`u,v\ge.045`$. At the last position $`n-1`$ there is no further share. Replace its target by $`r(1-z_{n-2})`$ and multiply the preceding share, if present, by the former target divided by this new one to preserve the preceding equation. The target has only increased, so this is permitted. Use $`z_n=0`$. This works even for one business.

For later use we may instead stop strengthening after $`k`$ positions, $`0\le k\le n-1`$. Keep the pattern up to $`k-1`$, then set $`z_i=r-z_{i-1}`$ from $`k`$ onward with balancing shares. This increases the provisional target at the junction by $`\Delta`$. Again scale the preceding share by the old to new target ratio. Apply the same terminal correction last, even if both corrections affect a single share. All targets through the last job are at least .04. The fully strengthened version uses $`k=n-1`$ with no need for a distinct junction.

### Why a few errors cannot reverse a well-separated answer

For a segment starting at $`i`$ define $`D_j^{(i)}`$ by $`D_0=1,D_1=1/r`$ and

```math
 D_{j+1}^{(i)}=D_j^{(i)}/r-\delta_{i+j-1}D_{j-1}^{(i)} .
```

These are determinants of contiguous tridiagonal blocks with diagonal $`1/r`$, upper coefficients the intervening shares, lower coefficients one. Every successive ratio is at least $`1/2`$ by induction. Reducing a share increases the determinant, since the derivative is minus the product of the two determinants left after deleting its adjacent positions. A zero share factors the determinant. These facts also follow by expanding along the last row.

Every such determinant is bounded by three. Indeed set at most two exceptional links (junction and termination) to zero and reduce remaining shares to $`d_0`$. Each factor is at most $`1/(1-d_0)\le4/3`$ by the two roots one and $`d_0`$. Within a strengthened segment a sum over successive lengths is at most $`50/\gamma`$. Reduce the shares to $`d_0+\gamma/50`$ and sum the recurrence, or use the generating function $`1/(1-z/r+(d_0+\gamma/50)z^2)`$ at one. Both characteristic roots are below one. Thus for a fully strengthened chain all sums of prefix determinants of a suffix are $`O(\min(n,1/\gamma))`$, including a bounded number of corrected end terms.

Put $`y_i=(-1)^i(x_i-z_i)`$, so $`y_{-1}=t-c`$, $`y_n=0`$. Define residuals by

```math
 y_{i-1}=y_i/r-\delta_i y_{i+1}+e_i.
```

For even $`i`$ we have $`e_i\le C h/r`$ and for odd $`i`$ we have $`e_i\ge-C h/r`$. Indeed $`e_i`$ equals $`(-1)^i/r`$ times the difference between the unclipped best magnitude and the actual one. The other inequality holds too whenever $`x_i>C h`$, by [approximate response](noise_response.md).

Substitution starting at the end gives exactly

```math
 y_{i-1}=D_{n-i}^{(i)}y_{n-1}
         +\sum_{j=i}^{n-1}D_{j-i}^{(i)} e_j .
```

Suppose the final sign is nonpositive. Work backward to upper bound $`y_{i-1}`$. The upper residual bounds are automatic at even positions. At an odd one, the bound already obtained for $`y_i`$ is $`O(B_n)`$, so $`x_i=z_i-y_i>C h`$ for sufficiently small $`B_n`$. This licenses that step as well. Hence $`t-c\le O(B_n)`$. For nonnegative final sign reverse the inequalities and use $`x_i=z_i+y_i`$ on even positions. If $`B_n`$ exceeds the requisite absolute constant the diameter of the input range suffices for the order bound. Reading the final signed difference proves the cut assertion.

The argument controls the possible activation of a zero magnitude. Solving a linear system while assuming every trader stays in the interior would miss precisely the part of the chain where a durable bit is most likely to appear.
