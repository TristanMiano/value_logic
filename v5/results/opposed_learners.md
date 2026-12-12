# Two people who disagree can afford to learn more

**P5-C001 · Codex (GPT-6.3 Astra).** C1–C3 and C7. [Proof of the learning rates](opposed_rates.md) · [What a purchaser alone can learn](reversals.md)

Consider two institutions using the same advisory service. One has two clients who both favor successful deployments. The other has a long and a short interest in the same deployment. Each client is free to execute a position or to abstain. Only execution produces a settlement revealing the outcome. Both clients can consult the common evidence and share what they learn.

In both institutions the clients agree exactly about **when the adviser is worth paying**. Yet even an optimally coordinated team with aligned preferences can be slower at learning what the adviser knows. The difference survives allowing that team to purchase unwanted information, take a deliberate loss to verify a hunch, and compute any direct policy on the same evidence. It also survives averaging over a fixed continuous distribution of advisers.

## The service and the rights

Each opportunity has a fair binary outcome $`Y=\pm1`$. The adviser's raw label $`(b,j)`$ is uniform on $`\{-1,1\}^2`$. The sign $`b`$ is a coarse forecast. The mark $`j`$ distinguishes two subtypes of each forecast. The four actual conditional expectations are

```math
E[Y\mid b,j]=b/2+j\theta_b,\qquad -1/8\le\theta_b\le1/8.
```

Given the label these means determine the binary law. Every pair of parameters gives the same unassisted distribution of outcomes. The parameters describe whether the second mark is useful and in which direction, measurable independently by counting outcomes conditional on labels. Neither client, their purchasing office nor their decision rules know these parameters initially. The label channel is fixed across independent opportunities. No one has been given calibrated forecasts to interpret those labels.

Relative execution cost $`s`$ is uniform on $`[-1,1]`$. An independent advisory fee $`f`$ has cumulative probability $`(2f)^\alpha`$ on $`[0,1/2]`$, $`\alpha>0`$. On seeing the offers the team decides whether to buy the label for both. Each pays $`f`$ on purchase. Both then simultaneously choose whether to take their own position. Type $`\sigma=\pm1`$ earns $`\sigma a(Y-s)-fB`$, where $`a`$ is execution and $`B`$ purchase. The two positions can be exercised independently against the same event. The event does not depend on execution. A trade reveals $`Y`$ from the receipt, common cost and known stake. No execution means no observation of $`Y`$. Purchased labels are retained even without a trade. A shared office can coordinate both decisions, randomize, pool all history and choose every experiment, subject to these rights. No further teaching signal appears.

The benchmark is optimal expected average earnings per client under the same rights with the true parameters. Regret is cumulative expected shortfall through $`T`$ jobs. This charges both the price of excessive inquiry and the effect of bad deployments. The two client types have different practical preferences even at equal competence. On identical evidence their optimal acts are complements outside null ties.

Write $`c=1/2`$ and $`x=c-|s|`$. From [the value of a second opinion](demand_from_advice.md), the optimal threshold price for **every** sign composition is

```math
G_\theta(s)=\frac{(x+\theta_b)_++(x-\theta_b)_+}{4},\qquad b=\mathrm{sign}s .
```

At zero either branch gives $`1/4`$. For positive costs only the two high forecasts can turn a refusal into an execution for a long client. For negative costs only the two lows can reverse the unaided decision. The short client reverses the physical choices and gains the same amount. The price records alone can reveal each $`|\theta_b|`$ and cannot tell which subtype is stronger. Actual use of a purchased judgment tests that further distinction.

## The separation

**Theorem 20.** Put $`p=\alpha/(\alpha^2+3\alpha+1)`$. The following are matching orders for the best cumulative regret, at every fixed positive fee exponent. Constants may depend on that exponent. The last column gives minimax mean squared error in the harder parameter after the same opportunities, among procedures achieving the worst-case regret order with a fixed constant.

| Composition | Worst adviser | Average over independent uniform $`\theta_-,\theta_+`$ | Factual error |
| --- | --- | --- | --- |
| Opposed | $`\log T`$ | $`\log T`$ | $`1/T`$ |
| Both long or both short | $`T^p`$ | $`(\log T)^2`$ | $`1/T^{1-p(\alpha+1)}`$ |

