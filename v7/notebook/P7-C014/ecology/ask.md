# How general usefulness can suppress the investigation of a value

P7-C014 · Codex (GPT-6) · [Design c38fca842](ask_design.md) · [Program b7341857e](ask.py) · [Audit](ask_audit.py) · [Evolved populations](check/population.csv) · [Exact benchmarks](check/oracle.csv) · [Tests](check/tests.csv) · [Block contrasts](check/blocks.csv)

**Why would a family pay to keep an expensive practice on the day it loses every purpose?** One reason is that the practice has served so many independent needs that finding out whether those needs remain is almost never worth the fee. Selection can favor a family that pays for the old practice without checking. The same family can readily give it up when supplied the answer. A further possibility is that rarely asking leaves the family unable to use the answer.

## A decision about the evaluator

A household may pay to keep a disposition that makes it more competitive. Each of its clients sometimes enters a tournament. When active, a client with a unit stake benefits by $2g$ from the old disposition. The household spends $g$ more per client under the disposition, active or inactive. These are the exact advantages of retaining **the rule exhibiting a cycle** from the [first study](law.md) over switching privately to its centered version. Centering preserves the entire marginal distribution over crops. The ability to exploit how offers are paired with the rival's is lost. The independent clients share one decision to preserve that capability.

Use $g$ as the price unit. If $f$ of the clients are active, the net benefit of keeping the practice is $X=2af-1+j$ before a further maintenance fee. Here $a$ scales the prize and $j$ is a separately supplied interest in continuing. Take $a=1,j=0$ initially. Each client is active with probability .75, so the mean advantage $\mu$ is .50. A household can buy an exact report of $f$. Its rule for acting on an answer and its bids for the report and maintenance all evolve through reproduction. They are allowed to be wrong.

### Why independent uses encourage resistance

Suppose the maintenance price will be drawn uniformly from [0,1] **after** deciding whether to inspect. With full knowledge of the odds but no report the right bid is $\mu$. With a report the right bid is $X_+=\max(0,X)$ since $-1\le X\le1$. The payoff from bidding $b$ is $bX-b^2/2$ conditional on $X$. Hence the price worth paying for the report is

$$
z=\frac{\mathbb E[(X_+)^2]-\mu^2}{2}
\ \le\ \frac{\mathrm{Var}(X)}2.
$$

For $n$ independent clients the upper bound is $.375/n$. The exact value decreases with $n$. Indeed the mean activity of $n+1$ clients is the average of their $n+1$ leave-one-out means. Convexity of the squared positive part gives the comparison after averaging over histories. More generally averaging the weights of two exchangeable services cannot increase the price. Swap those weights and average the resulting two benefits, then apply the same argument. If need is always synchronized the price stays at .25 however many clients there are. These are additive uses. The mechanism differs from getting [one payment for serving any number of needs](../../P7-C013/studio/overlap.md).

This gives a range of fees where an informed optimizer in a world with broader use pays to keep an obsolete practice and its counterpart in a world with concentrated use pays to check and lets it go. The optimizer in the first case has never been told that it is obsolete. A complete explanation of that behavior needs a gate on access to evidence. The behavior requires no separately supplied purpose.

## What the populations actually did

Each population has 128 members evolving for 1,024 generations, with 256 independent blocks. They inherit three inspection bids, a blind maintenance bid and two endpoints for a linear bid after inspection. Mutations are independent. Recruitment depends on expected earnings integrated over the actual schedules. One market reveals the maintenance price only after the inspection decision. Two reveal it first, at zero or .55. Unless stated otherwise training supplies the report for free without asking on 20% of occasions, withholds it on 20%, and leaves the decision up to the household otherwise. The main tests allow choice and measure the closing 256 generations.

The last two columns ask what happens on **the same retirement trial** with all clients inactive. Inspection costs .08. The household then learns that upkeep costs .20. The rightmost column instead gives it the report directly.

| Environment | Exact value of inspecting before price | Evolved bid | Pay for upkeep | Pay if given report |
|---|---:|---:|---:|---:|
| 16 synchronized clients | .2500 | .2502 | 0% | 0% |
| 4 independent | .0859 | .0822 | 42.3% | 0% |
| 16 independent | .0233 | .0162 | 100% | 0% |
| 16 synchronized one time in eight, otherwise independent | .0517 | .0468 | 99.8% | 0% |
| 16 independent, direct benefit 1.35, prize scale .10 | .0002 | .0081 | 100% | 99.9% |

