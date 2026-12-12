# Why all orders except the first have a simple spectrum

**P5-C003 · Codex (GPT-6)** · [Selection](opportunities.md) · [Design](option_design.md)

Credit matters here. For binary favorites, **gross** willingness to pay for the best available item is the chance that a set intersects a random set. Recovery from the full coverage function is established mathematics. See the [transform of Chakrabarty and Huang, §1.1](https://arxiv.org/pdf/1205.1587#page=3), including their reconstruction problem, and [Feldman and Kothari](https://proceedings.mlr.press/v35/feldman14a.html) on learning the function for prediction. [Ghareghani, Ghorbani and Mohammad-Noori, §5, in particular Lemma 8](https://arxiv.org/pdf/0902.4367#page=12) give the subset-space decomposition and inclusion spectra used here. The [inverse Bellman relation](destination_prior.md) also makes clear why values that price independent continuation states suffice. The question here is which **net** values a prior practical objective forces the service to use, what netting destroys, how close to optimum it can stay while making a real decision impossible, and what it costs to design for later customers.

## Calculation

Use [the general notation](opportunities.md). $`A`$ has rows indexed by menus $`S`$ of size $`k`$, columns indexed by customers with favorite set $`T`$ of size $`t`$. Write $`B`$ for its complement of size $`b`$. The column is

```math
 a_T(S)=\frac{|S\cap B|}k-\mathbf 1_{\{S\subseteq B\}}.
```

The matrix for squared differences of judgments under a uniform mix is $`AA^\top/\binom nt`$. On the space of changes of probabilities, the orders $`j=1,\ldots,k`$ have dimensions $`\binom nj-\binom n{j-1}`$. The eigenvalues on them are

```math
 \lambda_1(t)=\frac{bt}{n(n-1)D}
 \left(\frac{D}k-\binom{b-1}{k-1}\right)^2,\qquad
 \lambda_j(t)=\frac{\binom{n-k-j}{b-k}\binom{b-j}{k-j}}{\binom nb}
 \quad (2\le j\le k).
```

On constants, the eigenvalue is $`M f_t^2`$. In particular, if $`t\le k`$, all orders from 2 through $`t`$ are strictly positive and all higher orders vanish. For $`t=1`$ only the first nonconstant order can contribute. If $`t>k`$, the first-order formula still applies. In all cases $`\lambda_j(t)\ge\lambda_k(t)`$ for $`2\le j\le k`$ by monotonicity of the two binomials (rewrite the second using $`b-k`$).

**Proof of the decomposition.** At level $`j`$ let $`U`$ take sums over subsets one level below its output, with transpose $`L`$ summing over supersets one level above. On functions of $`j`$-sets direct counting gives $`LU-UL=(n-2j)I`$. Hence $`U`$ is injective below level $`n/2`$ by taking inner products, and $`L`$ onto at the next level. Choose $`x`$ on $`j`$-sets with $`Lx=0`$. For $`m\ge j`$ put $`x_m=U^{m-j}x/(m-j)!`$, summing $`x`$ over contained $`j`$-sets. The commutator gives

```math
 Lx_m=(n-j-m+1)x_{m-1}\quad(m>j),\qquad
 \|x_m\|^2=\binom{n-2j}{m-j}\|x\|^2 .
```

The second formula follows by moving one $`U`$ to the other side of the inner product at a time. The lift vanishes above $`n-j`$. At any level lifts of different orders are orthogonal by the same operation, since enough lowerings kill the higher order. At $`k`$ their dimensions telescope to $`M`$ and through order $`t\le k`$ they span exactly the functions obtained from inclusion questions up to size $`t`$.

For $`j\ge2`$, $`A^\top x_k`$ receives only the negative containment contribution. It is zero if $`b<k`$ and otherwise $`-\binom{b-j}{k-j} x_b`$, by counting extensions. Divide the squared norm by $`\binom nb\|x_k\|^2`$. Cancelling factorials gives the stated eigenvalue. Preservation of orthogonality and polarization justify reading these as eigenvalues.

For $`j=1`$, $`\sum_i x_i=0`$, $`\|x_k\|^2=D\|x\|^2`$. The sum of $`x_k`$ over sets containing $`i`$ is $`D x_i`$. Thus the two contributions to the transpose give

```math
 (A^\top x_k)(B)=\left(\frac{D}k-\binom{b-1}{k-1}\right)
 \sum_{i\in B}x_i .
```

A uniform $`b`$-set yields mean square $`bt\|x\|^2/[n(n-1)]`$ for the last sum, proving the formula. Uniform mean $`f_t`$ gives the constant direction.

[All 142 fixed-size spectra for $`4\le n\le10`$ checked numerically](../notebook/P5-C003/menus.py), including degeneracies.