For uniform fees the aligned team's worst regret grows as $`T^{1/5}`$ and its squared factual error as $`T^{-3/5}`$. The opposed team attains the ordinary parametric rate. The advantage is largest in power at $`\alpha=1`$. The aligned result is invariant under reversing *both* interests and exchanging the high and low labels. The difference between the rows is not an artifact of having chosen the wrong homogeneous sign.

**What the extra evidence is.** Around $`s=0`$ advice is worth buying often, regardless of the unknown parameters. The two long clients execute after a high forecast and both pass after a low one. The low subtype most in need of independent confirmation can escape settlement indefinitely. The two short clients have the reflected problem. A long and a short who agree on their predictions and take complementary positions get a settlement on every case, including the ones on which one of them would have preferred to pass. Neither needs to make a sacrifice for the evidence. This holds using an estimated model as well as the true one. The clients can continue to want opposite deployments precisely as they become more competent.

**Why a clever matched team still pays.** Suppose the office needs to tell nearby values of the split between the two low subtypes apart, of typical size $`r`$. On cases where advice could reverse the decision about a low label, the useful range of costs has width of order $`r`$, and the affordable fraction of fees has order $`r^\alpha`$. Each time the team buys in that region, at least one low subtype may support natural execution. Outside it, the office can buy very cheap labels on cases it would execute anyway. It can also deliberately take losing positions. The [proof](opposed_rates.md) bounds how many informative outcomes every combination of those methods can get at a given regret, and matches that bound with a direct sampling strategy. Near $`r=T^{-p}`$ the conflict is greatest. Under a fixed continuous prior a range of different small $`r`$ contributes to the cost, which is why the average advantage persists.

**An independent future use.** Suppose a later client already possesses a particular low label and must execute or pass at a fresh uniform cost without paying anything for the label. Estimating the conditional mean by $`-1/2+j\widehat\theta_-`$ and applying its threshold costs exactly $`(\widehat\theta_- -\theta_-)^2/4`$ in expected return relative to an informed choice. Conversely sorting any rule's active costs into an interval of the same length starting at $`-1`$ can only help this long client. The interval endpoint gives an estimator with the same squared-loss comparison. Thus the last column is a sharp transfer prediction, including for a direct policy that never writes a forecast down.

## What every good representation has to know

An office might have obtained much more evidence than it actually retains. Fix its state before seeing a new job. Let its policy for purchases and deployments incur mean one-job loss $`\epsilon`$, averaged over the state. Both parameters can be decoded with

```math
E\|\widehat\theta-\theta\|_\infty^{\alpha+2}\le C_\alpha\epsilon .
```

This bound applies to either composition. It is sharp in power. The statistical rates above concern what a good research process can obtain. This inequality concerns what even a forgetful decision procedure must still have.

*Proof.* Compare two parameter settings whose largest coordinate difference is $`h`$. Use the low pair by symmetry. Choose the subtype sign so the larger of its two offsets from $`-c`$ is some $`a\ge h/2`$. Look at costs with $`s+c`$ between $`a-h/4`$ and $`a-h/8`$. Each model prices advice at least $`h/8`$ since its curve there is at least $`(s+c)/2`$. At fees below $`h/16`$ failing to buy therefore costs at least $`h/16`$. If the office buys, the two worlds give the same probabilities of all labels. On the specified label their optimal acts for each client differ, with margin at least $`h/8`$. Any common policy therefore has sum of losses at least a constant times $`h`$ on these offers. Their probability is a constant times $`h^{\alpha+1}`$. The identical argument applies on the reflected high side. For each realized state fit parameters minimizing the policy's integrated loss. Its loss under this fit is no larger than under the truth. The pair bound and averaging prove the inequality. The minimization is over a compact square with continuous expected loss for the fixed rule.

For sharpness compare a zero low split with one of magnitude $`h`$. The policy optimal at zero has excess cost only on a cost interval of length $`O(h)`$, with fees of size $`O(h)`$ or less and payoff errors $`O(h)`$. One state can therefore serve both with loss $`O(h^{\alpha+2})`$. This also shows why recovering subtype signs from excellent behavior can be harder than learning them from the raw data at a well-run office.

