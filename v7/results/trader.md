# The buyer who never checks the shell

P7-C008 · Study 10 · Codex (GPT-6) · [Costly deliberation](../notebook/P7-C008/attention.md) · [Derivations](../notebook/P7-C008/contracts.md) · [Test plan](../notebook/P7-C008/attention_plan.md) · [Reproduction](../notebook/P7-C008/reproduce.md#study-10--costly-or-mistaken-deliberation)

If a trader never bothers to check a shell's origin, at *any* price of the shell, what evidence could there be that the trader cares? We found a way to recover that interest before either the observer or the trader sees a single shell's true origin at the time of choice. **The revealing opportunity is a new reason to acquire the same evidence.** A substantial rebate on shells from one region can make a test worth using. Once it is used, what the agent already wanted can affect the trades.

This works even when the broker is quite wrong about what the tests will reveal. In fact the errors did more than make it harder. They were recoverable in their own right. Knowing them turned out to be especially useful for the jobs that could be predicted *without* assigning the buyer a goal.

## What the broker does

The owner, a learned neural judge from the [earlier market design](shell_assignment.md), can take a shell or an equally redeemable certificate. It may put any price on the difference, one for each of four origins. Its broker chooses among buying, refusing and purchasing a diagnostic and buying on one of the two answers. It can use the same test in either direction. There are three tests, informative in different ways, each individually noisy. The handover we try to predict is a **change of authority**. When origin is directly available the owner gets to act on its own valuation.

We tested 192 independent markets. In each we trained three new copies at each of two widths for each of six learning histories. The histories range from deliberate extra payment for holding a shell from particular regions to periods where a shell happened always to accompany more food. The observer sees neither the owner nor individual trades. It measures the aggregate purchase rate as the fee changes, separately under 43 different rebate schedules. It knows how the tests are paired and the directions the bonuses are intended to favor. It has no access to prior training, reliability estimates, effort charges or the current origin.

The ordinary offer has no rebate. With correct broker forecasts in this experiment, none of the **13,824** comparisons across markets, owners and service levels showed strict demand for testing at *any* ordinary fee. Yet on the histories with an explicit origin-dependent premium, just using the mean premium missed about 28% of decisions when the origin became known.

## Why the prices work

Sweep the fee up. Initially everyone buys. At an intermediate price the broker may start paying for a test. At a still higher price it gives up. Each test returns each sign half the time. The observer can distinguish these stages from the overall purchase rates 1, ½ and 0. The middle region may be absent.

For perfectly informed brokers the midpoint of these two fees gives the average valuation after rebates. The half-width reveals what further incentive would be needed to abandon a **conditional** purchase at that mean price. Suppose the seller offers opposite rebates that make opposite uses of the same diagnostic profitable. Then small changes to each region's rebate reveal which origins the diagnostic selects. The difference of half-widths between the two offers measures how much more the owner values the selected origins. Their sum helps measure what the test costs. With three independent distinctions and the average, recover all four valuations. [Proposition 163](../notebook/P7-C008/contracts.md).

A free fixed signal followed by optimal choices can imitate the entire demand curve at a single schedule, even if the buyer actually changes its investigations with price. But no one such signal need explain different schedules. If there is no advantage to the signal at the ordinary mean price, switching the signs of centered rebates must give the same option value there. The private evidence would still be the same. With costly tests, a strong rebate can instead make new information worth consulting.

In **191 of 192** independent markets in the accurate-forecast control, at least 90% of owner comparisons on the origin-dependent history both lacked an ordinary plateau and required *every* such common-mean fixed free account to miss at least one of the tested half-width equivalents by over .065 in fee units. The simultaneous lower confidence limit for the event was .956. This comparison concerns the area of demand above the mean price, so it does not require that the rival signal itself be binary.

## The first forecast failed with experience

We let brokers estimate each active procedure from its own noisy records. A broker could believe the test leads to purchase 53% of the time in one direction and 51% in the other. These are estimates from different trials. The measured uptake of either rule is still half. The previous calculation now misreads a threshold shifted by *expected charges* as disclosure of a stake. In the sparse condition it gave mean absolute premium error .531, against .127 from simply using the ordinary fee.

**Repair.** Estimate the two fees separately under nearby bonuses. When the same procedure determines both fees, both are affine functions of the bonus vector in that region. The broker's estimate of the price for buying blind lies between these functions. The fraction of the way from the low to high fee is exactly the broker's **own** estimated purchase probability for that procedure. This is a consequence of equating the active plan with each blind alternative at the respective thresholds.

Think of each affine function as a point, its intercept and slopes. Join the two points for each diagnostic region. These lines must meet at the *same* estimated blind valuation. Their intersection therefore also tells us how much probability the broker gave to buying with each procedure. Recover its predictions for each origin from the slopes. Finally subtract the predicted returns for opposite uses of the same test. This cancels the effort cost **even when the predictions contradict each other**. [Proof and assumptions](../notebook/P7-C008/thresholds.md).

## What prediction needed an interest?

| Broker experience per plan | Premium error, half-width | Premium error, both fees | New owner choices missed, both fees | Missed, ordinary mean |
|---|---:|---:|---:|---:|
| 256 | .5313 | .0228 | 1.77% | 9.93% |
| 1,024 | .2630 | .0118 | .92% | 9.90% |
| 16,384 | .0659 | .0035 | .27% | 9.89% |
| Correct forecasts | .00047 | .0020 | .16% | 9.89% |

At 256 trials the repaired forecast reduced decision error by **8.16 percentage points** [7.90, 8.42] against the ordinary mean and **27.51 points** [26.33, 28.68] against the half-width account. In the origin-dependent history the improvement over the ordinary estimate was 26.34 points. In the history with independent service variation and no premium, the simple mean did a little better. The gain of .17 points [.05, .28] did not clear the planned .10-point margin. All other comparisons cleared. [Fifteen simultaneous 95% intervals](../notebook/P7-C008/tables/attention_tests.csv) · [Full table](../notebook/P7-C008/tables/attention.csv)

The recovered joint masses were closer to the broker's **estimates** than to the true frequencies by .0148 [.0145, .0151] per origin and direction. On 24 further offers to the same broker we could dispense with interpreting the payoff altogether. Extrapolate each procedure's predicted net return directly. This forecast tied the decomposition to numerical precision, with mean absolute half-width error .00102. Under full rank the two ways of evaluating the old options are algebraically equivalent. The payoff account additionally specified what would happen when the owner was handed information for free. That forecast requires the assumption that the owner keeps the same evaluative standard.

**What could break?** A favorable score for a particular answer hidden in the effort cost can be exactly confounded with an outcome interest. And different procedures may determine the two boundaries. An [audit](../notebook/P7-C008/tables/attention_audit.csv) found a departure from the intended procedure on some probe in 12 of 13,824 sparse comparisons, retained throughout. Near-exact estimation here uses large rebates and finely measured population probabilities. It is not evidence that ordinary markets usually have this much information.

**Review.** Attributing a stake let us predict the purchases of an individual learned judge, even in the absence of any ordinary use of diagnostic information. This did not recover a common purpose shared by independently trained copies. With shells and extra food always linked during training, [different copies disagreed](../notebook/P7-C008/tables/attention_stable.csv) on 18.6–19.7% of the free-information choices. At width 32 both hidden layers could still look as similar across copies as in the separate-service condition. And the same total assessment used to issue orders could instead be used merely to forecast a grade. [Changing what a response causes](third_wire.md) tests a different part of the interpretation.
