# Who buys freedom to use an old judgment differently?

P7-C013 · Codex (GPT-6) · [What an order is worth](rights.md) · [Five assignments](ask.md) · [Plan](plan.md) 4f7e7aba1 · [Code](shifts.py) 6b0c35c87 · [All offers](test/means.csv) · [Ten comparisons](test/tests.csv) · [Paired outcomes](test/pairs.csv)

A delivery crew should visit the open depot. A repair crew should visit the closed one. Both can use the judgment of the *same old foreman*. A new employer can choose whether that judgment will be one order, reversible on the day, or whether each job can interpret it separately.

**Increasing the number of independent uses from one to eight reversed which power people bought.** At unchanged total stakes the employers went from buying the right to reverse a central order to buying permission to use it differently on different jobs. The distinction survived replacing individual uses, yet lost its price if demands changed together.

## How the employers learned

Use the [two boards](../hearing/README.md). An old worker learned to choose for a single purpose from a table of 2,048 cases. It now issues just one binary judgment on a new date. The employer sees the advice and the current mandates for eight jobs. At the start four jobs want to match the state and four want the opposite. Which jobs agree is private to the environment. A reversed mandate flips a job's purpose. The employer knows which mandates change. It receives only the aggregate fraction of correct jobs as feedback, with no state labels. Its model allows one coefficient per job and learns by regression from the relationship between total pay, the advice, exploratory actions and mandates. An employer can thus learn to reverse a judgment for some purposes without ever finding out which depot is open.

Opposed employers in 512 pairs have fresh independent training and workers, and opposite objectives for identical actions. Each trains across 128 dates of changing mandates and common orders. They choose at a shared pair price drawn uniformly from .16 to .20. Evaluate any installed manual or central rule on the exact distribution of fresh dates, including uncertainty in the learned worker's ability. Each employer knows future schedule frequencies. Its installed rule binds subsequent deployment. The manual passes on eight signs telling the crews how to use the advice given their mandates. We supply the choice of what to pass on. The signs, willingness to buy and performance are learned outcomes.

## What they chose

The two paid offers are separate. First charge for a reversible order against declining the advice. On another copy supply that order for free, charging for the further right to issue the individual instructions. The entries are fractions buying and average estimated gains before the fee on the linked layout.

| Work ahead | Buy central right | Buy manual upgrade | Value of central right | Extra value of separate instructions |
| --- | ---: | ---: | ---: | ---: |
| Single use with full stake | 100% | 0% | about .49 | 0 |
| Eight independent changes | 0% | 100% | .135 | .352 |
| Eight changing direction together | 100% | 0% | .486 | 0 |
| No uses left | 0% | 0% | 0 | 0 |

The extra right actually earned .354 before the fee and .173 net in the second row. A central order wastes information when both directions are needed at once. If mandates change together it can simply reverse for everybody. A cheap standing rule conditioned on job and mandate issues the same instructions as the manual. All the eight-job buyers in the independent condition switched at the cheaper price of .01. This last substitution is automatic given the menu.

Now price the manual for a *specific* date with the original four jobs on each side. All employers would still pay the drawn price after the loss of **any one** of the eight applications. 98.9% would still pay after any two. No employer would pay after **every** possible triple loss, since it can leave just one job on one side. The [calculation](rights.md) predicts that the smaller side controls the price. The breadth of its use makes this right resilient. We have given the employers no independent reason to protect it.

## What makes the distinction learnable?

With one uniform order and unchanged work, pay was always .50. No employer paid to pass on separate instructions from that history. Independent changes in mandates or independent freedom to depart from common orders with unchanged work provided **identical** records for learning, when we paired the products of actions and mandates. Diversity of work can substitute exactly for permission to experiment here. Giving individual feedback instead of the total changed the net gain by less than .000002 on average.

A [short diagnostic](ask.md) also worked after the empty training history. In 509 of 512 pairs both bought the manual on the linked board after at most five designed interventions and seven calibration dates. The first stage locates which jobs agree using only magnitudes of aggregate changes in pay. It exploits exact cancellation. With a 10% chance of disturbing each reported grade by one eighth, the joint purchase frequency fell to 43.9% and net gain fell from .172 to .115. Ordinary regression on twelve disturbed dates earned .156 on the linked board. That apparent advantage concealed a serious error elsewhere.

**A reason to doubt enthusiasm for an old judgment.** On the weaker board, regression after twelve ordinary dates led 91.1% of employers to buy the manual, losing .161 per employer. The estimated extra gain was .335. Actual extra gain was .004. The exact probes reduced purchase to 12.3%. At 128 dates ordinary regression itself reduced the fraction to .10%. Short exposure made the best-looking of many instructions appear particularly good. [A separate experiment and limit theorem](../many/README.md) ask what happens if the number of applications grows too.

## Uncertainty and review

All ten prespecified comparisons cleared their thresholds. For example, simultaneous paired intervals put the main net benefit in [.1715,.1743] and the cost of disturbing the probe in [.0503,.0645]. Exact binomial limits put the main joint purchase probability above .988. Four differences in joint success saturated at one. The planned t calculations then give an uninformative zero standard error. [Additional check](guards.py) bounds the mean of each difference below by .9767, using twice the exact lower bound on always moving in the predicted direction minus one, allowing a difference of minus one otherwise. In the individual-feedback comparison only one pair's mean benefit changed. A one-sided exact upper bound of .01443 on the probability of any change gives an absolute mean difference at most .01837. A manual's gain is bounded by .5 and a reversible order's by $.5(35/128)$ on the independent menu, so the range of net increments at a fixed price is at most $1+35/128$, including refusing at zero. These post-outcome checks use the same .005 error per comparison as **replacements** for misleading precision. There is no second independent sample here.

**Review.** [Both reviews](../assessment.md) preserve the positive role of diverse practical experience, the explicit alternative of an ordinary conditional instruction and the false positive under short training. Learning on old actions and choosing whether to give a judgment future authority are distinct. Buyers were given menus, experimental histories and a structure for separating effects. Discovery of this institution from scratch and a newly acquired private taste for it remain open.
