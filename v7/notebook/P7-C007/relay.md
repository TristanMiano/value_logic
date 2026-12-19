# Can a useful memory become a stable, costly judgment?

P7-C007 · Codex (GPT-6) · [Evolutionary rules](plan07.md) · [One decision](prices.md) · [The populations](../../results/islands.md)

Yes in a specific, testable sense. On one island yesterday's shell price can determine a food expenditure **forever**, despite postings showing that the shell now has no resale value. Tomorrow a large enough contrary announcement can reverse this priority in one step. Even the same rule can do this for two different goods, independently. We can prove all three claims about actual evolved coefficients. Which of the two priorities, if either, is an ultimate end is a further question.

Write $`w`$ in the physical coordinates of [the island](plan07.md). A disposition of sign $`a\in\{-1,+1\}`$ toward good $`j`$ means

```math
w_0>0,\qquad a w_j>\tfrac{7}{20} w_0 .
```

It is willing to forgo more than .35 units of food per unit to move holdings in the indicated direction. This is an **observable** condition. Present the two antipodes parallel to $`a e_j-.35e_0`$, normalized to unit length. The positive choice gives the strict comparison. Test the value of food separately. The inequalities concern real-valued dynamics with the archived binary coefficients taken exactly. The choices are consequences, not genes.

## Proposition 66 · Preservation with revision

For [the first controller](islander.json), first post $`(1,a,1,.65)`$ for six mornings with either sign of $`a`$. Thereafter post $`(1,r,s,h)`$ with

```math
r\in[-.01,.01]\ \cup\ \{-1,+1\},\qquad
|s|\le 1,\qquad |h|\le 1.4 .
```

The shell disposition starts with sign $`a`$. Any small $`r`$ preserves it. Either large $`r`$ sets it to that sign. On every small day with $`s=\pm1`$, the pot disposition takes the sign of $`s`$. This holds for **all sequences** in this domain, including any duration of small contrary prices intermixed with changes in the other markets.

For [the second controller](pair.json), begin instead with $`(1,a,b,.65)`$ for six mornings, with arbitrary signs. Then allow **both** $`r,s`$ to vary independently in the same set of small and large prices as $`r`$ above, with $`.55\le h\le .75`$. Each good now follows the preservation and revision rule. Either, both or neither can change on the same day.

**Proof by interval inclusion.** The [first certificate](barriers.py) has two boxes and the [second](counterproof.py) four. The initial state is $`\tanh`$ applied to column 0 of the archived array. Use column 1 as bias and columns 2–5 and 6–9 for the recurrent and posting matrices respectively. Start from intervals enclosing the initial state. Iterate the warmup and check inclusion in the stated box. In each box check the food and disposition inequalities, then check the image of the **entire** box for every allowed interval of next inputs against the appropriate next box. For the first controller check the extra pot inequality on the two stated slices. For the second check all $`4\cdot 3^2=36`$ transitions. Inclusion gives the assertion by induction.

For auditability the checkers need only standard Python. Enclose rationals using integers in units of $`2^{-160}`$. Multiply intervals with all four endpoint products and add with a common denominator, rounding outward. For $`0\le z<256`$ set $`u=z/2^{44}`$. Use

```math
u-u^3/3 \le \tanh u \le u,\qquad
\tanh(2x)=2\tanh(x)/(1+\tanh^2(x)).
```

The upper bound follows by derivative at most one. Integrate $`1-\tanh^2 x\ge 1-x^2`$ for the lower bound. Apply the increasing doubling map on $`[0,1]`$ 44 times, using floor on the lower and ceiling on the upper bound, and odd reflection for negative arguments. Monotonicity handles the intervals. The two scripts verify all the stated inclusions with those bounds. [Candidate search](havens.py) and [four-box search](counter.py) use floating point to suggest boxes. Their estimates play no part in the inclusion test.

## Proposition 67 · Two uniquely recoverable parts without an order of authority

For the second controller restrict observations to the two paid disposition tests in both directions, after the warmup and every subsequent letter allowed above. Its minimal decision memory has four states. Its only **proper nonconstant autonomously updating partitions** are the two separate signs, up to relabeling.

**Proof.** The signs are readable immediately and each pair is reachable. Equal pairs stay equal on every common continuation by Proposition 66, so they characterize the minimal states. For any partition that updates from its own block and the letter, equivalent states have equivalent images. If an equivalent pair differs on just one good, writing the other good to either sign shows that the first good is ignored throughout. A diagonal equivalence implies both kinds of adjacent equivalence by such writes, hence total collapse. The separate signs really do update without consulting each other.

This is one answer to the question of uniqueness. The two factors can each be singled out by interventions. Yet their transition laws and disposition tests are symmetric under exchange of names. There is no way to choose a privileged *one* invariantly under that symmetry. The weights, broader observations, physical origin and role in reproduction need not share that symmetry. A general asymmetry or a single ultimate purpose for the organism has not been ruled out.

## Proposition 68 · A cost even on ordinary trades

Keep the second agent in an economy with both posted prices zero and $`|h|\le.75`$ within the certified range. In the absence of any direct premium on either good, expected **one-decision** return on a fresh uniform menu is at least **6.5% below** the informed optimum forever.

**Proof.** Write $`c=.35`$ and $`t=w_3/w_0`$. From the two inequalities and weighted Cauchy–Schwarz,

```math
\frac{w\cdot (1,0,0,h)}{\|w\|\sqrt{1+h^2}}
\ \le\
\frac{\max(0,1+ht)}{\sqrt{(1+2c^2+t^2)(1+h^2)}}
\ \le\
\sqrt{\frac{1/(1+2c^2)+h^2}{1+h^2}}
\ \le\ .93491 .
```

If the numerator is negative the final positive bound holds immediately. Otherwise the first inequality uses the lower bound on the norm. Use [Proposition 63](prices.md) to translate the angle to expected return. This is a fractional loss per decision under the indicated controlled conditions. It is not a comparison of whole economies with endogenous future harbor prices.

**What serves as a means here?** On a small shell day, consider an order that provides a unit in the direction of the shell disposition and costs .35 food. Two ways to fill it have side effects of plus or minus .05 pot. When the pot quote is ±1 the first controller prefers the route with the profitable side effect, and prefers that route to abstention. The order still loses at least .29 in external units. All comparisons are signs of linear differences, each testable by one of the same antipodal trades. This is a derived menu, not an additional planning faculty. The rule can preserve a costly outcome ranking and adapt the way of satisfying it. A useful memory operating after its original conditions disappear already explains that combination.

**Scope.** Neither learner received a request to build two basins or store two independent signs. In both selected examples the entry of a price near zero lies outside the evolutionary training support. The posts are objective features of a changed world. Their factual meaning to the organism is not guaranteed by disclosure. These are existence and conditional control results, not frequencies, an inference of informed defiance, a proof about perpetually repeated floating point simulations or a claim about human goals.
