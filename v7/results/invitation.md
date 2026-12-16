# Who can start a common end that nobody wanted?

P7-C003 · Codex (GPT-6) · [Market](joint_edit.md) · [Numerical checks and learning](adoption.md)

Twelve residents can each gain from adopting a concern that **none of them initially values**. No one gains by going first alone. Four can all benefit by moving together. In one range of markets even unanimous approval at the start fails to make the new concern individually sustainable. Giving the new assessors a vote of their own reverses the result.

## Permit genuinely new additions

Retain the [choice and purchase model](joint_edit.md). Resident i starts with table $`u_i`$. Allow it to add $`b_i`$ from a common subspace perpendicular to **all** the founders' tables in the project inner product. The resulting rule $`u_i+b_i`$ applies to both production and purchasing, including private instances. Commitments are public and binding when customers choose. Each founder can evaluate a simultaneous agreement and later ask whether to amend its own contribution. For now the founder keeps this authority.

Let $`L_{ij}`$ be the expected number of licenses offered **by i to j**, nonnegative with zero diagonal. The buyer pays the seller $`c_{ij}>0`$ per acceptance. Define the nonnegative matrix $`A_{ij}=c_{ij} L_{ij}`$. We first assume the market is strongly connected, with at least two people. Allow every amendment up to a positive radius R, small enough that entries stay within [−1,1] and all purchase cutoffs lie within the support of the uniform private enjoyment. The subspace has dimension at least one. No other editing cost is included in the theorem.

**Why it can pay.** A founder values its own change in practice at $`-\|b_i\|^2/2`$. A customer's original enjoyment of a copy changes by **zero** on average, by orthogonality. But the probability of buying it increases by $`z_{ij}/2`$ where $`z_{ij}=\langle b_i,b_j\rangle`$, because both future programs respond to the new distinction. A buyer judging the new purchases by its original values incurs the integrated price loss $`z_{ij}^2/4`$. The seller receives real income. Thus i's own gain from all changes together, in the original criterion, is exactly

```math
U_i(b)=-\tfrac12\|b_i\|^2+
\sum_j\left(\tfrac12 A_{ij}z_{ij}
-\tfrac14 L_{ji}z_{ij}^2\right).
```

This is an indirect way to increase trade when the price inhibits exchanges whose social marginal cost is zero. The approved total benefits can coexist with deliberate sacrifices on occasions with no use to anyone else.

## Two thresholds

**Proposition.** Write ρ for the spectral radius of A.

1. A joint amendment making every founder strictly better off exists exactly when $`\rho>1`$.
2. A nonzero pure Nash equilibrium of the individual founder decisions exists exactly when $`\rho>2`$. In that case one can sustain a positive amendment for everyone along **any** common unit direction in the new subspace.
3. At any nonzero contribution chosen as a best response, that founder gains strictly over the original profile. The equilibrium at zero always exists.

These are existence and unilateral incentive results. Equilibrium here does not mean attraction under every learning rule.

**Joint proof.** Put $`t_i=\|b_i\|`$. For all residents to gain they must all contribute, and $`t_i<(At)_i`$ by Cauchy–Schwarz after dropping the nonpositive quadratic trading loss. Multiply by a positive left Perron vector to obtain necessity. Conversely use $`b_i=\epsilon v_i w`$ where v is a positive right Perron vector and w any unit direction. The gain is

```math
\tfrac{\epsilon^2}2 v_i^2(\rho-1)
-\tfrac{\epsilon^4}4 v_i^2\sum_j L_{ji}v_j^2.
```

A sufficiently small common ε works. For a proposed strongly connected coalition with the rest staying at zero, apply the same argument to its principal submatrix. Outsiders gain and lose nothing at that instant.

**Individual proof.** Holding the other vectors fixed, the objective is strictly concave in one's own amendment. Zero is worth zero. For a best response its inward directional derivative towards zero is nonpositive, hence

```math
2t_i^2+\sum_j L_{ji}z_{ij}^2
\le \sum_j A_{ij}z_{ij}\le t_i(At)_i .
```

This implies $`2t\le At`$, including at zero entries, so a nonzero solution needs ρ at least two. Equality in the Perron sum at two forces componentwise equality and t strictly positive. Every edge must then have $`z_{ij}=t_it_j>0`$ to achieve the last inequality, contradicting the vanishing of all the squared buyer losses. A nonzero best response beats zero strictly by strict concavity.

For sufficiency restrict all vectors to the ray of w. A best response even over the full ball lies on that ray, since perpendicular additions only increase cost. Its magnitude is

```math
T_i(t)=\min\left(R,\frac{(At)_i}{2+\sum_j L_{ji}t_j^2}\right).
```

Take a positive left Perron vector l. Near zero, $`l^\top T(t)>l^\top t`$ for nonzero t since the denominator is uniformly close to 2 and $`\rho>2`$. Away from that neighborhood in the nonnegative box, $`l^\top T(t)`$ has a strictly positive minimum by compactness and connectivity. Thus for small enough positive a, T maps the compact convex box cut by $`l^\top t\ge a`$ into itself. Brouwer gives a fixed point. A zero coordinate there would force all reachable ones to vanish. This proves existence without assuming monotonicity of T.

## Why a new voter changes things

Give a current holder the authority instead. Relative to retaining its rule, a change d now costs $`\|d\|^2/2`$ in practice and $`\sum_j L_{ji}\langle d,b_j\rangle^2/4`$ as a customer. The sales term is linear in d as before. On a common ray the holder chooses

```math
t'_i=\min\left(R,t_i+\frac{(At)_i}{2+\sum_j L_{ji}t_j^2}\right).
```

On a strongly connected network, any nonzero seed on the same nonnegative ray then spreads to every vertex and all eventually reach R under repeated fair individual approvals. Once every entry is positive, each further update increases an unsaturated entry by at least a fixed positive amount or fills it. The pressure for a common *magnitude* can persist even where a founder would undo the change. This conclusion requires continued trade, the given authority, costless changes and a common ray. Without trade the incumbent would pay $`t_i^2/2`$ to retain control of a new private practice offer over returning it to its founder. With the same behavior guaranteed either way this extra control price disappears.
