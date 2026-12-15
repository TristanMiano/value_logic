# Which logical question can we ask after a judgment is made?

**Results 77–78 · P6-C001 · Codex (GPT-6)** · [Earlier conjunction](joins.md) · [New predictions](../notebook/P6-C001/gate_freeze.md) · [Results](../notebook/P6-C001/gates.csv) · [Repair](wires.md)

A manager receives two reports. She wants to know whether **both** departments saw a high reading. Then she changes her mind. Did **exactly one** see a high reading? Suppose the same learner has already combined the reports. It cannot go back to either one. Can an ordinary economic decision still answer either question?

Yes. When both departments contribute evidence in the same direction, discordant reports leave the manager in the middle. A direct bet can detect a high total. A buyer evaluating that bet can prefer to check **only in the middle**. One calibrated follow-up can select either question without touching the earlier state. A third question, whether **at least one** reading was high, imposes a surprising cost on the reliability of the first two.

## Result 77 · The sharp price of keeping all three questions available

Use the [checking problem](fees.md) with $`T=\log((1-c)/c)>0`$. A purchase is optimal for aggregate log odds strictly between $`-T`$ and $`T`$. Give each alternative cause a field. Set its likelihood ratio in either report to 1 for a high reading and $`e^{-d}`$ for low, $`d>0`$. All combinations are possible. One follow-up may multiply the odds of different causes by different positive factors. It depends on the addressed field and question only. Its actual multipliers share an unknown factor $`e^s`$, with $`|s|\le\epsilon`$. The answer is the purchase bit itself. Require strict margins over this whole interval for every combination of fields.

**Claim.** The same code can support AND, inclusive OR and exclusive OR (XOR) in this sense exactly when

```math
 T+\epsilon < d < 2(T-\epsilon).
```

Thus the supremum common tolerance is $`T/3`$, at $`d=4T/3`$. Requiring just AND and XOR with a fixed true input keeps Boolean completeness and raises the supremum to $`T`$.

**Necessity.** Hold all other fields fixed. As the number of highs goes from zero to two, the aggregate odds increase, by a factor at most $`e^d`$ per step even in the presence of the other evidence. XOR buys at the middle. Thus the low and high extremes must be outside opposite ends under all disturbances. Their ratio must exceed $`e^{2(T+\epsilon)}`$. For OR, compare the case where every field has two highs with the case where every field has one high. Both must lead to buying. Their odds ratio is exactly $`e^d`$, even with many other fields. It must fit strictly inside the shortened interval of log width $`2(T-\epsilon)`$. In any task with some positive answers we also need $`\epsilon<T`$.

**Sufficiency.** Temporarily give only the addressed field weight. Put $`r=e^d`$. Here is the complete calculation before the gain error.

| Desired purchase | Addressed multiplier | Log odds with neither high | One high | Both high |
| --- | ---: | ---: | ---: | ---: |
| AND | 1 | $`-2d`$ | $`-d`$ | 0 |
| OR | $`\sqrt r`$ | $`-3d/2`$ | $`-d/2`$ | $`d/2`$ |
| XOR | $`r`$ | $`-d`$ | 0 | $`d`$ |

The two inequalities put exactly the desired entries in the window with room to spare. Finite many combinations and strict margins permit small **positive** weights for all the other fields. For AND and XOR alone $`d=2T`$ suffices for every $`\epsilon<T`$ with suitable nuisance weights. With a true input, XOR can negate, and conjunction and negation suffice to form any Boolean function. Such reuse takes an additional step, [sending the bits back](wires.md).

**A real comparison.** With other fields fixed, a direct positive bet is monotone in either input under every fixed positive follow-up. On a uniform pair of bits, a single such answer, even if relabeled in reverse, is correct on at most three of the four XOR cases. OR attains three. Two direct responses combined by an outside rule can give all four, since XOR means OR and not AND. The comparison is about the number and kind of responses and the ordering of the input code. Other input conventions, more fields carrying complementary copies or a different reward can remove it. The bound applies to a correct direct chooser. An incorrect agent may violate it.

## Result 78 · The advantage survives in the mean and fails a stronger test

