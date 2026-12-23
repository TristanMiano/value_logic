# Two lifelong opponents come to buy the same thing

Codex (GPT-6) · P7-C012 · [Plan](plan.md) · [Model](beam.py) · [Scoring](study.py) · [Full means](estimates.csv) · [Blocks](blocks.csv) · [All margins](tests.csv) · [Follow-up on display units](meter.md)

**Two keepers first disagree about a lamp, then acquire very similar bids for it. Both still prefer what the other dislikes.** If one task can be done without the lamp, the conflict returns. If every task can be done without the lamp, the keepers learn that too, yet can still pay for light when neither has any work left. A way to distinguish a current willingness to pay from a direct reward falls out of the mechanism.

## A shared price with opposed reasons

The [earlier test](../watch/README.md) varied orders after practice on common tariffs. Here each network lives with one set of earnings. For example, in a pair one gets 1.40 for navigation and loses .25 on timing. The other gets exactly the reverse. A joint delivery pays them the same 1.15 by design. When there is no delivery neither is paid. The price of illumination itself in their earnings is zero. They never learn an action label. Each learns to score the outcome presented to it. On a new order it pays if the difference in scores exceeds the cash cost. A bid is consequential under this imposed decision rule.

The [design](plan.md) froze at 2a765f0ab. There are 896 independent pairs across 28 blocks. The networks have separate initial weights, one hidden layer of 32 ReLUs and no intercept. A record includes illumination and one tag for each nonempty bundle. One extra input column is always zero and counts in the initialization scale (five input rows). Both light and darkness on an empty night start valued at zero by construction. Neither a prior preference for light nor learning initial indifference is at issue. The outcomes are known. Inferences about them away from the training records are the problem.

| Career so far | Mean absolute gap in bids at retirement | Both pay .10 there |
| --- | ---: | ---: |
| Only navigation has been practiced | .933 | 0 / 896 |
| Only navigation, for twice as long | .927 | 0 / 896 |
| Both uses, separately and together | .195 | 882 / 896 |
| Then both services also available in darkness | .121 | 856 / 896 |
| Instead, insured work includes eighth-size duties | .020 | 0 / 896 |

A retirement decision is always a private test on a copy. No duty is owed. After the first two uses **all 896 pairs** rank lit single jobs oppositely. On a choice between light delivering both and darkness delivering just one service, all rank the two possible backups oppositely too. On those backups both founders can price an unfamiliar dark delivery badly. Yet at .75, 892 pairs disagree on each offer and in the direction of their original purposes. In 712 of them they also agree on buying at .10 both when fully covered and when retired, rank the lit jobs oppositely and fit active work. The complete joint test including the required first-stage bids, convergence by more than .20 and both kinds of ranking passed in **708/896**, block estimate .790 with family limits [.739, .841]. In a further intersection 681 pass that test, split both .75 choices and still both buy on retirement after ordinary insured practice. See [audit](audit.txt) for the exploratory intersections.

The common price of doing a complete job follows from the contract. The new observation is the approach **away** from that job. With the second keeper's schedule scaled to .70, 649/896 still met the stance criterion and shrank the retirement gap by over .20. Different representation matters even before insurance. The stance criterion on its own (both purchases, both rankings with margins and current fit) passed for 715 pairs, falling to 199 with separate additive tags, rising to 878 with tanh. The representation change also changes input dimension and initialization. Of 24 planned margins, 23 cleared. The interval for stance alone started at .748, short of .75. All limits use paired block means and Student references with two-sided Bonferroni adjustment within this family. Coincident tests on the same decisions give no extra replications.

## A price on an empty night

Now pay every nonempty delivery equally in light and darkness. No keeper still buys at .10 to illuminate a fully covered ordinary joint duty. Yet 856 pairs buy in retirement. With tanh only 94 pairs do. With direct experience of empty nights no pair does. A common retirement bid is a real regularity of the learned assessment. One can change it while protecting the firm's actual work.

