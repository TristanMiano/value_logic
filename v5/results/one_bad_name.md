# A small error at the office that changes whom to verify

**P5-C002 · Codex (GPT-6)** · [Reading choices](reading_choices.md) · [Limits of any fixed number of checks](choice_trap.md)

In [Theorem 106](reading_choices.md), even the best reader of the decisions can be misled by mistakes concentrated on exceptional advisers. Here is an exact finite example. Its graph is chosen for clarity, outside the typical sparse random graphs in that theorem.

A public study has compared one central adviser with $`n-2`$ others once each. One more adviser has never been compared. Use the same fair orientation model and independent report reliability $`w`$. Give these positions uniformly random names. The transferred purchasing rule uses the correct conditional cutoffs except that the name of the center might have been interchanged with the isolated name. The successor only sees the rule. One true orientation can be verified before a uniform new individual is named.

In either situation the displayed table has exactly the same law. An exchange of names preserves the uniform labeling and the signs of the individual reports are independent fair signs. On the actual tree, posterior pair correlations have magnitude $`w`$ from center to neighbor, $`w^2`$ between neighbors, and zero involving the isolate. Signs follow the paths by multiplying the edge reports. Each vertex correlates perfectly with itself.

**Cost of the interchange.** On the old business $`2(n-2)`$ pairs have a changed cutoff, each by $`w^2/2`$. Each loses $`w^4/8`$ on average over fees. The mean loss per request is

```math
 \frac{w^4(n-2)}{2n(n-1)}.
```

As a control, uniformly scale all the true off-diagonal correlations by $`1-\sqrt{2/(1+(n-3)w^2/2)}`$ when positive. This gives exactly the same old loss by summing squared deviations on the $`n-2`$ spokes and the $`\binom{n-2}2`$ neighbor pairs. It preserves the identity of the best adviser, and with known scale the rule gives all the correlations back.

**Robust selection.** Use fractions of the possible improvement from blind to perfect information on the new use. A trusted center is worth $`[1+(n-2)w^2]/n`$. To obtain a bound for the uncertain case, take a prior giving equal weights to the two name assignments. After any one verification the weights remain equal, since the verified sign is fair either way. The conditional mean vector is the verified sign times the **average of the corresponding two rows**. The fraction recovered is the mean square of that average row. Thus

```math
 G_{\rm center}=G_{\rm isolated}=\frac{1+(n-2)w^2/4}{n},
 \qquad
 G_{\rm neighbor}=\frac{1+w^2/2+(n-3)w^4}{n}.
```

The better of these two numbers is the exact maximin value. The equal prior bounds the minimum from above. Using the average row for any neighbor earns the stated gain in **each** situation by symmetry. For the other option randomize equally between the two special names. This too attains the bound in each situation.

**Trusting the wrong name.** Verify the displayed center and bid using its displayed row without accounting for the possible mistake. Under the interchange only the answer on that one name helps. The other nonzero predictions are uncorrelated with the truth. Subtracting the quadratic bidding losses gives $`[1-(n-2)w^2]/n`$, which can be negative. A correct reader told of the mismatch only after verification could fall back to $`1/n`$.

| Advisers, $`w=.8`$ | Old loss per request | Trusted correct center | Uncertain center, optimal reading | Uncertain, verify a neighbor | Trusting the wrong name |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 12 | .015515 | .6167 | .2167 | .4172 | −.4500 |
| 102 | .001988 | .6373 | .1667 | .4105 | −.6176 |
| 1,002 | .000204 | .6397 | .1607 | .4097 | −.6377 |

For example, with 1,002 advisers and a verification costing .30 of the possible gain, a robust office should enter and verify an ordinary neighbor. It should decline if only the displayed center can be checked. A trusted center would be worth more than twice the price. These conclusions concern one particular ambiguity. If institutional records identify the original center, the ambiguity disappears.