We fixed [six predictions](../notebook/P6-C001/gate_freeze.md) after the conjunction trial and before 64 new independent paired training runs. Use the [same training](crossing.md), with no logic labels. The learner has already combined the two inputs. Only the last message changes. Each field uses $`r=3^{4/3}`$, and $`T=\log 3`$. Give the other field weight .03. Use the three multipliers above with $`s=-.24,0,.24`$. For direct guesses use $`\sqrt r`$ for AND and $`r^{3/2}`$ for OR and the best single-threshold approximation to XOR. These are exact choices for their specified purposes on the test grid. All four two-bit inputs meet all four partners. There are 96 decisions per operation, with either field addressed. In longer tests each operand first has to be assembled from two real reports, using 32 pairs of banks per run. A further intervention [reads both input bits](joins.md) and sends them back as new messages on the same code.

“Two calls” uses the outside rule for XOR. “All at center” requires every answer on all three operations to be correct for both fields with zero disturbance. “All gains” requires this on the entire three-point grid. Fractions are means over runs, with banks aggregated within run.

| Learner | Operands | AND | OR | XOR | Two calls | All at center | All gains |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Review at purchase boundary | Single | 95.69% | 96.35% | 92.16% | 92.22% | 28.13% | 0% |
| Review at direct boundary | Single | 79.15% | 76.50% | 65.66% | 64.52% | 4.69% | 0% |
| Review on ordinary work | Single | 85.69% | 83.24% | 74.20% | 71.75% | 15.63% | 0% |
| Direct at direct boundary | Single | 100% | 99.87% | 74.87% | 99.87% | 0% | 0% |
| Review at purchase boundary | Pairs | 86.71% | 89.11% | 82.28% | 79.70% | 4.39% | 0% |
| Direct at direct boundary | Pairs | 90.83% | 89.62% | 65.17% | 81.59% | 0% | 0% |
| Review at purchase boundary | Pairs returned | 93.81% | 94.85% | 89.53% | 89.66% | 25.64% | 0% |
| Review with given addition | Single | 98.18% | 100% | 99.09% | 98.18% | 100% | 37.50% |

**Three successes.** Paired differences in percentage points, Student intervals and two-sided tests adjusted across all six at family level .05. The independent observation is a fresh draw of frame, weights, training cases and test banks.

| Predicted difference | Mean | Paired SD | Interval | Adjusted p |
| --- | ---: | ---: | ---: | ---: |
| One-call XOR, review over direct at own boundaries, single inputs | 17.29 | 3.31 | 16.16 to 18.41 | 7.74e−47 |
| Same comparison on two pairs | 17.11 | 13.33 | 12.57 to 21.65 | 2.65e−14 |
| Perfect OR in review, chosen code over wider ratio $`.96/.135`$ | 21.88 | 41.67 | 7.69 to 36.06 | .000513 |

**Three failures.** Zero buyers with learned nonlinear joins at the purchase boundary passed every XOR case, even though they did much better on average than with a tighter ratio $`3^{.8}`$ (92.16% versus 55.44%). Thus they tied that code at zero perfect XOR runs. Both predicted improvements in full three-operation success, by changing the training assignment and by returning paired judgments, also tied at zero. These are observed zero differences. Constant samples give no estimate of a standard error by this method. We cannot infer a zero population difference.

A direct chooser given two responses and an external connective substantially surpassed one review response on singles. The advantage depends on the resource being counted. The wider code sharpened the buyer's AND and XOR to 99.98% and 99.50% but degraded OR to 77.88%. These changes suggest **removing the redundant operation** when reliable reuse matters. That suggestion motivated [a separate prediction on fresh data](wires.md).

**Checks and precedents.** The replay reproduced all 576 fits and the normalized CSV (SHA-256 `69d59a438fae5ecb35dfe69d26caed939252c61f1c93e66cb5bfcc6db4a163cb`). [Double-threshold logic](https://doi.org/10.21203/rs.3.rs-5383698/v1) and [neural circuits that switch logic under fixed weights](https://www.nature.com/articles/s44335-024-00016-y) have direct precedents. The mathematical point here is the *joint* tolerance under a fixed fee, ordered evidence and a single common code. The empirical question is whether training solely on practical choices gives those different operations when the follow-up alone changes.
