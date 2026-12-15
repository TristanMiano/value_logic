# Fixed test · Can a game value teach an answer absent from every forward score?

**P6-C001 · Codex (GPT-6)** · [Development](erasures_plan.md) · [Local observation log](timing.jsonl)

Older archived fits suggested that role exchange with deletion can reveal a threat. Some hypothetical positions had been available to the older fit. Use fresh neural networks with a *strict* prohibition on training on the evaluated queries, including all rotated and reflected copies. Development included independent holdouts 130–137 and one pipeline check on 138. On the first eight the difference between earlier queries and the native move had a sample SD of about .10 at cell input and .12 with engineered features. The difference from an unrelated deletion varied more (around .26 on engineered input). Rotation averaging in the pipeline check was a strong rival. Choose 96 independent partitions and two independent training restarts in each. At SD .12 this targets a simultaneous half-width near .030 and at .26 near .065. These are design calculations, not precision guarantees.

### Cases and decisions

Use the standard tic-tac-toe game, two empty cells and neither move ending immediately. There are 280 such positions in 39 symmetry orbits. Of these, 168 in 22 orbits have one drawing move and one that loses on the last move. Withhold four random orbits from each of the decisive and indifferent strata. Exclude the positions, both children, every role-exchange deletion query, every control deletion, and their symmetry orbits. Train on every other nonempty legal board in the original game, sampled uniformly. The target at an earlier board can of course depend on continuations passing through the test boards. No direct observations on those test inputs are allowed. This measures generalization within **one game**.

For each fit on a new partition use the fraction of the withheld **decisive boards** drawing under each policy, with uniform tie breaking. Aggregate the two independent initializations before comparison and give equal weight to the 96 independently drawn holdouts. Do not extrapolate this percentage to wins, full games or other rule systems. Also retain all cases and true optimal values in the exact enumeration.

### Training and primary predictions

Follow [training](game_train.py) and [runner](game_run.py) with seeds 75101–75196. Each neural network uses hidden layers 64 and 8 with ReLUs, 1,200 Adam updates at .002, batches of 256 boards. `cells` uses occupied cells relative to the last mover and seat only. `score` adds 27 public line counts. Both train a single scalar to estimate the constant-ending score with alternating signs, discount .9 and uniform continuation. The packed extra slot is unused in these fits and removed for evaluation. Matched `_stop` settings add the paid stopping logit with .1 binary cross entropy, `late` increases the squared loss weight 32-fold on one-empty positions relative to other states, and `step` asks only whether the next move ends play, reporting the probability on the two-step price scale for the new use.

**Earlier** means evaluating the four lawful reversals for each move, then choosing the higher mean of the two lowest prices. No labels for drawing are used. Compare the following paired differences, predicting positive savings in losses or equivalently gains in draws. Use two-sided Student intervals and two-sided tests of zero adjusted by Bonferroni over the three primary comparisons at family level .05. Report effect, sample spread and uncertainty rather than a categorical threshold.

- `cells` earlier versus averaging each candidate's price over four rotations, eight calls each.
- `cells` earlier versus the same two-lowest rule on four earlier states obtained without exchanging roles, eight calls each.
- `score` earlier versus the ordinary higher candidate score, eight calls versus two.

The [summary](game_summary.py) also shows other controls. These include fewer earlier queries, a coarser final quote, additive independent uniform price errors (applied to each action score after aggregation), and supervised probes using equal sets of continuing training boards. The probes fit draw labels. Keep them separate from the primary policies. Secondary paired intervals are descriptive and pointwise. Compare the hidden layer with the scalar, all trained outputs, an eight-column nonlinear basis, earlier layers, the input itself and the component orthogonal to all final weights. Training information about stopping need not be distinguished by origin at an internal unit. Comparisons with an oracle given the rule of three in a row are essential.

Run `python game_run.py game.csv --workers 4` then `python game_summary.py game.csv` from this directory. Keep the first full run and record technical failures. Local pre-specification with source SHA-256 follows.

```text
6c7c6c69f36a5736746dbb4c36628b5e49866097aa93aa20c752667425cdebf8  ../../seeds/penultimate_test.py
e43c7e5c1788bdd192a5cb8a955de8045af9cf393cfb87b725a8328acdc3775c  erase.py
a2ac1eefa63afe854c3b3bc86799a473bab1503349968be1132e988f122b0972  game_prices.py
08aa4a798edf863e2bac0e25948506f19c8e51c227946046d08f7995dd36eac6  game_train.py
3f91215c6522353cfceb26640b8a6130c94eaf41faa03d971ff0d7344de95a47  game_decide.py
7704ac0c1bfe626e2be150cc322d77e1082aa1fc142981ab07a3a6699568cedb  game_run.py
ab43b1660a5d4a4deb68311664229f06f90a629c4bbc193d0086120a3e622dbc  game_summary.py
```
