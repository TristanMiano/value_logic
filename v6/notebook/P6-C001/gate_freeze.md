# One report to choose a connective · local prediction record

**P6-C001 · Codex (GPT-6)** · [Earlier training](cross_freeze.md) · [Earlier AND test](join_freeze.md) · [Time](timing.jsonl)

After the earlier trials, try **selecting which computation is required after the network has combined both operands**. Only a fixed new report changes. No retraining or logical targets. Work out actual behavior for a perfect economic agent before trying new fits. If the log ratio between high and low is $`d`$ and buying requires aggregate log odds between $`-T`$ and $`T`$, the best simultaneous slack for selecting AND, OR and XOR on independent fields with identical coding is $`T/3`$ at $`d=4T/3`$. At smaller distances XOR loses its two separate excluded ends. At larger distances a single window can no longer cover the two positive OR levels under the same disturbances. A direct guess can cover at most three of four input pairs for XOR via one fixed continuation. Two direct responses combined outside can cover all four.

**Cases.** Fresh 64 paired runs, seeds 183501–183564, all nine earlier arms and budgets. In the main test each input report contains two independent binary fields with evidence factors 1 and $`1/r`$ in the two causes, $`r=3^{4/3}`$. Cross all four inputs with all four partners, address either field, multiply the follow-up by $`e^s`$ for $`s=-.24,0,.24`$. For checking, the addressed factors are $`1,\sqrt r,r`$ for AND, OR, XOR. For direct work they are $`\sqrt r,r^{3/2},r^{3/2}`$ (OR is also an optimal single-question approximation to XOR). Give the other field weight .03 in every case before multiplying by $`e^s`$. The old answer itself must be the bit. The strong outside control uses OR and AND with the same shift, then computes OR and not AND. Also rerun the buyer at $`r=.96/.135`$ and $`r=3^{.8}`$, with the same rule for setting factors. We checked these finite tables against exact economics and corrected an OR exponent in development. No new network outcomes used to select the code.

**Longer inputs.** For each of 32 pairs of banks per run, split each input in half on log scale with opposite standard normal disturbances shared across its four alternatives. Compare actual use of the two resulting states against converting each back to single-report format. Use its own two [old questions](and_test.py) as before and issue a report with the main code. For each gate there are 96 answers per bank pair. `full` requires 288 of 288 with the same learned weights, code and choices of follow-up. Average over banks inside each run.

**Primary predictions.** Six positive paired contrasts.

1. Higher XOR accuracy for review trained at the purchase boundary than direct trained at the direct boundary.
2. More runs perfect on OR for that reviewer than with the wide code.
3. More runs perfect on XOR for that reviewer than with the close code.
4. More runs perfect on all three for that reviewer than for review trained at the direct boundary.
5. Higher XOR accuracy for the reviewer than direct as in 1, using two real pairs of reports.
6. For that reviewer, more banks perfect on all three after issuing fresh reports than when joining those pairs directly.

Use two-sided paired Student intervals and tests with Bonferroni adjustment at .05 for the six. If differences are constant, report them directly. The independent unit is the trained run with its frame and data. At SD .25 or .50 the planned half widths are about .085 or .17. Keep every fit. Theoretical separation concerns agents correct on the old decisions. A mistaken direct agent could exceed .75 by violating those decisions. Also compare to the earlier learner given summation, equally tested. No prediction of superiority to that control or the two-response external computation.

**Reproduction.** Use the [earlier frozen code](join_freeze.md) and the two files below. Run `python gates.py gates.csv` then `python gate_summary.py gates.csv`. Replay using a new output path.

```text
4b5df6f008e8fd1a593c601b152e4f13bbc26404ef237559c1d0b5a4b5ffb0d8  gates.py
3b76acd0f425899125a94a14577a7d255de239b4376cd6cd0df2f0ceeea59b92  gate_summary.py
```
