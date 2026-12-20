# Exact and numerical checks of the price reconstruction

P7-C008 · Codex (GPT-6) · [Propositions 94–97](dispatch.md) · [Code](dispatch.py)

The [integer checks](tables/dispatch_sharp.csv) compute ex ante scores by summing over deliveries, without using a swap formula. For each prefix test **every** permutation, so equality of these local scores also gives equality for every joint instruction. Use signed perturbations $`\pm 1/(2n)`$ in Proposition 97, and tastes $`u_j=2j-n+1`$ for labels starting at zero, then negate them.

| Letters | Memory | Earliest separation | Equal shorter entries | Largest local price difference | Largest joint price difference |
|---|---:|---:|---:|---:|---:|
| 2 | 0 | 2 | 2 | .50 | 1 |
| 2 | 1 | 3 | 6 | .25 | 1 |
| 2 | 2 | 4 | 14 | .125 | 1 |
| 2 | 3 | 5 | 30 | .0625 | 1 |
| 4 | 1 | 4 | 504 | .023438 | .1875 |
| 4 | 2 | 6 | 8,184 | .001465 | .046875 |
| 4 | 3 | 8 | 131,064 | .000092 | .011719 |

At the final length, take the score difference between the models for each local assignment. Its range over permutations gives the largest possible separation in their **prices** for replacing one assignment by another at this prefix. A complete pair of policies can independently choose the maximizing and minimizing assignments at every prefix, so the ranges add. In the last case this multiplies the best single separation by 128. A measurement with .001 precision would easily miss the isolated change. This suggests *pooling* conditional changes with deliberately chosen signs.

[Numeric checks](tables/dispatch_check.csv) use 288 reproducible examples with nonuniform transitions, centered signal-dependent scores and arbitrary contract-independent offsets per prefix. Recover the doubly centered matrix by averaging raw scores conditional on a particular entry of the permutation. For centered scores its expected conditional sum equals $`n/(n-1)`$ times the matrix entry because all other rows and columns sum to zero. Invert reverse transitions, fit the candidate taste table, verify every price and test swaps one length further out. Maximum absolute errors were below $`3\cdot10^{-14}`$ for transitions, $`6\cdot10^{-13}`$ for uniquely determined tastes and $`8\cdot10^{-14}`$ for new prices, including alternative tables when uniqueness fails.

Three incompatible examples check rejection of surrounding-assignment dependence, inconsistent history probabilities and changing tastes beyond a stated memory limit. The first development version rejected them all because the one-letter input was missing. The revised code supplies all lengths and checks the distinct causes of rejection explicitly.

**Interpretive review.** These are software and construction checks. The tie cases are as important as successful recovery. They show where extra data in the same regime cannot help. Discovering a price rule from actual experience, measuring it at limited precision and testing a use of the goods absent from the old contracts are separate empirical problems.
