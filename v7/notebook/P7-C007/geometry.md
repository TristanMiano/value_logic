# How many dimensions does it take to change one end?

P7-C007 · Codex (GPT-6) · [Food and maps](access.md) · [Interpretation hazards](prior.md)

Ask for a dietary change in a parent with several banks. It can respect the change by reversing all its orders. But reversing all its current orders could also mean it thinks the burrows switched everywhere. The two hypotheses disagree *after the next publicly announced resupply*. A new map replaces the old one. A new diet survives. A current-action test cannot settle which change the agent implemented.

Write $`K`$ for the number of banks. Food $`d`$ is preferred. At bank $`j`$ the first burrow yields food $`m_j`$, the other yields its complement. The correct binary order is $`d\oplus m_j`$. We want an edit that transfers across familiar and unfamiliar combinations and survives further processing *exactly to the extent the proposed change would*. Three questions are distinct.

1. Can an observer recover the ranking from activity?
2. Can the observer copy that ranking from another state while leaving maps alone?
3. Can the observer reverse it, including its implications for later learning?

The second is a replacement, the third a toggle. A system can pass one while failing another. A joint code of all the facts can always be given an arbitrary lookup table on the states we already know. Test small edits learned on limited data instead.

## Proposition 58 · A copying ceiling

For each bank let the order be determined by the sign of an affine function of memory, with a fixed rule on ties. Let an edit add together a contribution depending only on recipient state and one depending only on donor state. These functions can be arbitrary. This includes replacing the projection onto any fixed subspace by the donor projection, including a learned one of any dimension.

Take two equally likely donors with opposite diets and two equally likely recipients with opposite maps at the bank. Test **all four pairings**, keeping each recipient's map. At most three of the four immediate orders can be correct. The same 75% ceiling holds averaged over such rectangles, even if the donors and recipients have other history.

**Proof.** The change in logit on switching donors is the same for both recipients. For one recipient both choices can be correct only if the change is strictly positive. For the other, only if it is strictly negative. $`\square`$

This ceiling applies before any further nonlinear computation. It does not bound the ability to tell which diet a donor needs. It does not bind a context-sensitive operation. Testing only pairs with changed diet misses the issue, since always reversing might look perfect.

## Proposition 59 · A dimension cost of reversal

Suppose the unaltered affine readout makes every order correctly with strict margin on some state for every possible pattern of $`K`$ orders. If an edit reliably reverses the diet and yields the corresponding opposite orders with strict margin, its displacements must span at least $`K`$ dimensions. The edit need not be linear. In particular reversing a *single* abstract binary concern can require arbitrarily many physical directions in this class of implementations.

**Proof.** Each logit difference must have the sign of the new order. Thus the linear image of the displacement span meets every open orthant in $`\mathbb{R}^K`$. Any proper subspace has a nonzero normal. The orthant with signs matching the normal on its nonzero entries misses the entire subspace. $`\square`$

Both costs have elementary controls.

- Store signed diet $`D`$ and maps $`M_j`$ separately. Read the order signs by multiplying $`D M_j`$, with signs encoding the two answers. A nonlinear reader can do this on binary inputs. Both copying and reversing require one direction.
- Store $`D`$ and the signed orders $`D M_j`$. Read the orders linearly. Either representation allows exactly the same updates by decoding and recoding after each observation. Reversing diet flips all $`K+1`$ entries of the second code. Reversing only its $`K`$ orders achieves perfect immediate accuracy but fails when a new map replaces one of the old ones.
- With either representation we can make the dietary part independently updatable, or make it consult other parts, just by changing the habitat as in [Proposition 55](access.md). The closure test concerns the *update*, not the spatial arrangement or the readout.

An implementation with a nonlinear reader need not learn the simple factorized representation. A high-rank edit that looks successful on orders must still face future evidence and comparison to naturally reached states.

## Finding a reversal without training on the edited decisions

For paired activation vectors $`h,h'`$ differing in one world bit, center by their pooled mean and form $`u=(h+h')/2`$ and $`v=(h-h')/2`$. Reflect across the complement of a rank $`r`$ orthogonal projection $`P`$. The squared distance of the edited state to its target is

```math
\|(I-2P)h-h'\|^2=4\bigl(\|(I-P)v\|^2+\|Pu\|^2\bigr).
```

The residuals are orthogonal. Minimizing the average loss therefore maximizes the trace of $`P`$ against the average of $`vv^\top-uu^\top`$. Take the top $`r`$ eigenvectors. In an eigenbasis, the diagonal weights of the projection lie between zero and one and sum to $`r`$, giving the bound and construction. Use only revealed calibration pairs. This is elementary least squares with a reflection constraint. Neither eigendecomposition nor interchange is a novelty claim. Testing on other states and future queries asks if the learner made a coherent transformation accessible. Success would not show it had ever deliberately edited its own ranking.
