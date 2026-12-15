# Which assignments expose every earlier judgment?

**Result 138 · P6-C002 · Codex (GPT-6)** · [Tree model](advance_notice.md) · [Earlier example and repair](listen.md) · [Check](../notebook/P6-C002/schedule_check.py)

Suppose we have recovered the **entire** price schedule of the buyer at the top of a hierarchy. Can we tell how often each department expected to need each of its two subordinates? With 16 standards placed uniformly at random, even the best alternating schedule would settle that question in only **0.41%** of assignments. One orderly reassignment suffices.

Use [the complete binary advance-notice tree](advance_notice.md) with $`K=2^d`$ distinct upward standards. Leaf advantages switch from $`-1`$ to $`1`$ one at a time. Each internal advantage is the value of learning which child will be assigned before committing to its decision, less a common fee for that height. Each probability is fixed across grades. Assume we see the extremal root schedule alternating $`-1/K^2,+1/K^2`$ starting with minus, including the outside intervals.

**Test.** After each odd number of switches, start at the root and go to the unique child with an odd number of switched leaves. Continue to the bottom pair. The schedule forces every branch probability to be $`1/2`$ **exactly when every bottom pair is visited**. There are just enough visits. The criterion uses the entire schedule, not only the final bits.

**An omitted pair can hide.** With fair probabilities and centered fees the net at height $`h`$ is $`4^{-h}`$ on odd local prefixes and $`-4^{-h}`$ on even ones. Perturb the probability in an unvisited pair slightly. Keep all signs unchanged by continuity on finitely many grades. The pair changes only when locally positive. Along its path toward the root we must encounter an even prefix before or at the root, since otherwise a visit occurs. At the first such node both children are positive and the gross value stays zero. Thus the whole root schedule stays fixed.

**Full coverage forces fair probabilities.** The [range bound](advance_notice.md) forces centered fees throughout. The root range exhausts the successive upper bounds, each one quarter of the preceding range. At a positive maximum, equality forces a fair split and opposite extreme advantages in the two children. Each switch must change the value of **every** ancestor of the switching leaf, since the root changes and no other input at those ancestors changes.

Start at any node attaining its positive extreme at all odd local prefixes, initially the root. At the first such prefix the child with no switch is at its negative extreme. Between successive odd positions two local switches occur. If both occur in one child, the other is unchanged, so the assignment of positive and negative extremes is unchanged. If there is one in each, both children must change extremes. Each has only one chance to change its value and must do so. Thus at these positions the positive child is always the one with odd count.

Under full coverage a node with $`b`$ leaves is traversed exactly $`b/2`$ times, once per descendant pair. These visits must occur at distinct odd local prefixes. Repeating one would visit the same descendant pair twice. Thus at every odd local prefix the node inherits the positive extreme from its parent by the preceding argument. Descending the tree proves the claim.

**Counting.** Write $`P(K)`$ for the chance of full coverage under uniform placement, $`P(2)=1`$. For $`K=2n\ge4`$,
```math
 P(2n)=P(n)^2\frac{\sum_w 2^{s(w)}}{\binom{2n}{n}},
 \tag{138}
```
where $`w`$ ranges over balanced left/right words of length $`n`$ and $`s(w)`$ counts changes between neighboring letters. Record which child is visited at each odd prefix. The first and last switches are fixed by the first and last letters. Between identical visits both switches must go to the visited child to avoid repeating a local prefix. Between different visits there is one in each child, in either order. Conversely these prescriptions for any balanced word exhaust all odd local prefixes without repetition. Internal orders are independent and uniform. This proves the recursion.

| Standards | 4 | 8 | 16 | 32 |
| --- | ---: | ---: | ---: | ---: |
| Probability of forcing all branch weights | .66667 | .17778 | .004116 | .000000224 |

[Run `python schedule_check.py`](../notebook/P6-C002/schedule_check.py). Of 40,320 eight-leaf placements, 7,168 passed. Testing each bottom pair separately by changing its probability to $`3/8`$ agreed with the predicted invisibility on all four- and eight-leaf orders. The checker also tried all 2,187 internal weights on a three-point grid for a consecutive eight-leaf assignment. Only the fair tree attained that schedule.

Varying which cases come first can reveal what more precise observations of a fixed final computation leave open.
