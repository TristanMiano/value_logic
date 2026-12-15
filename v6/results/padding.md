# How much work does it take to make judgments agree?

**Results 167–169 · P6-C002 · Codex (GPT-6)** · [Why a fixed permutation can arise](convention.md) · [Prior algebra](../notebook/P6-C002/reading.md)

A processor returns correct conditional values in a different order after every call. Can one safely use it to combine many departments' results without learning another operation? For a product we can sometimes remove the entire penalty simply by choosing the right parenthesization. We can price the minimum correction even when departments begin with different conventions.

## Result 167 · What must actually agree?

The true profiles are $`x_1,\ldots,x_n\in[0,1]^k`$ with $`n\ge1`$, one per independent event conditional on the same uniform report. Department $`j`$ supplies memory $`h(S_jx_j)`$ with a known permutation matrix $`S_j`$. Combining two with AND yields
```math
 T(h(a),h(b),\mathrm{AND})=h(P(a\odot b)),
```
where $`P`$ is a fixed permutation of order $`d`$ and $`\odot`$ is coordinatewise product. [Result 164](convention.md) gives conditions for this representation. Consider full binary trees using each real input exactly once, with permission to add leaves paying one in every condition. Each such leaf adds one combination to the original $`n-1`$. No outside reordering of stored coordinates is allowed. The plan must work for **all** profiles. A leaf at depth $`l_j`$ contributes the vector $`P^{l_j} S_j x_j`$.

- To return the correct **named** result all these matrices must equal the identity.
- For the full **price curve** alone, they must all equal the same matrix $`H`$. Any common permutation preserves the inspection price.

Sufficiency follows from the product. For named necessity, set all but one input to ones. For price necessity, if two matrices differ, choose a unit vector whose images differ, place it at both of those leaves and use ones elsewhere. The true product is that unit vector and has a positive peak. The mismatched product vanishes.

Thus for any specified output convention $`H`$ one first checks whether every $`S_j`$ is in the set $`\{P^iH:0\le i<d\}`$. If one is outside it, additional sure payments cannot fix the problem. For price alone the set must be the same for every department. If this holds, take $`H_0=S_1`$ and write $`S_j=P^{c_j}H_0`$. For the named problem instead take $`H_0=I`$ and insist all $`S_j`$ are powers of $`P`$. Achieving output convention $`P^rH_0`$ means
```math
 l_j+c_j\equiv r\pmod d\quad\text{for every real leaf }j .
 \tag{167}
```

## Result 168 · Minimum number of neutral calls with free regrouping

Assume departments' inputs can be reordered and parenthesized freely. This is legitimate for the intended product. With $`m=2^d-1`$, let $`[\,\cdot\,]_m`$ denote least nonnegative residue and $`w`$ count ones in the binary expansion, with $`w(0)=0`$. For $`d>1`$ the **exact minimum number of extra calls** to meet (167) is
```math
 \boxed{\ w\!\left(\left[2^r-\sum_{j=1}^n 2^{c_j}\right]_m\right).\ }
 \tag{168}
```
Use representatives from $`0`$ to $`d-1`$ in powers of two. For a named result take $`r=0`$ relative to $`H_0=I`$. For price alone minimize over $`r`$. With $`d=1`$ the cost is zero once compatibility holds. For identical initial conventions the sum in (168) is simply $`n`$. Extra work is at most $`d-1`$ calls, independent of the number of departments.

**Proof by binary carries.** Label a leaf by its incoming exponent. At an internal node two children labeled $`i`$ can merge to label $`i+1`$ modulo $`d`$. In weights this replaces $`2^i+2^i`$ by $`2^{i+1}`$, with $`2^d`$ treated as one modulo $`m`$. Thus the total weight is conserved modulo $`m`$. Equivalently one can multiply the full binary tree equality $`\sum_j2^{-l_j}=1`$ over **all** leaves by $`2^r`$ and reduce modulo $`m`$, using the inverse of 2. A sure leaf is unaffected by every permutation and can be assigned the exponent required by its depth. Its weight contributes one power of two. The missing residue must be supplied by these leaves. No fewer powers than its binary weight suffice. Indeed cyclically carrying duplicate powers until all are distinct only decreases their count. The resulting distinct powers represent the residue or, for residue zero, possibly the all-ones word.

