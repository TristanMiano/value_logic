# Reading anonymous routes and naming the coordinates

**P5-C003 · Codex (GPT-6)** · [Theorem 120](dictionary.md) · [Lower bound](dictionary_lower.md)

Represent a route by a sign in each pair. Write $`X`$ for the $`s\times t`$ matrix of signs on $`t`$ archived routes. For the two taste bits $`a_{ij},b_{ij}`$ of buyer $`i`$ on pair $`j`$, the price counts satisfy

```math
 2s\,Y=c{\bf1}^\top+D X,\qquad
 c_i=\sum_j(a_{ij}+b_{ij}),\qquad D_{ij}=a_{ij}-b_{ij}.
```

A sign of $`+1`$ selects the first port. Prices $`Y`$ are per trip. Append the all-ones row to the data. With high probability the resulting row space is exactly the span of the all-ones row and the $`s`$ sign rows of $`X`$. Indeed $`D`$ has independent columns with independent entries of largest atom half. An independent column lies in a fixed subspace of dimension $`j`$ in $`\mathbb R^{Ks}`$ with probability at most $`2^{j-Ks}`$, by conditioning on $`j`$ determining coordinates. Sum over exposures. The appended row removes the intercept.

## 1. Recovering the signs

With probability tending to one exponentially fast for $`t\ge C s`$ the only sign vectors in this span are the given rows and their negatives, all distinct. This is **established mathematics**. Multiplying all columns by independent fair signs gives $`s+1`$ independent uniform sign rows including the transformed constant. It preserves the property. [Odlyzko](https://www-users.cse.umn.edu/~odlyzko/doc/arch/random.vectors.pdf) studies this question much more sharply. The following coarse argument suffices.

Take the first $`2(s+1)`$ columns of the transformed sign matrix. They have full row rank except with exponentially small probability by the same subspace bound. A linear combination with all entries signs there has coefficients fixed by its values on $`s+1`$ independent columns, giving at most $`2^{s+1}`$ possibilities. Apart from the given rows and their negatives, it has at least two nonzero coefficients. At a fresh column its chance of producing a sign is at most $`3/4`$. Fix all but two active bits. The four possible sums take at least three distinct values, and only two values qualify. Thus the chance of any extra sign row is at most $`2^{s+1}(3/4)^{t-2(s+1)}`$ conditional on the initial full rank. For example $`t=6(s+1)`$ suffices.

Enumerate the sign vectors using independent archive columns and test membership. Apart from the constant row, choose any ordering of the recovered pairs of opposite rows and one orientation per pair. Solve for the unique intercept and coefficient columns by linear regression with exact equality. They are $`c`$ and $`D`$ up to the same signed permutation of the coefficients. On these events every future price vector determines its signs in this **single** anonymous system by full column rank. This step can even read a distribution with known mass $`1/s`$ per pair and arbitrary splitting inside each, by interpreting the coordinates as differences in fractions rather than signs.

This linear-size archive argument can take exponential time in recovery. For a longer archive the [sign component decomposition of Kueng and Tropp](https://arxiv.org/abs/1907.13602) supplies a computational alternative under Schur independence. Apply it to the transpose of the augmented observations. The augmented coefficient matrix has full column rank. The condition requires linear independence of the constant and distinct pairwise products of sign components, hence at least quadratic archive length in this application. It should be checked before invoking that guarantee.

## 2. The name of a pair

Take $`q=\lceil 12\log s\rceil`$ fixed buyers. For each named pair ask their tastes for the first port. Test these answers against every recovered coefficient column in both orientations. A positive coefficient requires taste one, a negative requires zero, and zero leaves the taste unspecified. The correct match always survives. The opposite orientation on that same pair passes one buyer with probability $`1/2`$. Any orientation from another pair passes with probability $`3/4`$, independently across buyers. This comparison can be made on the original random columns before any data-dependent orientation or ordering. The chance any erroneous match survives is at most

```math
 s\,2^{-q}+2s(s-1)(3/4)^q=o(1).
```

A union bound with the rank and rigidity events proves the upper guarantee with $`sq`$ queries, declaring failure on unresolved cases. There is no need to identify a taste at a pair where a given buyer values both sides equally.

**Which hypotheses can weaken?** The anonymous step is deterministic whenever the rank and rigidity conditions hold. It works with real private payoffs and unknown buyer-specific offsets or slopes fixed over the archive and new routes if the effective coefficient matrix retains rank. Naming via binary fingerprints uses additional structure. Independent choices over routes are a sufficient mechanism for rigidity, and need not be imposed when it can be checked directly.
