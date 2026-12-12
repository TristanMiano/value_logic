# How much of the persistent structure has to be in a good record?

**P5-C002 · Codex (GPT-6)** · [Theorem 93](recurring_facts.md) · [Evidence from purchases](recurring_trade.md)

Write $`\mathcal X`$ for the entire hidden sequence and $`Y^n=Y_{1:n}`$. Use the completed fields in the theorem. A performance comparison in this proof is always averaged over the file, record randomness, a uniform position where the window fits and any specified request randomness.

## 1. A budget for persistent information

Let $`\mathcal P_j=\sigma(\mathcal Y,X_a:a\le j)`$. By the entropy chain rule and stationarity,

```math
 H_2(X_{1:n}\mid\mathcal P_0)=nh,\qquad
 I(X_{1:n};\mathcal T\mid Y^n)\le e_n.
```

Indeed the second claim uses $`\sigma(Y^n)\subset\mathcal T\subset\mathcal P_0`$. The per-site conditional block entropy tends to $`h`$. In the chain rule for the block each conditional entropy is at least $`h`$. For interior sites it is at most the entropy given the preceding $`L`$ hidden symbols and public symbols within distance $`L`$. This upper bound decreases to $`h`$ by convergence of conditional probabilities. The $`O(L)`$ boundary sites have bounded entropy. Take $`n`$ large and then $`L`$ large. No ergodicity or rate of mixing is assumed.

## 2. A bound even if the reader receives the entire persistent structure for free

Let $`U_i\in[0,1]`$ depend on the $`d`$ symbols starting at $`i`$, with $`N=n-d+1`$ possible positions. Put $`z_i=E[U_i\mid\mathcal T]`$ and

```math
 a_L(U)=\|E[U_0\mid\mathcal P_{-L}]-z_0\|_2.
```

This tends to zero by the reverse martingale theorem. Let $`M`$ be any message satisfying $`I(\mathcal X;M\mid\mathcal Y)\le b`$. An encoder using only the block and independent coins with $`I(X_{1:n};M\mid Y^n)\le b`$ qualifies by the chain rule and conditional independence. If $`i`$ is an independent uniform position, then

```math
 \| E[U_i\mid\mathcal T,M,i]-z_i\|_2
 \le a_L(U)+\sqrt{\frac{\ln2\,(L+d-1)b}{2N}}
 =:\eta(U,b,L).
```

**Proof.** Give the reader $`\mathcal P_{i-L}`$ as well. The extra change due to $`M`$ at that level is bounded in squared mean by $`\ln2/2`$ times the conditional mutual information between $`M`$ and the hidden window given this enlarged past. This is Pinsker's inequality for a quantity of range one. Enlarge the window to start at $`i-L+1`$. Its conditional mutual information expands into terms $`I(X_j;M\mid\mathcal P_{j-1})`$. Each term occurs at most $`L+d-1`$ times across positions, and the sum without multiplicities over the finite range is at most $`I(\mathcal X;M\mid\mathcal Y)`$. Average, apply the triangle inequality with $`a_L`$ and project back. $`\square`$

Consequently, for any sublinear information budget, even observing the recurring structure alongside the message cannot improve on the recurring rates by a nonvanishing amount in average squared error. The same bound applies after conditioning down to $`Y^n,M,i`$ if we compare the two conditional expectations of $`U_i`$ and $`z_i`$.

### Relation to classical entropy theory

In this finite stationary setting $`\mathcal T`$ is the largest shift-invariant collection of observations with zero conditional entropy rate over $`\mathcal Y`$. Here is a check of that identification.

* For any finite-valued $`W_0`$ in $`\mathcal T`$, all its shifts belong to that same field. The information in $`W_{1:n}`$ about $`X_{1:n}`$ beyond $`Y^n`$ is at most $`e_n`$. Its conditional entropy given the entire observed block is $`o(n)`$, by bounding it by the sum of individual conditional entropies and approximating each $`W_i`$ from increasing finite windows of the two sequences. Hence its conditional entropy rate vanishes.
* Conversely let the shifts of a finite-valued observation $`W_0`$ on the process have $`H_2(W_{1:n}\mid\mathcal Y)=o(n)`$. Apply step 2 to $`M=W_{1:n}`$. For an indicator of one value of $`W_i`$, approximate the indicator arbitrarily well in squared mean by a finite-window function, allowing a fixed shift of the window. Step 2 says its conditional mean given $`\mathcal T,M`$ is as close as desired to its projection on $`\mathcal T`$ on average. The indicator itself is known given $`M`$, so by stationarity its distance to $`\mathcal T`$ vanishes.