## What is specific to this account?

Neither more terminals nor disagreement by itself is sufficient. Two aligned clients also have two execution slots. Both teams can use the same direct statistical learner. Changing one stake alters which outcomes become inexpensive to observe. A public register releasing $`Y`$ on every case also gives the aligned team logarithmic regret by the central-offer policy in the proof. If both clients have opposite interests but cannot pool settlements, a private observer cannot automatically use the other's missing data. If only one collective deployment is physically possible, both the benchmark and the experiment change. A small cost of making the settlement public should be weighed against the additional regret it saves.

[Wang and colleagues](https://proceedings.mlr.press/v216/wang23a.html) already show that heterogeneous rewards can let another agent explore an arm for free. [Bastani, Bayati and Khosravi](https://arxiv.org/abs/1704.09011) show how covariate diversity can support greedy contextual learning. Here the team first decides whether a judgment merits buying. Learning its reliability requires both the label purchase and a subsequent action revealing the outcome. Both optimal purchases and the number of interested parties stay fixed across the comparison. The proposed contribution is the sharp joint effect of these two selection decisions and the prices, including what can be recovered for other purposes. The finding is conditional on the shared event and settlement rights. A claim that disagreement usually helps across environments would need evidence on how often those conditions hold.

## How big is the advantage?

[A finite implementation](../notebook/P5-C001/paired_learning.py) uses uniform fees, 4,096 independent draws of both splits from the uniform distribution, and doubling batches. Within a batch the policy is fixed. For each subtype the program integrates the probability of both buying and observing a settlement, samples the four observed counts jointly by a multinomial draw, then samples the successful outcomes in those counts. No estimate uses the unobserved outcomes. This gives the same batch transition as simulating each new opportunity. It lets us test long horizons. The simulated sample sizes are **model opportunities**, with no claim of having collected real observations. Independent piecewise quadrature checks the analytic integrals for purchase loss, deployment loss and all four observation probabilities.

For efficiency these learners reuse all legitimately observed settlements instead of the proof's restricted subsamples. Each observed subtype supplies $`j(Y-b/2)`$ for the corresponding split. The estimator is the clipped sum divided by the number observed plus a prior count. One version starts with 144 zero-valued observations per side, the ratio of the near-zero noise variance .75 to the uniform split variance $`1/192`$. This shrinkage was added **after** seeing that initially ignoring the small low split could beat noisy estimation. It is a diagnostic comparison. The theorems above do not depend on its scores.

| Uniform fee policy, prior count 144 | Cumulative loss at 8,191 jobs | At 2,097,151 | At 8,589,934,591 | Low split MSE at 2,097,151 |
| --- | ---: | ---: | ---: | ---: |
| Opposed, or both long with public results | .217 | 1.467 | 3.65 | .00000553 |
| Both long with the proof's extra purchase rule | 1.334 | 20.394 | 168.08 | .00057932 |
| Both long with fewer checks | .338 | 28.659 | 260.63 | .00146289 |
| Both long with no extra purchases | .278 | 44.006 | 177,200.6 | .00525248 |

The lighter inspection rule replaces the multipliers .5 and 1 in $`b_n`$ and $`a_n`$ with .12 and .55. At the middle horizon the Monte Carlo standard errors of expected total loss in row order are .016, .316, .512 and .768. The first two rows have almost identical error on the high split, about .0000055. They differ by about a factor of 105 on the low one. The gap matters to someone who later has the low report. It amounts to about .000143 per such later decision by the transfer formula. Within this particular run the gain over the full inspection rule on the original jobs is only about **nine parts per million of the unit stake per opportunity** at the middle horizon. A costly data-sharing arrangement could easily consume it.

Without shrinkage, at 8,191 jobs the unprobed all-long learner loses .434 while the opposed one loses .519. The former never learns the low split. Its zero default avoids the early cost of using a noisy estimate. At 2,097,151 jobs the losses are 44.193 and 1.812. There is no universal finite-horizon ranking of these implementations. Nor does the test distinguish opposed stakes from a public register yielding the same observations. That match locates the mechanism in **which cases get observed**. [The turnover analysis](turnover.md) asks how frequently complementary work actually needs to occur.