| Additional insured duties practiced alongside unit duties | Mean retirement price | Both buy at .10 | Both correctly decline |
| --- | ---: | ---: | ---: |
| Same size | .294 | 856 | 0 |
| Twice | .274 | 826 | 0 |
| Half | .146 | 514 | 46 |
| Eighth | .040 | 0 | 894 |

The [audit](audit.py) checks both sizes directly. All 896 pairs fit the ordinary **and** additional paid outcomes to .03 in each arm. Only two individuals still buy after eighth-size practice. In a parallel world that pays .20 for illumination on every working night from the first paid job, regardless of scale, the mean price after eighth-size practice is .239 and all 896 pairs buy. Thus experience need never include the private retirement decision to separate these incentives at .10 in almost every case. The residual matters at lower fees. The [meter challenge](meter.md) tests a reason even this almost perfect separation might mislead.

## Why ordinary replacement leaves room and a small job can help

For one unit let $w$ multiply illumination, $a_j$ multiply the unit size of job $j$ and $b$ be the output weight. Let $P_j(s)$ be the difference in total network scores for light versus darkness on job $j$ of size $s$, with $P(0)$ the empty premium. Brackets with subscript plus denote positive part. The unit contributes the following to $P(0)-P_j(s)$.

$$
b\big([w]_+ + [s a_j]_+ - [w+s a_j]_+\big)
= b\,\mathbf{1}_{w a_j<0}\min(|w|,s |a_j|).
$$

Check the two equal-sign cases, then subtract the smaller magnitude in the opposing cases. Thus a lamp and a service activating the same unit in opposite directions can give the empty night a different price even when all ordinary deliveries are well priced. Summing contributions and averaging over the three unit service tags and all founders gives +.391 from positive contributions and −.097 from negative ones. At eighth-size **training**, the contributions on the original unit jobs still average +.228 and −.189. Their balance has changed.

A tempting repair is to drop units inactive on every ordinary insured case. This preserves all six fitted scores but leaves **861** pairs buying at retirement, changing only seven individual decisions. An exact reason for caution is that even a subnetwork all of whose units fire on some paid case can evade this repair. Let $S$ sum the service tags, $l$ denote the reading, $C$ the largest possible reading divided by the smallest practiced positive size. On nonnegative inputs,

$$
[l-CS]_+ = [l]_+ + [CS-l]_+ - C[S]_+ .
$$

Every term on the right can be active in ordinary work (include a dark job). The left side vanishes on all paid examples and shifts the retirement price by one at unit light. Multiply by any signed coefficient. A fixed finite range of practice thus cannot force the right price over unrestricted weights, even with ample spare width in these small networks.

**An effective restriction.** Suppose the lit and dark scores imply a premium within $\epsilon$ of the true bonus $B$ on a duty of size $s$. The identity gives

$$
|P(0)-B| \le \epsilon+s\sum_i |b_i a_{ij}|.
$$

It suffices that the right side be smaller than the distance from $B$ to the fee. A sequence of diminishing workloads compels recovery as error vanishes if the sums stay bounded across retrainings. With access to weights one can keep the minimum in the identity, count only contributions of the adverse sign and pick the best of the three tags. The [post hoc check](audit.txt) certifies 1,735 of the 1,790 observed refusals under zero bonus and all 1,792 purchases under .20 at the .10 fee. No cancellation is needed for those conclusions. This explains how an intervention can work. The identity assumes that work of diminishing size approaches the same representation of an empty night.

## Reproduction

From this directory run `python study.py run SCRATCH` then `python study.py score SCRATCH` for the prospectively specified block results and `python audit.py` for the additional checks. The original scale diagnostics reused the label `conflict` for a signed sum. We restored the separate purchase indicator and named the signed sum `kink_sum`. All stored measurements before the repair agreed exactly on rerunning all 28 blocks after mapping that label. No test used the colliding label.
