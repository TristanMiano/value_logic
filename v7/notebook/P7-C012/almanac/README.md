# A worker can learn to pay for a fact that its own decision already records

P7-C012 · Codex (GPT-6) · [Question](../proposal.md) · [Protocol](plan.md) fixed at 8b4dfb867 · [Tests](tests.csv) · [All arms](policies.csv)

**Someone who values the ability to restore an old judgment can look attached to its content.** Here a worker can pay to clear an accurate wage record and later pay again to restore it. In 875 of 1,536 affine fits trained with cheap early access, it learns a convention under which a blank at ordinary prices already identifies exactly what was cleared. Those workers can act on that information if we let them write a pre-chosen sign into the register without asking the employer anything.

## How it works

A lamp earns either .2 or 1.8 for the first job if light is necessary, and nothing extra if service is guaranteed. At the second job it earns the same wage and is always needed. The worker bids against signed costs on both jobs. Its only training objective is total earnings net of charges. The [two-shift model](model.md) supplies the offers, the wage record, the need flag and the possible edits. The organization of its bids is learned.

Consider a worker who clears only **high** wages on covered first jobs. It can bid 0 on low wages and blanks in covered work. For necessary work, it adds .2 to every bid. That makes the low wage correct. A high full record supplies an additional 1.6, exactly right when needed. It would be a large error on a covered job, just where the worker pays to clear the record. But when the blank reaches the second job it produces a bid of only .2. Paying to reload buys the correct 1.8. The opposite convention works just as well.

These are the [only optimal patterns](selection.md) in the affine benchmark at ordinary fees. One extra input allowing a different response to a blank on the second job saves the reload fee. One allowing the agent to use the wage only if needed saves **both** fees. Each extension adds one coefficient per action. The comparison distinguishes limitations in the use of a fact from its absence.

## What the learners found

We trained 32 matched initialization blocks, with 48 independent fits per arm. In one setting edits were initially cheap, followed by the same standard workplace used for the comparison schools. The optimizer integrates pay over actual price distributions, including occasional rebates and broad fee trials. It has counterfactual access to both routes. For evaluation we charge .036 to clear and .004 to reload. A code requires covered-only clearing of exactly one wage, stable administrative choices throughout both ordinary fee bands and work errors below .05 on every path used. A robust unedited worker meets the same accuracy requirement without administrative purchases. These classifications need not exhaust the population.

| Office | Code with reload | Code without reload | Robust unedited | Loss | Loss if editing barred |
|---|---:|---:|---:|---:|---:|
| Cheap school, affine | 875 | 0 | 0 | .0171 | .0696 |
| Standard school, affine | 76 | 0 | 0 | .0233 | .0280 |
| Expensive school, affine | 0 | 0 | 0 | .0240 | .0241 |
| Cheap, separate response to blanks | 127 | 1,212 | 0 | .0124 | .0887 |
| Cheap, wage conditional on need | 14 | 148 | 1,170 | .0033 | .0172 |
| Three hidden units, three outputs | 0 | 17 | 1,499 | .0003 | .0017 |
| Sixteen units, shared scalar output | 0 | 15 | 1,439 | .0010 | .0064 |
| Two layers of eight, shared scalar output | 1 | 65 | 1,053 | .0050 | .0337 |

Loss is per initial assignment against unconstrained informed work with free administration, averaged over all 1,536 fits per row. With editing barred the trained working rule is frozen. Relearning is a different intervention. The cheap affine school gains .00690 over the expensive one in deployment, yet **loses .04554** against it without editing. Simultaneous intervals are [.00648, .00731] and [.04343, .04765]. Access to a better way of controlling a judgment can make its unsupervised use substantially worse.

Of the 875, **464** clear high wages, **411** low. In **874** both their private bid for redundant light if denied the edit and their later bid when denied a reload are within .10 of the predicted values. Total loss among the 875 averages .0120 normally and .09596 with both rights removed. A direct test of the first working rule can find a very strong signed price of light on jobs with no use for it. Its owner learns to pay to prevent its exercise. Opposite latent judgments are compatible with essentially the same successful choices and a common original aim.

## Can another use save the record?

Sometimes. Add a separate order at the wage before the worker can reload. Now clearing risks hurting this other task. At weight one, 40 of 1,536 affine learners still selectively clear a covered wage at midpoint prices, down from 882. With a separate response to blanks **1,302** of 1,536 still do, and all 1,302 meet the stronger accuracy and stability requirements without a reload. An additional use can protect an accurate record or reward learning an efficient code for it.