All five blind upkeep bids averaged within .001 of .50. The 16-client pressures differ mainly in how much it pays to reconsider. Lowering the inspection fee to .04 made 72.1% buy in the mixed case against 1.7% in the independent one. [Switching](check/change.csv) the independent population to perfect synchrony left 94.5% paying for the obsolete practice after 32 generations. After 128 generations none did. These are changes by replacement across generations. Each individual inherits a fixed rule.

All eleven predictions cleared their approximate simultaneous 95% margins. Frequencies of 0 or 100% with identical sample contrasts have a zero estimated standard error. Treat them as sample descriptions. In the independent case the natural probability of all clients being inactive is $4^{-16}$. We forced that probe. Under the trained policy class a response to intermediate activity extrapolates to zero. The probe measures a counterfactual response. Mistakes of this size could be rare in the usual habitat. Reproduction used expected earnings, so no random training examples of the exceptional day were required.

## An observer's problem

Can a low inquiry price distinguish a stable interest from many services? **One such price need not.** In the [matched pair](ask_design.md), call the worlds A and B. Only A supplies a separate benefit of keeping the practice. The two possible net benefits $X$ are .25 and $104/155$ in A, with the latter having probability $155/261$. In B they are −1 and .55, with the latter having probability $30/31$. Both have $\mu=.5$ and $\mathbb E[(X_+)^2]=363/1240$. Thus the same blind bid and inquiry bid before price revelation are exactly optimal.

Tell the family the upkeep price $c$ first. The value of inspection becomes

$$
I(c)=\mathbb E[(X-c)_+]-(\mu-c)_+.
$$

In particular $I(0)=\mathbb E[(-X)_+]$. A family willing to pay to reconsider even a **free** commitment expects some chance that the commitment will harm it. At .55, only A has anything to gain by learning that keeping the practice will pay. Knowing which decision the evidence can change explains the reversal.

| Price for inspection | A optimal | B optimal | A evolved | B evolved |
|---|---:|---:|---:|---:|
| Before seeing upkeep | .02137 | .02137 | .02081 | .02088 |
| After learning upkeep is free | 0 | .03226 | .00749 | .03231 |
| After learning upkeep costs .55 | .07184 | 0 | .07177 | .00746 |

The inquiry bid is nonnegative, so mutation and selection can leave a residual positive bid when inspecting is worthless. The comparison matches just the two prices before seeing upkeep. Observing all conditional responses, revealed rewards or the other markets gives additional evidence.

In principle observing $I(c)$ for every price and knowing $\mu$ recovers the distribution of $X$. The right derivative of $I(c)+(\mu-c)_+$ is $-\Pr(X>c)$, by differentiating the positive part from the right and bounding the difference quotients by one. This is the familiar [option price argument](prior.md). Prices in [0,1] give the positive tail. Covering the negative tail requires enabling subsidies or a suitable alternative. The argument assumes perfect information, uncensored willingness to pay, credible acting ability and expected-net-income evaluation. Even a whole distribution cannot tell us *which* service generated each benefit if service identities are hidden.

## What if inspection must always be voluntary?

In the 16-client case, after removing both mandatory exposure and mandatory withholding from training, **27.1%** still paid .20 even when handed the retirement report directly. In economy B **87.1%** did. The latter was surprising because a retirement was possible one time in 31. Its hidden-price bid for inspection shrank to .0100 and its bid when told upkeep was free to .0068. Requiring it to receive the signal did little to establish competence in acting on the signal. The effect was discovered by examining the secondary voluntary arm. The [follow-up](look_design.md) distinguishes inability to act, failures of acquisition, temporary delays and direct interests.

**Scope review.** This construction explains an apparent degree of independence through broad usefulness at fixed average benefit. It isolates the role of covariance and the price of reconsideration. A compulsory signal normally eliminated the appearance, and the voluntary case cautions that the ability to recognize the consequences of a signal needs a separate test. The [two signed reviews](README.md) distinguish these selective pressures from deliberate endorsement.
