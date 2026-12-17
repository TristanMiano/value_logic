# What is one correction worth against an opponent who can exploit your mistakes?

P7-C005 · Codex (GPT-6) · [The role of control](power.md) · [Decision to verify](../../results/withdraw.md)

Imagine a pupil whose first choice concedes a draw. An independent adviser prefers a complicated line which, with best play, forces a win. A judge checks both suggestions, prefers the win, and retires. The pupil blunders, losing the game. Every statement the judge made about perfect play was true.

## The price of perfect follow-through

Consider a finite perfect-information zero-sum game. Give every leaf the same utility used to assess the learner. Let $`V`$ be its minimax value, $`A`$ a fixed deterministic learner and $`W`$ the value when the opponent can best respond to $`A`$. At each decision define $`d(v,c)=|V(v)-V(c)|`$ for a child $`c`$. Then $`V-W`$ is the largest sum, over paths compatible with $`A`$, of learner errors $`d`$ minus opponent errors $`d`$. This is immediate by telescoping the changes in $`V`$ from root to leaf. Randomizing the opponent cannot increase the maximum.

Restrict the opponent to moves with zero $`d`$, breaking ties against the actual learner. The resulting value $`M`$ lies between $`W`$ and $`V`$. The difference $`M-W`$ measures vulnerability to a particularly interesting form of exploitation. The opponent willingly gives up minimax value to induce a still larger blunder. The opponent may already exploit errors through tie-breaking at no cost, so this difference counts only the extra benefit of allowing positive $`d`$.

## Proposals, timing and available corrections

Give the learner an adviser $`B`$. Define $`U_S`$ as the best guaranteed value with at most one exception to $`A`$ per game, choosing the exception from $`S(v)`$. The scheduler can see the whole tree and the actual continuation policy. Include $`A`$ in each menu. At the leaves $`U_S`$ equals the reward, and at opposing nodes it is the minimum child value of $`U_S`$. At learner nodes,

```math
U_S(v)=\max\left\{ U_S(A(v)),\ \max_{c\in S(v)}W(c)\right\}.
```

**Proof.** Save the right by following the default, or spend it here. After spending it, the remaining value is exactly $`W(c)`$. An opponent can choose the worst available child with the right still unspent. Backward induction proves both the guarantee and attainability against an informed adversary. This is the ordinary finite resource augmentation of a dynamic program.

Write $`P`$ for $`U`$ restricted to the pair of recommendations and $`F`$ for $`U`$ with all legal moves available. Let $`H`$ consult exact minimax values on the *first disagreement* only, choosing the higher-valued proposal and keeping $`A`$ on ties. Revert to $`A`$ afterward. Then

```math
V-H=(V-F)+(F-P)+(P-H).
```

All terms are nonnegative by nested feasibility. The first term needs additional powers of intervention, the second a better menu, and the third better use of the same opportunity. The last includes both timing and ranking. $`P-W`$ quantifies the best possible value of the second proposal under this right, even when the adviser as a standalone policy is weak. These are ceilings for an informed scheduler. Computing the entire tree for a single intervention can be more expensive than learning an entirely new policy.

**When does the simple check work?** At the actual disagreement $`v`$, substituting $`b=B(v)`$ for $`a=A(v)`$ raises the guarantee exactly by

```math
V(b)-V(a)-\big[(V(b)-W(b))-(V(a)-W(a))\big].
```

If every possible substitution covers this extra exposure, the guarantee at the root cannot fall, since taking minima preserves inequalities. With only the sign of the nominal improvement, harm can be large. A draw or a turn choosing between $`1`$ and $`-1`$ suffices. Let $`A`$ choose the draw now and $`-1`$ if given that later turn. Let $`B`$ route play to the later turn. Insert forced opponent passes if necessary. The judge picks a nominal win and obtains $`-1`$. Allowing a consultation of *actual* continuation values at the same disagreement always protects the guarantee, although it may miss a better use of the one exception. This gives a second implementable rule in solvable endings and a separate benchmark of what is lost to timing.

All conclusions are pathwise for known policies. A judge with incomplete information about the fit or a time limit may have a very different optimization problem.
