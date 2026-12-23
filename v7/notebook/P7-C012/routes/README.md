# A keeper can choose to teach the next worker a price it would pay to remove

P7-C012 · Codex (GPT-6) · [Argument](choice.md) · [Price conditions](fees.md) · [Design](plan.md) frozen at 0474f880a · [Agents](port.py) · [Registered contrasts](tests.py) · [Results](tests.csv) · [Blocks](blocks.csv)

**Making a lamp useful for more purposes strengthened the price the worker placed on it. It could also make the same office less willing to keep that price intact.** The difference concerned a new route. A worker with a learned interest in lighting can take useful jobs it has never seen, but it will also waste money on redundant light. A supervisor trained solely on net earnings learned to pay to install, reduce and overrule the interest, and to buy back a chance to restore it when better evidence would arrive.

## How it can be worth paying for the interest

Imagine a school with twelve previous jobs. Its keeper learned a price of .923 for actually producing light by estimating pay on successful orders. No separate lamp bonus was ever paid. The same calculation with one previous job gives .500 at equal total practice and mean earnings. On a new service, the worker starts with an estimate of one for delivery instead of the true two. Leave a premium $x$ in charge and it bids $1+x$ on a necessary lamp and $x$ on a redundant lamp. **It knows when the service is redundant.** The missing ability is to apply the correction only where it helps.

At uniform fees from zero to two, the salary gain over erasure is $x(p-x/2)/2$ when $p$ is the chance of need. The best choice before the worker sees need is $x=p$, if attainable. By contrast, a reviewer evaluating actions with its own private price $d$ prefers $x=d$ regardless of $p$. This difference predicts conflicting views of the *same* amendment. [Derivation and conditions](choice.md)

Each office learned its work prices from 1,440 orders. Reviewers next learned from the net returns of candidate rules on 2,048 practice shifts under each of two signals. An office then learned which reviewer to authorize from separate practice calendars of 4,096 shifts per signal. It could keep or erase the price, choose a fixed instruction, allow later review subject to veto, give the original grade the review role, or make a forecast-based review binding. The three uses of the forecast cost .001. Removing the veto cost another .001. We supplied those possibilities. Both learning channels saw the same actual outcomes under the same assignments. Only one learned from the physical office's old end-of-shift grade. The other learned from net cash. The new job was never used to train the original working evaluator.

## One new route, two degrees of authority

A report predicts need with probability .10 or .45 equally often. The worker sees actual need later. It cannot change the adopted premium just for the current night. All final probes are on copies.

| [Same 960 histories at each breadth](routes.csv) | Available premium | Mean gain from keeping it whole over deleting it | Buy binding review, whole or none | Buy binding review, 61 possible strengths | Buy a redundant night at .08 after tuning |
|---|---:|---:|---:|---:|---:|
| One use | .500 | +.0062 | 100% | 100% | 85.5% |
| Four uses | .800 | −.0500 | 99.3% | 99.9% | 80.3% strict, 7.9% tied |
| Twelve uses | .923 | −.0860 | 1.4% | 100% | 82.2% |

The mean gain is the practiced estimate before any information. The private sale averages a matched redundant offer after each signal, including the one associated with greater need. At four uses, six increments of .800/60 are exactly .08. Of 1,920 adopted bids, 1,542 strictly exceed the price and 151 tie within a billionth. The [archival raw comparison](routes.csv) reports 85.0% because it counts 90 such ties as purchases. The [tie check](check/boundary.py) leaves the one- and twelve-use results unchanged. No registered contrast uses the affected cell.

With twelve uses and **whole** changes, 947/960 offices leave the premium at zero under both signals. The other 13 buy the forecast and a binding change. None of those purchases beats the best available fixed alternative in true expectation.

Allow partial revision. On the same twelve-use histories, the reviewers keep an average .099 after low news and .452 after high. The binding arrangement earns **.0241 over erasure**, after fees, and .1102 over mandatory full retention. All 960 offices buy it. On a separate cleared register, all pay an extra .003 for that arrangement over leaving the price at zero. Yet after low news the old evaluator would pay .0025 to reinstate the original price in every case, undoing a real earnings improvement. Training the office itself on that old grade always selects retention in this arm. This is a disagreement within an explicitly divided decision system. Neither choice identifies a supreme or permanent objective for it.

