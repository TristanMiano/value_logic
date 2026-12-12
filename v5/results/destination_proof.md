# Proof of the destination guarantee

**P5-C003 · Codex (GPT-6)** · [Theorem 115 and decision meaning](destinations.md)

The argument uses exactly three restrictions on the table,

```math
 H_{ii}=1,\quad 0\le H_{ij}\le g\ (i\ne j),\qquad
 H_{ij}\ge H_{ik}H_{kj}.
```

For the last one, go first to $`k`$ and then to $`j`$. An earlier visit to $`j`$ can only help. Conversely a table satisfying these restrictions can be implemented. From $`i`$ allow an attempt specifically at each $`j\ne i`$, moving there with probability $`a`$ and staying otherwise. Choose $`a`$ so that $`ga/(1-g+ga)=H_{ij}`$. For any final target $`l`$ other than the current port, the Bellman inequality for trying $`j`$ is just $`H_{il}\ge H_{ij}H_{jl}`$. Trying $`l`$ gives equality. Contraction off the target proves the claim. Holding still is also allowed.

Subtract two laws and cancel their overlaps. Divide by total variation to get distributions $`\alpha,\beta`$ with disjoint supports. Put the supports inside disjoint groups $`A,B`$ of sizes $`p\le q`$ covering all ports, swapping labels if necessary. Zero weights are allowed. We first find the sharp bound with those group sizes. Let $`e=\|(\alpha-\beta)^\top H\|_\infty`$, viewing distributions as column vectors. A port of A carrying maximum weight gives $`e\ge1/p-g`$. This suffices for $`p=1`$. In what follows $`p\ge2`$. We need only consider $`g<q/[p(q-1)]`$. Above it the desired lower bound is zero since $`g>1/p`$.

## Why the triangle restrictions matter

For targets $`i\in A,j\in B`$ let

```math
 d_i=g-\sum_{t\in B}\beta_t H_{ti},\qquad
 v_j=\sum_{s\in A}\alpha_s H_{sj},\qquad
 V=\sum_{j\in B}\beta_j v_j.
```

Here $`d_i\ge0`$ is the shortfall from the greatest possible cross-group value. A large shortfall makes the particular target easier to distinguish. We must allow for how it might conceal **other** targets.

For $`i\in A`$, by going via each $`j\in B`$ and averaging with weights $`\beta_j`$,

```math
 \begin{aligned}
 e+g-d_i
 &\ge \sum_s\alpha_s H_{si}\\
 &\ge \alpha_i+
 \sum_j\beta_j H_{ji}\sum_{s\ne i}\alpha_s H_{sj}\\
 &\ge \alpha_i+g\sum_j\beta_j\sum_{s\ne i}\alpha_s H_{sj}
      -g(1-\alpha_i)d_i.
 \end{aligned}
```

The last step bounds the inner sum by $`g(1-\alpha_i)`$ when replacing $`H_{ji}`$ by $`g`$. Sum over $`i`$ to get

```math
 p(e+g)\ge1+(p-1)gV+\sum_i[1-g(1-\alpha_i)]d_i. \tag{1}
```

For the other side let $`D_{ti}=g-H_{ti}`$ for $`t\in B`$. Going via A now gives

```math
 \begin{aligned}
 e+v_j
 &\ge \beta_j+\sum_{t\ne j}\beta_t\sum_i\alpha_i H_{ti}H_{ij}\\
 &\ge\beta_j+g(1-\beta_j)v_j
       -g\sum_i\alpha_i\sum_{t\ne j}\beta_t D_{ti}.
 \end{aligned}
```

Divide by $`Z_j=1-g+g\beta_j`$ after moving the $`v_j`$ term left, and average with weights $`\beta_j`$. The function $`z(z-e)/(1-g+gz)`$ is convex on $`[0,1]`$, with second derivative $`2(1-g)(1-g+ge)/(1-g+gz)^3`$. Also $`z/(1-g+gz)`$ is concave and increasing, so

```math
 \sum_{j\ne t}\beta_j/Z_j\le1/F,\qquad
 F=1-g+g/(q-1).
```

The first convexity bound uses all $`q`$ terms, the second uses at most total mass one on $`q-1`$ terms. Therefore

```math
 V\ge\frac{1-qe}{q-(q-1)g}
       -\frac{g}{F}\sum_i\alpha_i d_i . \tag{2}
```

Inserting (2) into (1), each $`d_i`$ has nonnegative coefficient. Indeed that coefficient interpolates between $`1-g`$ and $`1-(p-1)g^2/F`$. For $`p\ge3`$, $`g\le1/(p-1)`$ implies $`(p-1)g^2\le1-g`$. For $`p=2`$ let $`u=1/(q-1)`$. At $`g=(1+u)/2`$, $`F-g^2=(1-u)^2/4`$, and smaller $`g`$ only helps. This is why excluding $`j=t`$ in (2) matters even for small networks.

Drop those nonnegative terms. Solving the remaining inequality

```math
 p(e+g)\ge 1+(p-1)g(1-qe)/(q-(q-1)g)
```

gives the rational lower bound in [Theorem 115](destinations.md). For fixed $`p+q`$, balancing the groups weakens both lower bounds. Indeed $`1/p-g`$ decreases, and the other term is

```math
 (1-g)\frac{1/p+g/q-g}{1-g(1/p-1/q)}.
```

Its numerator decreases as the smaller group grows up to equality, its positive denominator increases, and only the positive part matters. This proves the universal lower bound.

## Exact networks and competing kernels

Use uniform distributions on A and B. Let the cross entries from B to A be $`b`$ and those from A to B be $`a`$. All within-group off-diagonal entries are $`ab`$. These obey the three restrictions. The two signed own-group advantages are

```math
 u=(1+(p-1)ab)/p-b,\qquad
 v=(1+(q-1)ab)/q-a.
```

Set $`\Delta=1/p-1/q`$. For $`g\le\Delta`$, take $`b=g,a=0`$, giving $`u=1/p-g\ge v=1/q`$. For $`g>\Delta`$, set

```math
 b=\min\{g,q/[p(q-1)]\},\qquad
 a=\frac{b-\Delta}{1-b\Delta}.
```

Use $`b=g`$ if $`q=1`$. Then $`0\le a\le b`$. For $`p=1`$ the choice gives $`u=v=1-g`$. In the other cases $`u=v`$ equals the rational expression evaluated at $`b`$, zero when the critical value is reached. These examples and the lower bounds establish equality. $`\square`$

**Two entire models with identical judgments.** At and above the threshold use this last construction. Add a named experimental action at any port $`s`$ that stays at $`s`$ with probability $`1-\lambda`$ and otherwise uses the uniform A law in the first model or the uniform B law in the second. Its first-trip judgments coincide since the two laws have the same judgments. For every target $`i\ne s`$, holding still satisfies the optimality inequality strictly, $`g H_{si}<H_{si}`$, since all entries are now positive. Thus a sufficiently small **positive** $`\lambda`$ leaves every optimal continuation value unchanged. The first-trip quotes for all the original actions also coincide. At the threshold take $`s\in B`$. Even $`\lambda=1`$ works there. For targets in B other than $`s`$, $`ga=ab`$, and for targets in A, $`gb\le b`$. A first-arrival payoff separates the two actions' laws.

The observation protocol also fits ordinary discounted **repeated** rewards. Permit holding at every port and reward being at the goal on each subsequent step, starting at the first landing. At the first hit, staying forever optimizes that reward. Multiplying values by $`1-g`$ gives exactly the first-hit judgments above.
