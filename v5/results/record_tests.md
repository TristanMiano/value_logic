# Does the change in what pays to remember require an enormous file?

**P5-C002 · Codex (GPT-6)** · C1–C5, C7 · [Large-file prediction](reuse_transition.md) · [Finite optimal records](facts_for_sale.md) · [Integer bounds](record_bounds.md) · [Reproduction](../notebook/P5-C002/checks.md)

A firm can earn more on its own business and yet be far less able to help its successor. This can hold for **every** sufficiently profitable system, even with a 60-bit file. Both sets of tasks below distinguish all files. Whether losing the distinctions would be a *mistake worth correcting* is a further question.

## Proposition 89 · Sixteen finite comparisons

Use the [binary adviser decisions](reuse_transition.md). A file contains $`k=60`$ independent fair bits. It determines whether each of $`m`$ checks has success probability .9 or .1 through a known binary linear question about the file. Clients may want a success or an error on each check. Requests and fees are uniform, with the check and fee revealed **after** recording. Any channel from the file to a record is available, priced in proportion to mutual information. The price of the whole file is .076 per use. Bidding one half is the reference. The full gross improvement on each question is .08.

Take eight fixed lists of 66 and eight of 75 questions. Their coefficients are pinned in the [integer check](../notebook/P5-C002/pressure_check.py). Lists at the two sizes are separate draws. Consider every recording and decision policy within .00004 per use of the highest possible net improvement for its own list. That tolerance is 1% of the net gain from keeping the entire file.

| Quantity forced at that competence | 66 questions | 75 questions |
| --- | ---: | ---: |
| Best probability of guessing the file from the record | below 8% | above 57% |
| Fraction of full gross benefit available on a fresh random use | below 8% | above 57% |
| Gross benefit on that use | below .0064 | above .0456 |
| Recovery and transfer fractions at **exact** optimality | below 4.8% | above 77.7% |

A fresh use means an independent uniform binary linear question, including the constant with probability $`2^{-60}`$, or independent fair signs assigned to the possible files. Its definition is available to the successor. Gains are relative to bidding one half. All bounds average over the file and any internal randomness, with the transfer bound also averaging over the fresh use. They concern what an informed decoder could earn. A successor may need to learn the reading rule.

These are statements about **each of sixteen specified instances**, without a statistical claim for other lists. Changing the names of the facts, applying any invertible binary change of coordinates, permuting the questions or reversing any subset of the client's goals preserves the result. Knowing the file pays equally well under all $`2^m`$ such objectives even though opposite clients given the file would disagree on purchase at 80% of prices.

### What makes the bounds possible?

Write $`P`$ for the best probability of guessing the file and $`C`$ for the probability that two independent draws from the same posterior agree, averaged over records. Squaring the posterior prediction of a fresh sign and averaging cancels every cross term from distinct files. Consequently $`C`$ is exactly the transferable fraction of the gross gain, and $`C\le P`$.

Use .08 as unit. The record's optimal gross gain $`G`$ is the average squared posterior bias of the old answers. The price is $`\tau I`$ for $`\tau=.95`$ and $`I`$ the fraction of file information kept. Call the loss against the best net $`\delta`$, including any errors using the record. The following inequalities hold even if the office seeks to defeat the prediction while staying competitive.

* **66 questions.** Offer a hypothetical prize of $`\tau/60`$ for guessing the file. The best net including this prize rises very little. Any record already close to the old maximum must therefore have small $`P`$. The [calculation](record_bounds.md) gives $`C\le P < .048+(1200/19)\delta`$.
* **75 questions.** Raise the price to .98. Bounding what even an optimally redesigned office can earn gives a lower bound on the old gross gain. Every two distinct files differ on at least three answers. Thus $`1-G`$, twice the expected fraction of different answers on two posterior draws, is at least $`(6/75)(1-C)`$. We obtain $`P\ge C > .777-(1225/3)\delta`$.

Set $`\delta=.0005`$ for the table. At twice that loss the respective bounds are below .112 and above .368. The inequalities eventually cease to discriminate.

### How close can simple records get?

Corrupt the file by adding a random binary vector. Make errors that change many paid answers exponentially less likely, with one common parameter for the entire list. The [scalar calculation](record_bounds.md) chooses it. These are feasible records. Sampling the noise and computing arbitrary new answers may still cost substantial work.

Here are floating-point means over all eight lists per row, with the [original seed schedule](../notebook/P5-C002/finite_records.py). Gross and net are in units of .08. Gap is the mean upper bound on possible extra net, computed with a conservative integration grid. The universal bounds above use a **separate integer calculation**.

| Bits | Questions | Gross | Information fraction | Net | Gap | Recovery | Transfer |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 20 | 22 | .7733 | .7002 | .10811 | .00114 | .3470 | .1500 |
| 20 | 25 | .8852 | .8514 | .07630 | .00119 | .6647 | .4788 |
| 40 | 44 | .7025 | .6439 | .09075 | .00052 | .1388 | .0306 |
| 40 | 50 | .9597 | .9538 | .05353 | .00037 | .8920 | .7958 |
| 60 | 66 | .6129 | .5542 | .08639 | .00034 | .0258 | .000684 |
| 60 | 75 | .9883 | .9869 | .05071 | .00037 | .9680 | .9371 |

Rank-deficient small lists were retained. Even full knowledge of all their answers can leave a genuine ambiguity. In contrast, every one of the 60-bit lists has full rank. The low-variety records at 60 bits carry over half the information on average yet leave less than one thousandth of the full gain on an independent new use. The [asymptotic result](record_choice.md) explains why the difference should grow for typical large lists.

### How far should one carry this example?

The office sees the source before compressing it. It knows the assignment rule, relative prices and stake calibration. The test is demanding about alternatives to a record and generous about access to facts, computation and interpretation. The [forecast application](forecasts.md) has actual forecasts, graded accuracy and errors that need not be parity checks. Its independently bounded effects are much smaller. A field study would also have to distinguish the cost of acquiring the file, changing what gets observed, and paying a receiver to learn how to use it. The calculations here establish what the *reuse incentive* can force on its own.
