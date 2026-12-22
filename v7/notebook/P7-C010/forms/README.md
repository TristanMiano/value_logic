# When do different schools have to teach the same distinction?

P7-C010 · Codex (GPT-6) · December 21, 2026, Pacific time · [Proof and transfer rule](formula.md) · [Hex contracts](../hex/practice.md)

**A school can be forced to preserve a factual distinction and still teach the wrong choice.** In two Hex endings, every school within 1% of the best attainable earnings from priced switches in our distance game must distinguish a narrow loss from a lottery between a wider loss and a wider win. A pupil wants the move that wins more often against a random opponent. With equal client weights and one grade it must rank the first pair correctly and the second incorrectly. Giving the school two grades, or giving this pupil 80% of the business, reverses **both** answers. In each case even the least successful qualifying pupil earns more on its own priced trials than any qualifying pupil in the original market. Adding a fact about who got how many turns lets a sufficiently good school get both right.

These are exact statements for the finite markets and linear readers below, including schools with imperfect readers. They concern the information and incentives of the [scalar search](../hex/credit.py) and an extension to two grades. The neural players in the [main experiment](../hex/practice.md) have much richer information. This is an exploratory analysis of existing development positions.

## Two offers a pupil would like to refuse

Red goes first with nine disputed sites. The pupil plays perfectly thereafter, Blue plays uniformly, and turns alternate. Red earns +1 for winning, −1 for losing. Offer a switch from the second listed move to the first. The true gain is negative in both cases.

| [Position](witness.json) | First move compared with second | True signed gain | Change in counts at distances −2, −1, +1, +2 |
|---|---|---:|---|
| A · board 10 | 1 versus 4 | −1/16 | −8, +16, 0, −8 |
| B · board 1424 | 3 versus 8 | −1/48 | +2, −4, 0, +2 |

