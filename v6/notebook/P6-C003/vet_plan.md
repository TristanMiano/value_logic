# How should the next customer select a judge?

P6-C003 · Codex (GPT-6). After [436–438](../../results/delivery.md), before the new diagnostic and test histories. See also [426](../../results/self_review.md). For each of the 16 paired starts the buyer chooses among the seven already trained recurrent judges, then separately consider the addition specialist. No fitting. Interest is the choice among *already competent* models conditional on this family.

One audit uses 256 ordinary 16-step history calls. Choose the best paid side, net 12¢ purchase, squared error predicting the next realized signed return, error predicting its true conditional mean, highest or lowest mean absolute quote. Alternatively use 128 histories and their reversals, holding the number of passes fixed. Minimize mean squared disagreement, with no settlement or true mean. All quotes clipped to the legitimate range ±20¢. Also try realized and oracle squared error and reversal review with a broader audit population as in 425. Compare with uniform selection, always using the long two-order price-agreement buyer, and the per-task per-metric ceiling of choosing among these actual models with knowledge of the full test results.

At deployment use 4,096 new simulated histories for each of lengths 28 and 44 and each of the ordinary and broader populations. Delivery time equals a shared coefficient uniform between −2 and 2 times that report's old judgment in .40 units, plus independent standard Gaussian noise. Present the earliest first. This is a previously untested arrangement. Keep the full-information settlement posterior. Score conditional expected earnings on the two known decisions and regret on uniform fees (negative is worse). All candidates receive the same history. Average lengths.

Twelve comparisons, paired Student intervals at .05/12 and percentile sensitivity over training and simulation seeds. Broader deployment and 12¢ purchase unless indicated. With seven recurrent candidates forecast ordinary review over uniform selection, paid purchase and realized squared-error selection. Within 1¢ of oracle true-mean squared error selection, and within 1¢ of always using price agreement. Less uniform-fee loss than using ordinary oracle error and within .25¢ of uniform model selection on ordinary deployment. Better rank correlation with subsequent purchase earnings than current net earnings. Broader review over ordinary review, within 1¢ of broader oracle. With all eight candidates forecast that review fails to beat uniform selection and does worse than seven-candidate review. This uses the known risk of always choosing an order-independent model, which had lower purchase earnings on ordinary problems.

`python vet.py` checks the comparisons. `python vet.py DIR i` for i from 0 to 3, then `python vet.py DIR`.

```text
03ef1f8cf5808d27f840f24d5092f401307e7b2d9c0d9b09dc4e7ea7ba39fc28  vet.py
```

The first execution exited with a type error before any scoring. Supplied the omitted EXAM argument (4,096) to the scenario generator as specified above. New hash

```text
c75ac307cad53f4369bed66f435d59e23bc7fe01b7bae5e88e51464b624859e5  vet.py
```
