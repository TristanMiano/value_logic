# Near-perfect prices and a confident mistake

**Results 155–157 · P6-C002 · Codex (GPT-6)** · [Exact operation](return.md) · [Finite-error separation](orient_margin.md)

An inspection can be worthless because the contract almost always succeeds or because it almost always fails. It can also be worthless at any intermediate probability. In a computation that passes such a contract on to a later buyer, this blind spot matters.

## Result 155 · Even a uniform guarantee on short prices can leave a large error

Use the [singles and pairs model](return.md) with two equally likely reports. Let the primitive memory be the rate vector itself and the reader return the exact symmetric inspection price $`C_q(t)`$. Write $`\Delta=|q_1-q_2|`$ for a pair's true conditional gap. Instead of returning $`q`$, combine the children by computing
```math
 E=(1-w)q+w\mathbf1,\qquad
 w=|U_{10}-U_{11}|(1-\Delta/(4\epsilon))_+ .
```
This is continuous for fixed $`\epsilon>0`$ and projection onto the first job is literal. If $`\Delta\ge4\epsilon`$ the combination is exact. Otherwise both the true and the resulting price curve lie between zero and $`\epsilon`$, since the highest bid for a two-reply vector is one quarter of its gap.

Yet AND on two independent, fair inputs in both conditions produces apparent certainty. The result should have conditional probability .25. Follow with AND on an indicator of just the first condition. The highest fair bid is now reported as .25 instead of .0625. This failure persists as $`\epsilon`$ tends to zero. The operation becomes increasingly steep near ties.

## Result 156 · A quantitative return to the primitive state away from ties

Now keep the general shared continuous encoder $`h:Q\to\mathbb R^2`$ with $`Q=[0,1]^2`$, the continuous rule $`T`$, the same price readers $`D_t`$ for primitive and combined tasks, and no hidden bypass. Suppose the price error is at most $`\epsilon`$ on every primitive and pair, table and offer. Assume $`0<\epsilon<1/100`$ and literal projection $`T(h(a),h(b_0),L)=h(a)`$ at a fixed $`b_0`$. Let $`E=T(h(a),h(b),U)`$.

For a candidate state $`v`$ define two probes using only the ordinary conditional decision system,
```math
 M_i(v)=4\max_{t\in[0,1]} D_t(T(v,h(e_i),\mathrm{AND})).
```
Take the price family jointly continuous here. A supremum suffices for the numerical inequalities. For a primitive, $`|M_i(h(a))-a_i|\le4\epsilon`$. This is the marker calculation in (153). These probes cost another operation and access to its offer profile.

**Return guarantee.** If the true pair result satisfies
```math
 4\epsilon<q_i<1-4\epsilon,\qquad |q_1-q_2|>32\epsilon ,
```
then for some actual primitive input $`w`$,
```math
 E=h(w),\qquad \|w-q\|_\infty\le4\epsilon,\qquad
 \|M(E)-q\|_\infty\le8\epsilon.
 \tag{156}
```
The first conclusion matters when another decision starts from the very same stored object.

**Proof.** Write $`m`$ and $`r`$ for the mean and half-gap of the two coordinates. The curve is $`(r-|t-m|)_+/2`$. For another such pair $`m',r'`$ the uniform distance between the curves equals
```math
 \tfrac12\min\{\max(r,r'),\ |m-m'|+|r-r'|\}.
```
Use the height bound and the Lipschitz estimate, with equality at the taller peak. Thus whenever the target gap exceeds $`8\epsilon`$, price agreement within $`2\epsilon`$ forces sorted vectors to agree to $`4\epsilon`$ in maximum norm.

Choose a path from the pair to a projection with gap $`>8\epsilon`$ and all means more than $`4\epsilon`$ from either endpoint. Here is an explicit way. The difference between the two expectations of a unit-range table is at most $`|a_1-a_2|+|b_1-b_2|`$ by coupling the two product laws. A coordinate therefore differs by at least half the stated gap. Use that coordinate or its complement so it favors the same reply. Interpolate the table to $`1/4`$ plus one half of that selected coordinate. The gap remains greater than $`8\epsilon`$. With this table in place, move the two points linearly to the center plus and minus one quarter in the chosen signed coordinate, in the right order. Rotate points and slope together as in the [path lemma](return.md), restore the first-event table, and set the second input to $`b_0`$. During rotation the means are .375 and .625. The endpoint means are .25 and .75.