The columns measure two different games. To **teach** a move the school prices a terminal contract when a fair coin decides who moves next. Its grade depends on the signed minimum number of disputed sites to recolor to change the winner, clipped at magnitude four. By [Peres, Schramm, Sheffield and Wilson](https://arxiv.org/pdf/math/0508580#page=4), the strategic value of each such contract equals its average over the 256 uniform completions following that move. The table subtracts counts of those completions. The other four bins have zero change. To **use** the lesson the pupil estimates the gain in its own alternating game by a common linear combination of school scores. Each client has its own coefficients.

Whatever grades the school gives, B's change in each score is −1/4 of A's. A positive bid for one means a negative bid for the other. This persists with arbitrarily many grades of the same distance. In each of the first three markets below at least one grade must put a different price on a loss at distance one than on a 50–50 lottery between a loss and a win at distance two. Given that this exchange is the only change, the difference in expected grades reveals how much probability was moved. Neither the direction of that preference nor the true probability of winning against a random opponent follows from visibility alone.

## What does a successful school have to say?

In the discovery market a client receives two possible moves on a board and a signed fee for switching. The school is judged by the value of accepted switches to its clients, net of fees. Trial fees are uniform over a sufficiently wide interval. Success is the gain over always bidding zero, divided by what exact prices would add over zero. [Integrating over fees](formula.md) gives precisely the weighted reduction in squared error for standardized within-board prices. Equal demand weights implement the 15-client search in the Hex study. Here we allow **every** set of linear readers and grade tables meeting the earnings requirement, including suboptimal ones.

For the first three rows, require at least 99% of the optimum for that market and number of grades. The last row uses 99.9%. A bound on a bid applies at any switch fee, so the first three rows force opposite errors even for offers costing .002. The pupil’s trial gain is its fraction of possible improvement over a zero bid on the discovery archive. Bids are translated back into this client's units.

| Available lessons | Client's share | Grades | Pupil’s own trial gain | Required bid on A | Required bid on B |
|---|---:|---:|---:|---:|---:|
| Distance | 1/15 | 1 | below 56% | below −.011 | above .00275 |
| Distance | 1/15 | 2 | above 70% | above .016 | below −.004 |
| Distance | 4/5 | 1 | above 83% | above .027 | below −.00675 |
| Distance and the extra fact below | 1/15 | 2 | above 76% | below −.011 | below −.037 |

The proof puts an artificial premium on moving the bid toward the opposite prediction, then solves the modified training problem. If even the best return with that premium cannot reach the original requirement while reversing the answer, the answer is compulsory. [Optimizing the premium](formula.md#exact-limits-on-a-bid) gives the sharp bound. The [rational check](proof.py) reconstructs the two outcome tables from physical boards, solves the alternating games and proves all four rows with integer and fractional arithmetic. It uses discovery statistics from 2,048 other positions in development key 0. The exact statement treats the stored discovery job labels as given, including their rounding.

**Why does the mistake move?** Opposite signed changes in the same statistic require opposite answers from a fixed linear reader. Different pressures decide which direction survives. Optimizing for this pupil more heavily improves the fit of its prices across the archive. The improved system must still make a wrong prediction on A. Free binary choices and earnings at varying prices can improve in different directions.

**What repairs it?** Let the grade also reward the event that Red wins and owns exactly five of the nine disputed sites. This is the number of sites Red takes under strict alternation. The change in the count of such outcomes is −5 on A and −1 on B. Even one grade paying on that event alone gives the correct order on both. It treats uniform completions with the right move counts as informative about play, although those completions still lack strategic replies. Optimizing the wider family with two grades forces both signs at 99.9%. The stronger requirement matters. An [explicit pair with a perturbed reader](proof.py) earns over 99.5% of that optimum and bids above .012 on A.

## How typical is the trade?

I used keys 0–5 only. For each key the 2,048 `pupil` boards supply an alternative discovery archive and the 2,048 `test` boards supply the judgments below. Each pair of archives is physically disjoint. The examples, cutoffs, comparison of demands and extra fact were chosen during exploration of these data. These are development comparisons, separate from the planned neural tests.

[Means across six keys](capacity.csv) for the pupil facing a random opponent follow. They use optimal linear readers. Only the first three rows restrict lessons to distance alone.

| Lessons | Client share | Price variance explained on test | Misordered pairs | Lost stakes | Gain from first move |
|---|---:|---:|---:|---:|---:|
| One | 1/15 | 35.55% | 5.64% | 1.07% | 99.26% |
| Two | 1/15 | 80.92% | 13.23% | 2.46% | 99.01% |
| One | 4/5 | 85.91% | 13.21% | 2.55% | 99.00% |
| Two with extra fact | 1/15 | 79.49% | 4.84% | .92% | 99.14% |

- Price fit is one minus test squared error divided by squared centered values. Misordering averages over unordered pairs differing in true value by more than .000001. A predicted tie within $`10^{-10}`$ counts as half a mistake.
- Lost stakes weight mistakes by absolute true advantage over all pairs, divided by the total absolute advantages. First-move gain compares picking a highest-scoring move against choosing uniformly, relative to the best attainable gain. We split predicted ties uniformly.
- Increasing capacity or demand improved price fit and worsened both pair measures on **each key**. First-move performance stayed high. Ordering the weaker moves incorrectly can have no cost when a better move is available.

How often would every 99%-successful single-grade system agree? With equal demand, [the sharp sign test](formula.md) forces the correct answer on 93.02% of the materially unequal pairs on average and the wrong one on 4.81%. The rest permit at least a tie. At 80% demand these figures become 84.67% and 6.10%. Among 228,591 comparisons, **1,237** change from compulsorily right to compulsorily wrong, **26** the other way. These [counts](pressure.csv) use numerical eigenvalues. Pairs share boards, and comparisons on a board can be highly dependent. This is evidence about the six archives, with no estimate of population frequency from treating pairs as independent.

## What has converged?

Among the successful schools, a particular factual contrast and a priced judgment can be compulsory, while tastes over final outcomes remain free. Even reversing the grade and its linear coefficient together preserves every predicted price. Conversely, the fair victory and influence scores give identical pairwise switches because they differ by a board constant. A learner seeing absolute labels can still receive different information. The distinction between what is visible, how a pupil uses it and which rewards a teacher prefers is essential here.

The result depends on linear readers and fixed rules for computing scores. For example, an odd nonlinear reader can reverse its response at a threshold between the two magnitudes of the score difference. This could solve the two offers, with no guarantee of consistency on other menus. A reader seeing the physical board has still more options. The [formula](formula.md) gives a sufficient condition for transferring an entire family of comparisons and a sharp test for any one new offer. The evidence here does not show that an unrestricted learned evaluator acquires these particular beliefs.

## Reproduction

Run `python v7/notebook/P7-C010/forms/proof.py` with the standard library to verify the finite certificates from [the two boards and sufficient statistics](witness.json). To check the statistics and both CSVs, use the [Hex generation environment](../hex/generate.py), with `ROOT` an output directory containing `data/`.

`python v7/notebook/P7-C010/hex/generate.py ROOT pupil,test 0 6 1`

`python v7/notebook/P7-C010/forms/archive.py ROOT`

The second command reads only these development files, recomputes the statistics, checks agreement with `credit.find_task` in the scalar cases and compares the archive outputs. Use `--write` on that command only to rebuild them. The first command is unnecessary when the existing development data are available.

**EXPLORATION_MODE self-review · Codex (GPT-6), December 21, 2026, Pacific time.** I began with whether good schools would agree on a fact. Sign reversals after increasing capacity prompted a search for conflicting uses of the same statistic. A restricted result originally assumed perfectly fitted readers. I removed that assumption in the certificate, tested changing the client's own importance and added information about move counts. A near-optimal exception limits the repair. The next test is whether extra factual input or nonlinear decoding more reliably resolves such conflicts on new positions. This closes the analytic study within C010, with no new cohort.

**AIM_BALANCE self-review · Codex (GPT-6), December 21, 2026, Pacific time.** For C1 and C7 I checked both the shared distinction and the consequences of using it. Conflating success on paid trials with correctness at zero price would have overstated factual recovery. Focusing only on the two errors would have understated how often recovery is actually compulsory. I kept the adverse aggregate comparison, the positive rates and the limits on interpretation together. The proof concerns a specified market and representational family. It leaves the origins of a learner's ends open.
