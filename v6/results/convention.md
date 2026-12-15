# What if two judgments name the same facts differently?

**Results 164–166 · P6-C002 · Codex (GPT-6)** · [Short prices](return.md) · [One ordinary offer per answer](fixed_offer.md) · [Optimal repair](padding.md)

Two laboratories each combine results correctly except that their standard report reverses the names of two operating conditions. If a manager is deciding how much to pay to learn which condition holds, the price can be exactly right. If one laboratory supplies the next one's input, the **relative** conventions matter.

In the minimal continuous model this distinction is unusually sharp. A single overlap of the two kinds of memory and a condition preventing the erasure of names turn what could be a problem of learning new arithmetic into a problem of agreeing on names. Under those hypotheses every error in exact reuse can be removed by further applications of the same operation.

## Result 164 · From one overlap to a naming convention

Use the shared system of [Result 153](return.md). In brief, $`k`$ replies are equally likely. Primitive conditional payment profiles $`x`$ run over $`Q=[0,1]^k`$. A continuous encoder $`h`$ and a continuous combination $`T`$ share memory of width $`k`$. The bid for the report at safe offer $`t`$ is read from that memory alone. Suppose all primitive and pair bids are correct for every $`t`$ and every two-event payoff table. With $`q_i=f_U(a_i,b_i)`$, [Result 152](return.md) gives
```math
 T(h(a),h(b),U)=g(q),\qquad g(x)=T(h(x),h(b_0),L).
```
Here $`L`$ pays solely on the first event and $`b_0`$ is a fixed interior profile. Assume some $`g(z)`$ lies in $`h((0,1)^k)`$. We need **neither a known name assignment nor equality at the same input**.

**Conclusion.** There exists a continuous map $`R:Q\to Q`$ taking every vector to a permutation of itself such that $`g=h\circ R`$. Moreover exactly one of the following holds.

- **A common rule.** A single permutation matrix $`P`$ satisfies $`R(q)=Pq`$ for every profile. It can be determined on any one list of distinct entries using (161) on $`g(q)`$.
- **Lost names.** Two distinct permutations of one strict list have identical combined memory. This happens on every strict list for the same pair of orderings. No future operation with only this result and independent fixed side inputs can always restore its labeled answers.

In particular, differentiability of $`g`$ at one interior all-equal input and local Lipschitz continuity there of the corresponding price readout suffice for the common rule by [Result 144](ordered.md). An empirical check with all permutations of one strict list also suffices under the other exact hypotheses.

**Proof.** By (161) the marker map $`M`$ satisfies $`M h(x)=x`$. Hence $`h`$ is injective. Its interior image is open by invariance of domain. On any strict ordering of the interior, $`g(q)`$ has a primitive representative or it does not. The set with a representative is closed relative to that region by compactness of $`h(Q)`$. It is also open, since a primitive representative must be a permutation of $`q`$ by equality of the price curves and is therefore interior. In a neighborhood of the given overlap we can take a strict interior list. The set is consequently nonempty on one region and covers that entire connected region. Continuity and separation of the possible representatives fix a single permutation there.

Approach an interior point where two adjacent ranks tie. A limiting primitive representative is still interior. Openness gives a representative for points just across the tie. Propagate to every strict ordering by adjacent swaps and then to the entire cube by continuity and compactness. Thus $`R=h^{-1}g`$ is continuous and always selects a permutation. At a shared wall the permutations on the two sides must either agree or differ exactly by the transposition of the tied input coordinates. The latter case identifies two strict lists differing by that swap, everywhere in those two regions. Otherwise the same permutation holds throughout. The alternatives are exclusive. For a collision, choose a coordinate where the two vectors differ. At that marker the required bids differ by (161). A common continuation sees the same memory, so cannot give both.

**How to establish an overlap without demanding matching vectors.** Find a continuous path of states from a known interior primitive to one combined state along which every marker answer, in probability units, stays strictly between zero and one. Leaving the open image of the primitive interior would require crossing $`h(\partial Q)`$, by compactness and injectivity. The answers there have at least one endpoint coordinate. Thus the path certifies the overlap. A finite sample of points on it requires independent regularity control to rule out a missed crossing. Extra dimensions can defeat this argument.

## Result 165 · A reversible discrepancy has a practical cure

Write $`d`$ for the order of $`P`$ in the common-rule case. A **neutral step** $`v\mapsto T(v,h(b_0),L)`$ leaves the intended payment unchanged. On a primitive state it applies precisely $`P`$ to the rates. After any ordinary combination apply $`d-1`$ neutral steps. The memory is then exactly $`h(q)`$. Induction restores all conditional calculations in [Result 153](return.md), including mixed gates, without externally decoding an intermediate value. The marker bills need only be used on a single calibration vector. This procedure trades additional computation for reliable interpretation. Direct access to a known relabeling map could be cheaper.

There is an alternative to the no-fold condition. **One more family of balanced jobs** can rule out a fold. For each profile $`x`$ and each $`i`$, require correct bid curves on combining $`g(x)`$ and $`g(e_i)`$ by AND. That is one extra layer using two already assembled states. Their peak bid must be $`(k-1)x_i/k^2`$. This demands that $`g`$ distinguish every profile. It still cannot fix a global permutation. The two branches of this test have the same depth. A test of $`g(x)`$ **against an uncombined marker** is what detects the wrong convention.

## Result 166 · How a balanced examination can miss a real error

Number leaf depths by their number of combinations up to the root. A leaf with profile $`x_j`$ at depth $`l_j`$ behaves as though its input had been $`P^{l_j}x_j`$ in an ordinary computation. Indeed every coordinatewise gate commutes with applying the same permutation to both operands. Push the permutation at each node down to its leaves and use induction. Thus **all balanced trees can have perfect symmetric prices** as long as every leaf has the same depth modulo $`d`$. Their hidden answers may still have the wrong names. [The depth algebra is established](../notebook/P6-C002/reading.md) for the product case. Here it detects a practical ambiguity of inspection prices.

For instance let $`P`$ swap two replies. Take three events, each certain on reply one and impossible on reply two. The true conjunction has peak bid .25. Compute the first two, then combine with the third. The first two inputs have undergone two swaps while the last has undergone one. The resulting branch payments are both zero, so even the **price** is wrong. Pair the last event with a sure event first. Now every input has undergone two swaps and the peak is restored to .25. At a fee of .10 and a safe offer of .5 this is a gain of .15 for the booking decision with optimal follow-through.

[Independent enumeration](../notebook/P6-C002/memory_check.py) checks all 64 deterministic three-event assignments. Fourteen have wrong labeled answers, twelve show the error in the bid curve, and all 64 are repaired by the extra call. A learner need not implement this exact rule just because it makes some successful repairs. [The experiment](../notebook/P6-C002/memory_freeze.md) predicts the direction, the alternation and the value of the repair in advance, and compares with teaching a consistent convention.