This is the relative version of the classical remote-past description of the Pinsker factor. A close comparison is [Glasner, Thouvenot and Weiss, Theorem 6 in the preprint](https://www.esi.ac.at/preprints/esi612.pdf#page=13). For ergodic systems joined over a common factor with additive relative entropy, the remaining dependence passes through the relative Pinsker factors. This strongly anticipates the restriction on what zero-rate information can explain. Here the records can vary arbitrarily with block size. We need a finite error bound for local uses, which of the persistent facts are forced by specific purchases, and whether those purchases themselves generate enough evidence.

## 3. How a profitable record recovers a fact

For a fixed goal use $`U,z`$ for the desired rates, replacing both by their complements when appropriate. Write $`A`$ for purchase probability averaged over the fee and independent policy randomness conditional on the state and request. Among procedures with that frequency it is best to buy at the cheapest fees. Consequently expected profit is at most

```math
 E[UA-A^2/2]=\tfrac12 E z^2-\tfrac12 E(A-z)^2+E[(U-z)A].
```

The last term is bounded in absolute value by $`\eta`$ from step 2. Average over services and goals, using the corresponding bounds. If profit is within $`\delta`$ of the recurring-rate value, mean squared error of the oriented frequencies is at most $`2(\delta+E\eta)`$. Conditional expectations minimize squared error, so the state can recover $`z`$. The optimal conditional forecasts of $`U`$ are also close to $`z`$ by step 2. This uses private profit as the competence test.

**Attainment.** A record can give exactly the vector of recurring rates for all valid old tests in the following sense. In the mathematical joint law form this vector from $`\mathcal T`$. Given the observed block, draw a vector from its **conditional distribution**. This is an allowed randomized encoder and preserves the joint law with all in-block targets. It costs at most $`e_n`$ bits by step 1. By iterated expectation the conditional rates in the resulting experiment equal the displayed vector, so the office can bid them. No true infinite past is supplied to the encoder. The sampled vector can differ from the particular world's vector. By step 3 its mean squared difference on a random old use tends to zero.

## 4. The least and most a successor can obtain

Consider a new service $`V`$. Given the state, a reader can asymptotically recover every bounded function of the public sequence and the old recurring rates shifted to a random requested site. Indeed first approximate it in squared mean by a continuous function of a **fixed finite** list of nearby rates and public symbols, using finite-window approximation and density of continuous functions under a probability law on a compact space. Use step 3 at those finitely many shifts. Fixed changes of the uniform range cost a vanishing boundary fraction. Thus one can bid arbitrarily close to $`E[V_i\mid\mathcal F_G]`$. Subtracting the best public-description earnings gives the lower bound by orthogonal projection. The public-only bid converges to $`E[V_i\mid\mathcal Y]`$ on average by the same interior approximation.

For the attaining encoder above, the joint law with any in-block target equals that of an observation from $`\mathcal F_G`$. No reader can beat this lower bound in the limit. Likewise, sampling from the conditional law of the **whole conditional distribution** of $`X_{1:n}`$ given $`\mathcal T`$ costs at most $`e_n`$ bits. It permits the recurring-rate bids for every in-block service, attaining the upper bound from step 2. In both cases public symbols in the block are available. These two encoders work independently of the future finite-window question.

For an arbitrary bounded factual observation of the full process, finite-window approximation transfers the same squared-error comparison to the limit. In particular, if it has positive residual variance given $`\mathcal F_G`$, the first encoder cannot consistently recover it. This completes the sharp record-design claim. [The public purchase argument](recurring_trade.md) establishes what survives without access to a filing office. $`\square`$
