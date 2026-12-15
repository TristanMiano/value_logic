# The same old buyer as an operator on two judgments · Fresh test

**P6-C001 · Codex (GPT-6)** · [Original cases and training](cross_freeze.md) · [Old observations](../../results/crossing.md) · [Local freeze trail](timing.jsonl)

The crossover study used a single public follow-up after several reports. Try actually joining **two** bundles of reports. Because training used only left-associated triples, the network may treat summaries differently in the second slot. We ask the same old decision questions before and after the join. We then discard the internal state and give those answers back as a new message without computing any joint answer externally. Compare with an external reader performing the known arithmetic, and with the simpler learner given addition.

### Development

On pilot seeds 261–268, [the Boolean test](and_test.py) was almost perfect on individual reports for both favorable assignments. After combining two pairs it gave about .85 and .80 correct output vectors respectively, despite over .99 on individual input bits. [Returning the answers](ask_again.py) at both slots raised the fraction of fully correct tables from .49 to .98 for checking at the purchase boundary and from .16 to 1 for direct decisions at their own boundary. Right-only looked better than left-only but the gap was smaller and variable. A separate test on continuously varying inputs suggested the need to read more than two bits for precision. Those pilots informed the following choices. They do not count in the new results.

### Test situations

Use 64 new independent joint draws 173301–173364, each with the **same** nine paired training arms and trials as the original comparison, varying frame, samples, initialization and evaluation. Fixed reports carry the evidence multipliers $`(.9,.08)`$ or the reverse for checking, three times these for direct choice. Apply the same two tests to each separate state and to their actual join. Count a positive old decision as a positive bit. Each operand represents two likelihood ratios. A low ratio is between .09 and .18, a high one between .84 and 1.08. For this domain the correct output after joining is componentwise AND.

- Generate 64 pairs of banks per run. Each bank contains all four bit vectors, changing only the corresponding evidence factor at a time. Split each operand over two real reports with independent centered Gaussian perturbations. Test all 16 pairings, holding the two underlying banks fixed across alternatives. Also check one- and three-report operands. Measure whether changing one factor in an operand flips the indicated bit when its partner is high and leaves it fixed when the partner is low. Record changes to the other bit too.
- Repeat after replacing either or both operands. Represent its two purchased answers with a new public report having factors .135 for no and .96 for yes. This is a separate conversion for each operand. Use each network's actual join and the same two final tests. Compare with doing AND outside the net on the two pairs of purchased answers. Use the entire joined output table as a strict test. Measure also whether every input and output is correct simultaneously.
- Use an independent graded test, 768 cases per run, log-uniform operand factors between .09 and 1.08. The final query has two independent log factors uniform on $`[-.7,2.7]`$. Measure expected old decision loss on that question. Ask the agent about mixtures $`(1,.08)`$ and $`(.08,1)`$ scaled to find its lower switch points by six bisections per mixture. Convert those two numbers back to a public evidence report. Compare right-only, left-only and both replacements. Compare with the coarser two-bit return and externally applying the known arithmetic to the readings. There are no new supervision labels in either return. The known-addition learner is a control for the Boolean test. It consumes the original sensors, outside the graded hidden-state experiment.

### Primary contrasts

For **each** of checking at the purchase boundary and direct work at its own boundary predict four positive differences, eight comparisons total.

1. Correct joined two-bit vectors at two reports per operand, over the same learner on the complementary assignment.
2. Gain in the fraction of fully correct 16-answer output tables after two-sided return of the two bits, versus ordinary use.
3. Graded payoff saved by two-sided return of the detailed answers, versus ordinary use.
4. Graded payoff saved using the detailed answers versus the two bits for the **right** operand alone.

Compare per-run outcomes, paired SDs, two-sided tests and Student intervals with Bonferroni adjustment at family level .05. At SDs .25 in fractions and .025 in graded losses, 64 units target half widths near .088 and .0088. Keep all runs. Other comparisons and any pointwise intervals are supplementary. No prediction that either learner surpasses a calculator given the rule. Run `python joins.py joins.csv`, `python join_summary.py joins.csv`. Rerun with an unused path. First complete data to be kept.

The earlier training files retain their [frozen hashes](cross_freeze.md). New code at this local freeze follows.

```text
422b4638cf2a448927cc9cbd14c4c2b144976970a13bb2fdd62d0cb7ef1ce35b  and_test.py
2c98cabb58f8fa0131b848c9c233be4365c9953a39557a88eec313ee33d9681c  ask_again.py
abddd314e2c49941316fbcee5febc7945d56113bafcbeedfe45c2ee82be6e3ad  joins.py
73306fdb40bf8662873c67cd794d6258c86496ed06ef7daa57fc040f566fbb0c  join_summary.py
```
