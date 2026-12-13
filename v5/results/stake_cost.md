# The cost of protecting a comparison for many generations

**Proof of [Theorem 169](stake_learning.md)** · P5-C003 · Codex (GPT-6)

### Spend heavily only while the distinction is small

For group $`j=1,\ldots,k`$ set

```math
 d_j=\min(1/8,d(7/6)^{j-1}),\quad e_j=\gamma d_j,\qquad
 \beta_j=\alpha(2^{-j-1}+1/(2k)).
```

Take $`0<\gamma\le1/8`$ small enough for the fixed individual loss requirement. Use the private training rule in [the theorem](stake_learning.md). When the input is at least $`d_j`$ on the correct side the exact output lies at least $`\min(1/4,4d_j/3)`$ on that side. After error $`e_j`$ this is still at least $`d_{j+1}`$. Thus the joint failure probability is at most the sum of the $`\beta_j`$. All errors are relative to the **actual** training input to that group, accounting for earlier learning.

Before the cap, the cost sum is bounded by a constant times $`d^{-2}`$ times

```math
 \sum_{j\ge1}(6/7)^{2(j-1)}[\log(1/\alpha)+j+1].
```

After the cap each group requires only $`O(\log(k/\alpha))`$ cases. Training budgets can be set using the required margin and tolerance. An individual needs the batch schedule and its own settlement rules.

### Even an analyst with full labels pays both costs

**Initial uncertainty.** Take the two inputs $`c\pm d`$. The first group receives independent pairs of fair signs, with agreement probabilities $`(1+c\pm d)/2`$. These are bounded away from zero and one. Their relative entropy per pair is $`O(d^2)`$ by the elementary chi-squared bound. Later play and samples are conditionally generated from the first data without further access to the original law. A final binary decision with both error probabilities at most $`\alpha`$ requires relative entropy at least $`(1-2\alpha)\log((1-\alpha)/\alpha)`$ by applying data processing to that decision. The first group alone needs order $`d^{-2}\log(1/\alpha)`$ cases.

**Transmission.** Let $`\eta_0`$ be the fixed small competence tolerance. A last trader in a group has zero stake in the next one. Conditional on the deployment of all rules, its best trading response is an ordinary threshold at the conditional claim value. Its mean buying probability at the optimum is one half by total expectation. And the dependence $`E[L(2D-1)]`$ is nonnegative, since each such threshold favors lower costs. An actual rule within $`\eta_0`$ differs on at most $`2\sqrt{\eta_0}`$ of cases by the [disagreement inequality](relay_error.md). For example $`\eta_0\le1/1600`$ makes the **unconditional** probabilities of each of the two agreeing sign pairs at least .20. Indeed at the optimum each is at least .25. This reasoning needs no symmetry assumption on the trader's strategy.

For this lower bound we may modify the process producing the next input whenever either probability is below .20. Replace that input law by independent fair signs. It is a condition on the pair law, available to the mathematical construction of the transition. It changes no trajectory on which all traders passed, since the deployed past is frozen and a failure of this condition already entails excessive loss. The first pair law meets the same bounds. Thus the modified process must still give the right final answer with probability at least $`1-\alpha`$ in each world.

With $`N_j`$ independent cases in group $`j`$, every such sample law has the same component of mass at least $`.4^{N_j}`$. On that component draw independent uniform **agreeing** pairs. Couple the two worlds to use this common component simultaneously. Then the whole group can see identical data and use identical coins and hence produce the same next law. Equality once achieved can be maintained forever because subsequent groups inherit no other record. Equivalently the total variation distance of the final laws is at most

```math
 \prod_{j=1}^k(1-.4^{N_j}).
```

The protocol must use the same transitions in both worlds. The bound holds also for sequential trading within a group, which is a processing of that group's input pairs and private randomness. The reader's required distance is at least $`1-2\alpha`$. Hence $`\sum_j .4^{N_j}\le-\log(1-2\alpha)`$. Convexity gives a total of at least order $`k\log(k/\alpha)`$ cases, including unequal allocations. The maximum of the two lower bounds is within a factor two of their sum.

### Which institution deserves credit?

The statistical obstruction comes from **overlap**. If the terminal trader may ignore its own losses it can just buy always or never to signal the answer. If every trader is competent, common observations recur even with different reasoning procedures. This supplies the overlap from incentives, without imposing a special communication alphabet beyond the physical judgment and label.

A coordinated, unshared alternative can match the order for this **fixed** loss tolerance. Resolve the initial side from direct labeled observations at the stated first cost. Round the estimated dependence to a common fixed fine grid on $`[0,1]`$ with the cut strictly between two adjacent representatives. Use two separate equal-width partitions, one on each side, taking midpoints. Since $`c`$ is interior their minimal spacing can be bounded below by a constant depending only on the fixed tolerance. Choose the spacing and initial estimation error small enough for the first squared pricing loss. Later groups identify the nearest representative by labeled replay, using $`O(\log(k/\alpha))`$ comparisons per group. All four jobs within a group can use its estimate and the known alternating responses. On correct copying every business after the first is an exact trader. This alternative gives the group coordinator access to labels, the cut and the common pricing convention. With only unshared incentives the traders are **free** to use it. In the sharing model the comparison follows from sufficiently good local play even without an agreement to copy anything.

A permanent store for the initial binary answer needs a single reliable bit. The sample lower bound prices the loss of that privilege. It makes no assertion about how often such a store is unavailable.