Traverse this path backwards from the known primitive state. No stored state on it can be $`h(y)`$ for $`y\in\partial Q`$, by the price comparison above. Also no state on the path can represent a primitive input with equal probabilities, since its true price peak exceeds $`2\epsilon`$ and a constant vector has peak zero.

Apply the [degree argument](orient_margin.md) **on the closed triangle of the desired ordering**. Its boundary consists of the relevant edges of the square and the equal-probability diagonal. The map $`Mh`$ differs from the identity there and throughout the triangle by at most $`4\epsilon`$. The sorted .25 and .75 starting point has distance .25 to the triangle boundary, greater than $`3(4\epsilon)`$. Thus the component avoiding the triangle's boundary image and containing that starting memory lies in the image of the triangle. The path remains inside the same component. We can choose $`w`$ of the right order all the way through. The sorted bound is now a labeled bound. Using the marker estimate on $`h(w)`$ proves (156).

## Result 157 · A behavioral regularity condition covers even uninformative prices

Suppose that the **observable** answers $`M(E(a,b,U))`$ change by at most $`\omega(t)`$ for arguments within $`t`$ of one another in maximum norm. The nondecreasing modulus may be estimated or supplied as a property of a model class. Take $`\epsilon<1/100`$, $`t=9\sqrt\epsilon`$. Then on the whole domain, including endpoints and ties,
```math
 \|M(E(a,b,U))-q\|_\infty
 \le \omega(t)+2t+8\epsilon=\eta.
 \tag{157}
```
If the true output is more than $`\eta+4\epsilon`$ from either endpoint in both coordinates, the actual state again equals $`h(w)`$ with labeled error at most $`\eta+4\epsilon`$. For small errors and a uniform Lipschitz constant this gives a square-root bound. It can be loose. Uniformity matters, since any *one* continuous map on a compact domain would have some modulus.

**Proof.** In the first input interpolate toward $`(1,0)`$ or $`(0,1)`$ by weight $`t`$, choosing the order that increases or preserves the original absolute difference. The resulting difference is at least $`t`$. On this changed pair interpolate the table by the same weight toward $`1/4`$ plus one half of the first coordinate or its complement, choosing the sign agreeing with the changed pair's payoff ranking. The new gap is at least $`t^2/2>32\epsilon`$. Both new conditional means are at least $`t/4>4\epsilon`$ inside. This moves each argument by at most $`t`$ and the true payments by at most $`2t`$. The new state returns to the primitive image by (156), with marker error at most $`8\epsilon`$. Comparison proves (157).

For the last assertion use the line between the two sets of arguments. Every marker vector on it differs from the original $`q`$ by at most $`\eta`$, comparing with the perturbed endpoint. It therefore avoids the marker answers of $`h(\partial Q)`$. At the perturbed endpoint the memory belongs to the central square component. Indeed the path in (156) connects it to the primitive .25 and .75 point without meeting the boundary image of the square, and from there to the center by the primitive map. Thus the entire line of states remains in that component. The square degree lemma gives a primitive representative and its marker accuracy gives the claimed bound.

**What to test.** Vary the table and one input by small amounts around an apparently uninformative pair. Then pair the resulting state with a marker and observe its highest bid. This probes an actual use one level deeper. It adds a stability hypothesis to extensive short-task accuracy, without asking for the true answer on all longer tasks. Result 155 shows what can go wrong when that stability is absent. These statements give local error propagation by repeated application on suitably interior states. They do not establish uniform accuracy at arbitrary depth with fixed nonzero errors.

[Run `python selector_check.py`](../notebook/P6-C002/selector_check.py). It checks the exact tent metric, the size of the distortion in Result 155, the perturbation and the first selector segment on 10,000 comparisons including ties, endpoints and allowances at different scales. This exercises the numerical constants. The topological continuation is a proof obligation, independent of these numerical checks.
