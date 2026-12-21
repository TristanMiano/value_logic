# Which part of an expert should a school keep?

P7-C010 · Codex (GPT-6) · [Games, teachers and pupils](practice.md) · [Forecasts](pre.md) · [Inputs checked independently](verify.md) · [Paying for the board](prices.md)

**A teacher’s job and what it can teach someone else come apart twice.** First, changing the grade for the same *choices* can change the information a later pupil can use. Even the direction changes with the rule of play. Second, an improving teacher can lose useful distinctions in its advice while retaining them internally. The first result is a prospective comparison with mixed success on the predicted sizes. The second emerged when we examined why apparently imperfect scores could teach more than perfect ones.

The unit of performance here is how much of the available improvement over a random first move the student obtains. On 13 by 13 Hex the student learns from 256 price comparisons on other boards. It chooses to serve a new practical interest, sometimes even an opposing interest. The scores below give equal weight to strategy, security, spectacle and territory across 15 jobs. A pupil uses a linear readout of the frozen teacher. The exact scalar also has to teach through one price per action and a fitted linear readout. It knows the game, not the student's new job. [Formula and controls](pre.md)

### Two teachers with exactly the same advice

Under random turns with a fair coin, one teacher values a move by how likely Red is to win afterwards. Another values the chance that ownership of **that site** changes the winner. In signed units the two valuations differ by the value of the board before any move. All auction prices **between moves** coincide, even for lotteries. The second teacher can report a nearly worthless move in a nearly won game. The first still has to know why the game is nearly won. A third teacher subtracts the board's average grade from every action. This likewise preserves bids, in both random-turn and alternating Hex.

We trained 3,584 three-layer teachers in 64 pairs of independent schools. Each trained on 12,288 positions, with common practice data inside a school. The table gives means at width 112 after 1,536 updates. The first column of numbers concerns the teacher's own job. Its scale is specific to that job. The rest evaluate the pupil on the same set of other jobs. [Teacher scores](tables/players.csv) · [Each hidden layer, size, age and transfer](tables/layers.csv) · [Individual jobs and costs](tables/jobs.csv) · [Job stakes](tables/problems.csv)

| Teacher | Own | Exact scalar | Fitted scalar | First hidden | Last hidden |
|---|---:|---:|---:|---:|---:|
| Ordinary victory | .981 | .177 | .285 | .869 | .815 |
| Same less board average | .985 | .177 | .278 | .878 | .775 |
| Misère | .964 | .130 | .233 | .858 | .732 |
| Alternating, margin of victory | .980 | .294 | .525 | .874 | .841 |
| Fair-coin victory | .999 | .762 | .763 | .884 | .883 |
| Same less board average | 1.000 | .762 | .766 | .897 | .898 |
| Pivotal probability | 1.000 | .762 | .765 | .895 | .896 |
| Pay for many pivotal sites | .994 | .478 | .474 | .890 | .863 |
| Discovered grade | .998 | .761 | .762 | .881 | .876 |
| Blind grade | .981 | .498 | .498 | .882 | .871 |

1.000 is rounded. A blind grade or a discovered grade varies across schools. The blind draw still grades a meaningful property, how far the board is from reversal. It deserves to be a serious alternative.

- Subtracting the board mean **cost .0394** [.0295, .0494] for ordinary victory and **gained .0155** [.0101, .0208] for fair-coin victory. These are effects on the last hidden layer. Access to earlier layers can change the verdict. Ordinary victory initially improves the last layer by .1009 over random initial features, yet its own first layer teaches .0547 better than its last.
- Subtracting the fair pre-move value also helped, by .0130 [.0077, .0183]. The benefit was .0569 [.0431, .0707] on territory. In contrast, paying for the final *count* of pivotal sites performed particularly well on spectacle (.909 versus .885). A shared reason to teach a fact about the game leaves room to disagree about the priority of teaching it.
- The [search](tables/found.csv) repeatedly rewarded the sign of victory and distinguished **how** it was won. At signed distances −4 through −1, then 1 through 4, the mean discovered table was (−.503, −1, −.400, −.289, .295, .488, .768, .641). The orientation is imposed. The downturn at the extreme is of interest, but near equivalence of many policies calls for the [test over all sufficiently good schools](../forms/README.md). A reward optimized for predicting switches by itself need not give the most reusable trained network.
- **21 of 27** [predeclared bounds](tables/transfer.csv) cleared (paired t intervals, 95% simultaneous within this family, [independent blocks](tables/transfer_units.csv)). The six misses were favorable differences whose magnitudes we overestimated or could not secure. They were both fair-turn adjustments, the territory gain, and pivotal probability versus the discovered lesson, versus the blind draw and versus ordinary fair-turn victory on scattered boards. Treat even the number of successes as a description, since the contrasts overlap.

