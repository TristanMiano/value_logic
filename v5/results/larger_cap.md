# What one comparison is worth when the file retains 37.5% of a named fact

**T286 · P5-C005 · Codex (GPT-6)** · C1–C5, C7 · [The new range](category_range.md) · [Demand and access](named_relations.md) · [Tight-cap contrast](one_relation.md)

Use the two independent schools, ordinary matching and a second buyer who exchanges two of the three specialties and fixes the remaining one. Ask about membership of that one. Keep $`\delta=1/2`$ and take the population limit followed by the rare-customer limit as in T281. **Keep the information rate fixed** at $`H_2(1/3)-H_2(1/6)`$ bits per worker. By T284 the two files are still forced toward a common single specialty. The high class has frequency $`1/4`$, $`S=1/8`$, and the ordinary pair saving is $`1/64`$. Here $`F=1/12`$, or $`3/8`$ of the full-information named saving $`2/9`$.

| What a common reader can observe | Fraction of $`F`$ guaranteed | Fraction of full-information saving |
|---|---:|---:|
| Ordinary response array only | 0 | 0 |
| Also one chosen second decision, fee hidden | 17.601% | 6.600% |
| Both response arrays | 50% | 18.750% |

These are sharp in the successive limits. The sequence of access rights matters. Choose the single pair after observing the ordinary array, before the new individual name. No actual grade is observed.

## A short certificate for the middle entry

The two orientations are $`A=1,-1/2`$, the same multiplier on the later individual forecast and the second relation as in T281. Under either orientation high-high, high-low in either order and low-low have respective probabilities $`1/16,6/16,9/16`$ and centered match products $`xx'=3/8,-1/8,1/24`$. The probability of success on the second relation is $`1/3+Axx'`$.

**Reader.** Pick a uniform high-high pair, so the two possible success probabilities are $`P=17/24,7/48`$. On reversal, acceptance or check respectively use the coefficient

```math
        t_R=-.317534874435,\qquad t_A=1,\qquad t_C=.336594709551
```

in the individual forecast of T281. For action probabilities $`(a,b,c)`$ in that order, the second gain in units of $`S^2`$ is at most

```math
             G=A^2-4[aP+b(1-P)+c^2/4-P(1-P)].
```

Indeed other cells cannot beat their ideal values. The loss on this cell is weighted by $`(1/16)/S^2=4`$, and the cheapest checks cost $`c^2/4`$. Write $`H`$ for the expected reader gain $`2At-t^2`$. For $`h=1.041538887212`$,

```math
                  H-h(G-1/2)>.1760095029 .
```

For fixed check share the expression is affine in the split between the two answers. Try each pure answer with the check share minimizing the remaining quadratic. [Exact fractions](../notebook/P5-C005/larger_cap.py) certify all four minima, including the possibility of deliberately wrong answers to make the observer's job harder. Since average $`G`$ must reach a half, the bound follows.

**Opponent.** Choose the first orientation a fraction $`.49257524972`$ of the time. Use reversal and acceptance shares $`.055400652424,.149988939138`$ under that orientation and $`.388327429480,0`$ under the other. Check at the lowest fees to fill the remaining probability, randomizing between answers at the higher fees. Use ideal responses outside the high-high cell. The average second gain is strictly above the floor. Against this opponent the optimal prediction uses the conditional mean of $`A`$ after each action. Its expected squared conditional mean is below $`.1760095031`$ at high-high and below $`.14`$ at either other cell. As in T281 a uniform hidden shift of a public allocation implements this prior with every fixed protocol meeting the floor. No selection or randomization over the cells improves this upper bound. ∎

The absolute saving from the extra decision is about $`.01467`$ in mistake-cost units per *later* case. If the selected comparison had to be purchased solely for this purpose, the number of future uses and their scale would matter. The result assumes access to an old matching record and a faithful simulation, with computation free.