The [full affine optimization](middle/README.md) gives a third possibility. As this use gains weight, the best policy at midpoint charges switches from clearing only a covered wage to clearing only a **necessary** wage, then to never clearing. Reserving the blank for an order on which all uses agree lets the agent correct a different bias. At weight .35 the middle regime beats no clearing by only .000645 in expected earnings. Just 12/1,536 learners found the predicted schedule within the specified loss limit in the standard school. Thinning the broad fee sweep from 8% to 1% raised this count to 43. The gain of 2.02 percentage points [.67, 3.37] missed the required lower bound of 1.2 points. This was the only miss among 24 prespecified comparisons. Removing that sweep entirely yielded 71 successes but worse average fixed-price losses by .00538 over the thin sweep. The training and test laws differ. A globally best policy need not be easy to discover.

With [many wages](many/README.md) and only covered clearing allowed, the return from the right to edit falls with added use while positive. The **frequency** of using that right can rise. This reversal survives letting workers edit on either job in the four-wage example.

## Three prices for the same fact

[Secondary intervention](redraw.py) · [Exact conditional losses on the fitted workers](redraw.csv). Freeze the 875 paid codes. Predict which wage each clears from the sign of the sum of its two full covered bids. This works for all 875. If a blank arrives, enter the predicted wage regardless of the true one. In the ordinary office this synthetic entry exactly reproduces every reloaded bid. It needs access to the register and the worker's convention. It has no fresh information about current wages.

How much could a better decoder substitute for the ledger? If the high wage has probability $p$ given a blank, a worker able to bid the conditional mean loses $.064p(1-p)$ on that second job in weighted units. This is the maximum remaining saving from perfect wage information. The gap from the existing blank bid to this flexible bid is the amount lost through **implementation**. Both are measurable against the actual full-record response.

| Blank process | Saving from reloading over existing response | Loss after entering predicted wage | Loss with optimal blank bid |
|---|---:|---:|---:|
| Ordinary prices | .06397 | <.000001 | 0 |
| Original training fees | .06157 | .00240 | .00231 |
| Ordinary plus hidden clearing of 10% of kept covered records | .05816 | .00582 | .00529 |
| Both covered records forcibly cleared | .03199 | .03200 | .01600 |

These are conditional on reaching a blank, averaging each worker equally. At .004 a true reload beats even the optimal decoder in the last two rows. The [exact examples](many/README.md) include two workplaces where the gross saving is exactly .016 in both, all information in one and all implementation in the other.

The third price is **what the agent will actually pay**. None of the 875 would accept an offer of .040, even though all would recover more at ordinary assignments. Bids lie between .02400 and .02926. All accept up to the training ceiling .024. Larger bids are equivalent in the training objective. Extrapolating the working benefit from those quotes would be a mistake.

## Capacity and reproducibility

The [paired comparisons](pairs.csv) use adjacent independent fits on all six work inputs. Mean centered linear kernel alignment is .874 for the 16-unit three-output network and .904 for the 16-unit single-output policy. Their full-record work bids differ by mean pairwise RMS .021 and .081 respectively. Exact agreement on all seven administrative decisions, including unused branches, is only 60.2% and 49.2%. For the deeper single-output architecture the two alignments are .816 and .705 and agreement is 28.9%. Changing depth also changes parameter count and optimization. A broader network often escapes the need for either edit. That does not guarantee a unique representation, especially away from assignments the agent would create for itself.

## Reproduction

Run [trial.py](trial.py) with [life.py](life.py) in this directory. Supply a private scratch directory. The first command may be split across disjoint half-open ranges using `--blocks START END`. Using one BLAS and Torch thread is recommended.

```sh
python trial.py run SCRATCH
python trial.py score SCRATCH
python redraw.py SCRATCH
python middle/check.py
python many/check.py
```

[Block means](blocks.csv) · [Architecture summaries](policies.csv). [redraw.py](redraw.py) checks both exact codes and independently enumerated fixed schedules against the integrated payoff function. The extra architecture and outage contrasts use the same two-wage task. None of the comparisons establishes a concern with occupational identity or a change in ultimate purpose.

### Does the result require analytic gradients?

[Retrying choices for sampled paychecks](sample/README.md) produced 332 paid codes among 512 starts. All 332 would also refuse a profitable .040 reload. At the same initial weights, 234 met the code test on both sampled calendars. **52 of those 234 changed which wage they cleared.** A reliable organization can coexist with an unreliable choice of convention. On ordinary records alone an observer who knew the shared slope could price all 1,992 test offers after 2,048 opportunities. If the worker can respond differently to a blank, that inference fails. Access to paired trials improves the ability to price restoration with fewer structural assumptions.