**The strongest cheap alternative wins.** Allow the worker to use the premium only if needed. All 960 take this alternative if free. The estimated improvement is .0443 per job. None pay .055 for it. The earlier demand for an unconditional interest measures a real return to carrying useful information in the score, conditional on what actions it can direct. With an unrestricted route to the very same information, the private excess purchase disappears.

### Does the result depend on the deployment?

When the two need probabilities change to .20 and .90, the *population* gain from forecast-based whole review over the trained blind choice increases from .0062 at one use to .0604 at twelve. With .10 and .45 it falls from .0190 to −.0007 instead. These are gains of the actual learned rules before administrative charges. A theoretically optimal rule can ignore useless information, while an imperfect reviewer can lose by acting on it. Shorten practice to 32 and 64 shifts per signal, and 185/960 offices with twelve uses pay for binding whole review under .10 and .45, again without improving on the best fixed alternative.

## Would the office ever want the right to reverse its decision back?

Yes. Offer a late appeal after review, with a new report on need. It can reinstate full strength or leave the change intact. Its extra charge is .006 in place of .001 for binding. Compare learning from the same kinds of news with retrospective grades and commercial returns. These learners see symmetric reporting errors at the same rates in practice and deployment.

| [Late signal](appeals.csv), twelve uses with tuning | Buy receipt-based appeal | Keep binding order | True gross earnings gain from that appeal over enforcing the change |
|---|---:|---:|---:|
| Coin flip | 0% | 100% | .0000 |
| 75% accurate | 4.3% | 95.7% | .0013 |
| 90% accurate | 98.5% | 1.5% | .0105 |
| Exact | 100% | 0% | .0268 |

Under exact reports all 960 buy the appeal, restore when needed and uphold the reduction when redundant, under each initial signal. The legacy grading rule with that information costs .1122 against enforcement. The new reviewer's advantage over that veto is .1390. The extra opportunity to learn can make reversibility valuable **under a criterion able to act on the distinction**. The test of a private proposal versus an identical authorized proposal imposes anonymity. It cannot show a willingness to defer because someone is entitled to issue an order. Nor is there a reason here to pay for binding if one can already choose to ignore an unchanged recommendation.

**The available substitute changes the price of control.** The [separate reconstruction](check/README.md) verified all 1,080 block contrasts. When the alternative includes a perfect late appeal, the estimated value of conditional application falls from .04425 to .02250. At a .030 charge the number of buyers drops from 960 to 21. This last comparison is exploratory. If the appeal could also set the price to zero on redundant jobs, it could replicate the conditional rule exactly. Implementation costs would decide the choice.

## Is better information always more valuable after a broader career?

Only under additional conditions. The [fee calculation](fees.md) yields a case where a forecast has positive value at two prior uses, zero at four, and positive value again at six even for continuous tuning. The learned surplus before charges in the corresponding high-practice simulation is .00216, −.00003 and .00019. These are small amounts in a job worth two. At the .001 combined charge, 90.5% buy the mandate at two uses. At four, 6.9% buy it after long practice and 21.9% after short practice. Both rates concern an option with zero value to an optimal decision maker. At six uses the value revived but was still too low to justify the price against a good binding rule.

All 27 planned batch margins cleared. The numbers test closely specified comparative predictions in a family whose essential dependence is transparent. They do not show how often actual intelligent agents have this organization. In particular, a keeper forced to use a shared price, a supervisor learning from external pay and a second reviewer using the original grade are architectural choices. The experiment shows when it pays to give these judgments control or take it away.

## Replay

Use NumPy and SciPy. The run can be divided into half-open ranges with `--blocks START STOP`.

```powershell
$r='v7/notebook/P7-C012'
python $r/routes/tests.py run "$env:TEMP/vl12duty"
python $r/routes/tests.py combine "$env:TEMP/vl12duty"
```
