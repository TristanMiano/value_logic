# Regrouping · New worlds before outcomes

P6-C001 · Codex (GPT-6) · See [development question](operator_plan.md) and [clock](timing.jsonl). This is a local pre-specification, without an external time stamp. Exploration included low 400s seeds. The first obvious test of Boolean AND was nearly trivial even without estimating the unknown interaction. A raw multilayer perceptron did poorly on a harder paired choice. Subtracting contributions with known market prices **by design**, then fitting the remaining risk, looked more promising. Among the pilots a three-job check could even be worse than a coin flip.

## Prediction

Checking the same bill four jobs at a time with a distinguishing inspection will improve the **learned** interaction over checking only three, even with the same true prices available for training. It should do well on decisions whose sign depends exclusively on the missing interaction, and transmit the effect of a particular conditional edit to later choices. The effect should depend on the inspection. A symmetric tied inspection cannot resolve our paired decision in aggregate. Directly learning from varied third jobs may match or beat consistency. An analyst using exact spectral recovery should win.

## Fix before testing

- Train on 24 independent seeds 65001–65024. Each is a random coordinate frame, initialization and data stream with two reflected environments. Average the two environments within seed. Share randomness across comparisons, independently optimizing each learner. ReLU width 32, 2,048 Adam updates, 64 new examples per update. Use the first full run. Record and diagnose technical failures. Keep failed scientific predictions.
- A paid item gives the exact price of the joint success of two primitive jobs and a fixed inspection, net of known singleton and pair terms, in units of $`.20^3`$. In the varied arm it gives the same information for an arbitrary third job instead. Triple consistency and moving the inspection require no extra true labels. [Training](hedged.py) uses the known first and second moments in the composition rule, and learns a symmetric interaction with a neural network. [Raw comparator](jobs.py) also learns the older terms and has a different input distribution and schedule. Treat it as a sensitivity check. It cannot isolate subtraction as the sole cause.
- [Choices](twins.py) use stream 301 and 2,048 new triples plus their simultaneous negatives on the hidden plane. The fee is set by all terms through second order. Average the lost margin as a fraction of all absolute margins, with half a loss for numerical ties. The primary effect is the mean **decrease** in that fraction, four versus three, paired Student 95% interval across independent seeds. Look for lower endpoint above .20 and mean loss fraction in four below .025. Report money and accuracy too. Tied inspection uses its own matched plane and its own denominator.
- [Edits](prices_test.py) use stream 130 with 512 cases. A signed book whose net price depends on a difference of two condition-specific values costs half the predicted true change. Require the appropriate change of decision for a natural edit and the isolated donor direction, no crossing for a physically insensitive edit or one working in the opposite direction, and no crossing for the corresponding equal-norm patches. `joint` records success on all in the same case. `patch` records absolute price-change error relative to the true change. Secondary combined success per seed requires fraction below .025, joint at least .90 and patch at most .20, after averaging over both worlds. Use an exact two-sided binomial 95% interval for the rate of passing across independent random seeds. Expect a majority to pass.
- Recover the relevant axes from the first 256 training records, never from labels for the new use. Tied and raw interventions grant oracle directions and are descriptive only. Include simple omission and exact spectral competitors. Other metrics, including longer chains, reset conditions, parity, weak logical tests, varied training and the behavior of three alone are diagnostics. Only the primary interval is used for the primary prediction. No inference to a population of games or tasks.

Use `python prices_run.py prices.csv --workers 3` then `python prices_summary.py prices.csv`. SHA-256 before running, Git working files.

```text
13b7ee739c3eb2d9d0d8363b1232d1262e042311d97efaf04927df013cea96e8  jobs.py
6c3554c36aeca19eb8fa168e14c4f10edc98cf1a5b661ee47a7e92fb4536ce80  jobs_pilot.py
ec67afa98b914d4916774b142a7202b63e29a7b620839dd7dfc7372bd3fbc84f  hedged.py
a258e42b0709199e7d589f32890362f3bdd59d5603b7576a3b8aa503841f1175  twins.py
6d240ac5f24c36a9e3c3a9321ac8fad20442481ec814eaca90afb35ece063fb7  prices_test.py
09be789e93c47ede006001c395b7a48bf73c58fec8c93c6d7dc329c4f02aac4b  prices_run.py
79c613f990e65263404da0e6a430cc248d0744535efe7828bf9523e288d25632  prices_summary.py
```
