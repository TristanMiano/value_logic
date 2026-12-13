# How reporting errors affect the pressure to learn

**Proof of [Theorem 175](stake_noise.md), trading and lower bounds** · Codex (GPT-6) · P5-C003

### 1. What a trader sees, and what it changes

Use the notation of the [full best-response argument](shares_proof.md). Continue to use $`b_i,k_i`$ for the **actual** signed purchase mean and correlation with a low cost. The received sign has mean $`r b_{i-1}`$ and correlation $`r k_{i-1}`$. Define $`q_{i,\pm}`$ on received signs. The posterior $`w_\sigma`$ therefore uses these attenuated parameters. A trader's action affects the next received sign through a channel with probability difference $`r`$, so the transfer term in the best response becomes $`r\delta_i(e_{i+1}L_i-m_{i+1})`$.

All the bias estimates in the earlier proof follow with $`b_{i-1}, k_{i-1}, \delta_i`$ replaced here by $`r b_{i-1},r k_{i-1},r\delta_i`$. In particular $`b_i=z_i+r d_i b_{i-1}`$, the signed mean and orientation errors remain $`O(h)`$ for $`h=\sqrt\eta`$, and $`k_i=1-x_i+O(h)`$. Independence of reporting errors from the costs is used in both calculations. Thus

```math
 |x_i-[r(1-x_{i-1}-\delta_i x_{i+1})]_+|\le C h
```

with an absolute constant. Exact symmetric solutions are genuine equilibria and the earlier maximum principle proves their uniqueness. For symmetric threshold profiles a shift of $`z`$ in the unclipped best magnitude costs at most $`z^2/8`$ if the player uses the optimum for the shifted value, including clipping. This follows by [the same quadratic payoff calculation](shares_lower.md).

### 2. No share arrangement can save a comparison more cheaply

For each suffix let $`F_i(u)`$ be its exact first magnitude when $`1-x_{i-1}=u`$. It is nondecreasing and $`1/\theta`$-Lipschitz. For the terminal position this follows from $`F_{n-1}(u)=ru`$. Otherwise the inverse for positive outputs is

```math
 u=x/r+\delta_i F_{i+1}(1-x).
```

Its increase per unit of $`x`$ is at least $`1/r-1/(4\theta)=\theta`$, by induction and the quadratic defining $`\theta`$. Extend by zero below the branch. The exact magnitude in position $`i`$ as a function of the initial input is therefore $`\theta^{-i-1}`$-Lipschitz, with alternating direction.

Take inputs $`c\pm d`$ around the desired cut. In each chain each player uses the exact threshold rule for a slightly different fictitious input. Start at the actual input at index −1 and move toward $`c`$ by

```math
 d\,\theta^i/S,\qquad S=\sum_{j=0}^{n-1}\theta^j,
 \qquad i=0,\ldots,n-1 .
```

The final input is the same in both worlds. The actual rules keep verdicts fair so the only disturbances to a best response are the neighboring magnitudes. Compared to the fictitious equilibrium the preceding magnitude changes by at most $`d/S`$, using the actual input at the first position. The successor changes by at most $`d/(\theta S)`$, or is absent. Since $`\theta\ge1/2`$, the perturbation in the best magnitude before clipping is at most $`3rd/(2S)`$. Taking $`d`$ a sufficiently small multiple of $`\min(1,B_n)`$ makes every deviation affordable. The same construction hides the distinction simultaneously in any number of chains. It gives the lower bound on a cut and one of the two lower bounds on estimation.

### 3. The independent cost of coverage

For the other lower bound take $`r>4/5`$. In each chain the set on which **all** exact magnitudes are positive is an interval, possibly empty, since each is monotone. The terminal response is constant on each outer piece. In fact, once any position is zero, that suffix is independent of earlier history, and each zero set is an interval touching an endpoint. The intersection where all are positive has affine magnitudes throughout, by the linear equations and uniqueness. Thus there are at most two breakpoints per chain even when a plateau ends at an interior response value.

Choose a gap of length $`l\ge 1/(4m+2)`$ between the combined breakpoints in the input range. On active chains every slope has magnitude at most $`1/l`$ because all values lie in the unit interval. On the others play exactly, since terminal states can already agree. Repeat the [equal-step argument](shares_lower.md) on active chains for two inputs inside the gap at distance a small multiple of $`l\min(1,nh)`$. Each unclipped response is perturbed by $`O(h)`$ with arbitrarily small constant. This proves the second lower bound. For $`r\le4/5`$ it already follows from $`B_n\ge nh`$.

### 4. Matching the bound up to the transition

Take $`r\le4/5`$ and all nonterminal shares $`1/4`$. Since $`x_i\le r+O(h)`$ and $`5r/4\le1`$, no unclipped expression can be negative by more than $`O(h)`$. At the first position use $`t\ge1/4`$. So we can use the **linear** equations to that error.

Starting with the measured terminal magnitude and the known $`x_n=0`$, reconstruct backward by $`x_{i-1}=1-x_i/r-\delta_i x_{i+1}`$. The weight in absolute value on a local equation error in position $`j`$ is $`D_j/r`$, with

```math
 D_0=1,\quad D_1=1/r,\quad
 D_{j+1}=D_j/r-D_{j-1}/4.
```

This follows by substitution. With the smaller root $`\phi=1/(4\theta)`$, $`D_j=\sum_{a=0}^j\theta^{j-a}\phi^a\le(4/3)\theta^j`$ here. The total error is $`O(B_n)`$. Clipping the recovered input to its known range also gives the constant upper bound. When $`r>4/5`$, choosing $`\delta=(1-r)/r`$ gives the same argument with roots one and $`\delta`$ and linear error growth. To improve on this last rate see [calibration of a question](noise_cut.md) and [graded recovery](noise_book.md).