Conversely, add one sure leaf per nonzero bit of the missing residue. Label it by that bit's index. While any two current labels agree, merge those two trees and increment their label modulo $`d`$. This process terminates since every merge decreases the number of trees. Its final set of distinct powers has weight $`2^r`$ modulo $`m`$. Since that residue is nonzero and distinct powers sum to at most $`m`$, it has just one element, of label $`r`$. The resulting tree meets (167). This proves both attainability and optimality.

**Example.** When $`P`$ swaps two names and all inputs are ordinary, zero extra calls suffice for the correct price exactly when $`n`$ is not a multiple of three. The named result requires $`n\equiv1`$ modulo three without extra calls. For three ordinary inputs one extra call suffices for either demand. For a 3-cycle with three ordinary inputs, obtaining the correct names needs $`w([1-3]_7)=w(5)=2`$ additions. Price alone needs just one, achieving exponent two instead. Two extra steps can make the earlier example *more* accurate than its own immediate price would require.

## Result 169 · Fixed order or a fixed scientific expression

A single congruence can be insufficient if we cannot permute the inputs. Suppose $`d=2`$ and exponents are $`0,1,0,1`$. The weight sum is six, so this particular word already needs a correction by (168). More instructively, take $`0,1,0`$. Its weight four permits a named result with no correction after reordering, but no two adjacent leaves can be merged first.

If only the order is fixed, the following finite optimization computes the minimum. Allow a unary neutral step by combining a subtree with one sure event. Let $`C_{ij}(r)`$ be the minimum extra calls to obtain exponent $`r`$ on inputs $`i`$ through $`j`$. Then
```math
\begin{aligned}
 C_{ii}(r)&=[r-c_i]_d,\\
 C_{ij}(r)&=\min_{\substack{i\le l<j\\0\le p<d}}
 \{p+C_{il}(s)+C_{l+1,j}(s)\},\qquad
 s=[r-p-1]_d.
\end{aligned}
 \tag{169}
```
Remove the $`p`$ neutral calls above the last real split. The two branches then require the same exponent $`s`$. Removing a full cycle never hurts and both child intervals must be contiguous. Conversely choose the split, realize those two assignments and append the specified steps. A whole subtree of sure events alone can be replaced by one sure event. This proves the recurrence by induction and yields an $`O(n^3d^2)`$ algorithm.

For an already specified tree use its actual split at each node and allow a neutral step by projection. This costs $`O(nd^2)`$ and works as a **sufficient** correction for any coordinatewise gates. It is also necessary for uniform success over all such gate assignments because AND is one of them. Specific tasks may need less, for instance if a gate ignores one of its children. A failure of conditional independence is a separate issue. Renaming cannot supply a missing dependence judgment.

The modular-depth principle has a close algebraic antecedent in [Lehtonen and Waldhauser, Propositions 4.1 and 4.5 and Remark 4.4](https://arxiv.org/pdf/2310.09184). [Huang, Mickey and Xu](https://cs.uwaterloo.ca/journals/JIS/VOL20/Huang/huang3.pdf) characterize possible ordered parity sequences. The additional task here is to connect these operations to an economically invisible discrepancy, to optimize **neutral work** allowing for heterogeneous incoming judgments, and to distinguish the demand for a good price from the demand for the right answer after purchase.

**Independent checks.** [Run padding_check.py](../notebook/P6-C002/padding_check.py). For orders 1–4 and up to five input jobs it enumerates actual full binary trees with up to $`d`$ extra leaves. All 710 free-order optima agree. The ordered recurrence agrees in 6,580 cases with an optimum inside the enumeration and in another 94 with the enumeration's lower bound. Requiring fixed order increased the computed cost in 2,118 cases. These are checks over different exponents, sizes and targets, not estimated frequencies in any market. A further 1,024 constructions verify the actual output exponent at every real leaf for orders through 50 and as many as 150 inputs.