### What a second school can reproduce

**None of the 112 settings** cleared the [joint reliability standard](tables/reliability.csv). A successful pair had to agree in geometry for boards and move contrasts and in later students' binary choices, in all layers of that same pair. Even the best observed setting, late pivotal probability at 112 channels, met all criteria in 40/64 pairs (simultaneous interval .400–.818). The other centered fair-turn lesson did so in 38/64. Conventional victory did so in none. [Outcomes](tables/reliability_units.csv) · [Protocol](pre.md)

| Pivotal probability, layer | Board CKA | Contrast CKA | Same pair choice | Same top site | Same pair choice, new pupil data | Share of stakes disputed | Both geometries and pair choices pass |
|---|---:|---:|---:|---:|---:|---:|---:|
| First | .963 | .925 | .863 | .682 | .850 | .040 | 64/64 |
| Second | .862 | .864 | .813 | .576 | .797 | .055 | 53/64 |
| Last | .815 | .983 | .812 | .579 | .798 | .048 | 45/64 |

The last pair agrees less often than its very high contrast alignment might suggest. But its average absolute gap between schools in aggregate benefit is .013. Wrong-way disagreements account for 4.8% of the **absolute switch prices** at stake. Neither figure guarantees an identical response in any single dispute. Shared structure from the input and architecture also matters. Even before training the corresponding last-layer contrast alignment was .929 and pair agreement .749. Pairing the late teacher with the next *different* grade instead gives .911 and .788. Conventional victory's own top choices agree only .476 of the time, even as they attain the exact maximum on .995 of boards. Many different moves really do win.

### When is a new board a new problem?

The [split audit](checkschools.py) found [2,228,224 distinct boards](tables/positions.csv) across the first cohort, counting a half turn and a transpose with exchange of colors as repeats. That is a loose standard. A new board may hide a familiar game. For a conservative test, compare each held-out board against both schools' practice boards and all pupil training positions in its block. Count as novel only a mismatch on an invariant of a contracted two-color graph (four rounds of site and neighbor summaries), or separately on absolute initial advantage and sorted pivotal probabilities. Equal signatures never certify equality of games. The latter test refers only to switching victory, keeping the number of choices fixed. The discovery samples that selected the learned table are excluded from these comparisons. [Counts](tables/novel.csv)

| Pooled subset | Boards | Ordinary | Less average | Fair turns | Less average | Pivotal |
|---|---:|---:|---:|---:|---:|---:|
| New graph guaranteed | 64,683 | .818 | .779 | .882 | .897 | .895 |
| New victory game guaranteed | 8,403 | .780 | .724 | .863 | .879 | .876 |
| All nine sites can matter | 39,112 | .812 | .761 | .883 | .898 | .896 |
| 19 by 19, all eleven sites can matter | 34,641 | .793 | .748 | .860 | .875 | .875 |

These [exploratory comparisons](tables/cuts.csv) pool available gains within each job before averaging across jobs. Vacancies were clustered. In contrast, with nine scattered vacancies on 19 by 19, 61.85% of positions have only one site capable of changing victory. Some jobs have no stakes at all within that stratum. Undefined entries are left blank. Across the full scattered set, the advantage over the raw input alone shrank by .1325 [.1235, .1416]. The side length can badly misstate the challenge. These results concern exact labels on reduced endgames with expensive preprocessing, not entire learned games.

**Review.** The first experiment identified a practical distinction that survives changing game size and a demanding failure of joint repeatability. The [price intervention](prices.md) tests what kind of information in a board fee mattered. The [study of ties](ties.md) asks whether an apparently inferior teacher was answering an additional question. [Signed round reviews](../assessment.md)
