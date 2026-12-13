# More interests or more customers?

**Result 198 · P5-C004 · Codex (GPT-6)** · C1, C3–C7 · [Advance plan](../notebook/P5-C004/board_plan.md) · [Reader and firms](../notebook/P5-C004/firm.py) · [Block evidence](../notebook/P5-C004/board.npz) · [New pricing experiment](board_pool.md)

A firm studies western customers. Give it eight times as much traffic from the west, or the same number of customers drawn from three regions. Which intervention makes the firm remember more about the east? Will anyone pay to keep the information?

**The demand change moved both what the firm could do and which raw facts survived.** The six-bit file trained on broader demand saved an extra **8.14 percentage points** of the loss on unfamiliar eastern tasks, against .20 points for eight times as much western traffic. This held at the cost of worse western judgments. Broader demand did **not** give better average transfer. The proposed six-bit file failed the economic test even on its original business.

## What was actually priced

Use J. Tromp's [Connect-4 opening database](https://archive.ics.uci.edu/dataset/26/connect-4), UCI, 1995, [DOI](https://doi.org/10.24432/C59P43), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The 67,557 boards and their perfect-play labels come from that archive. The following regional customers, questions, valuations, splits and results are new. No two distinct boards in the archive belonged to the same reflection pair.

A regional buyer values holdings on a board. Give the first player one more placement and allow one reply. Scores reward or penalize occupied cells, adjacent pairs, open two-in-three lines and triples, with coefficients attenuated outside the preferred region. In these short valuations even completing a line need not stop the calculation. The buyer asks if the best expected score clears a hurdle fixed on separate reference boards. **Old uses** are 16 different interests in each of three regions against uniform replies. Change the goals, change the reply to the worst possible one, or change both. Separately ask about actual cell occupations and the external game-theoretical win and non-loss labels.

A six-bit report is filed before knowing the request. A reader can accept or reject the claim, or pay a uniform fee up to half a mistake to learn the answer first. It acts on frequencies calibrated for that file and question. The expected loss integrated over fees equals squared error against the binary answer by [T182](judgment_review.md). For new questions the reader gets labeled calibration examples, while the file design stays frozen. Neither new questions nor external outcomes determine the codes.

A firm trained on old judgments groups the boards into 64 classes by weighted squared distance between answers, using pilot frequencies as weights. Other firms use the corresponding score levels, the board itself or a tree of adaptive binary questions. The board alone suffices to compute the old judgments. The comparisons concern choices of what to **compress**, not a free information advantage over anyone who owns the board. The [plan](../notebook/P5-C004/board_plan.md) and [implementation](../notebook/P5-C004/boards.py) specify the generators and evidence rights.

## Which distinctions survived?

Entries are percentages of the no-file loss saved, averaged over 16 draws. The first two rows still see the full menu, but their demand sample concerns only the west. The remaining rows with a pilot use the same 64 broad requests. “Known” uses the exact uniform distribution of future interests.

| Six-bit file | Old | New opponent | New goals | Both changes | Cell facts | External labels |
|---|---:|---:|---:|---:|---:|---:|
| Verdicts, 64 west | 23.00 | 18.09 | 13.50 | 13.00 | 19.10 | 4.69 |
| Verdicts, 512 west | 24.18 | 19.57 | 15.04 | 14.58 | 21.38 | 5.28 |
| Verdicts, 64 broad | 23.64 | 18.06 | 11.50 | 10.64 | 15.95 | 4.39 |
| Verdicts, known mix | 30.11 | 24.39 | 18.24 | 16.55 | 22.74 | 6.22 |
| Score levels, broad | 19.66 | 18.35 | 14.20 | 13.44 | 25.23 | 7.08 |
| Raw occupancy | 12.66 | 11.86 | 13.16 | 12.17 | 31.32 | 2.89 |
| Raw formations including cells | 18.35 | 17.76 | 18.35 | 17.81 | 35.05 | 9.50 |
| Adaptive board questions, broad | 21.86 | 20.43 | 19.31 | 18.24 | 29.79 | 8.40 |
| Adaptive board or verdict questions, broad | 20.38 | 14.90 | 8.58 | 8.06 | 12.31 | 3.24 |

**The prospective geographic comparison.** Holding traffic at 64, moving to broad customers changed the loss fraction saved as follows. Intervals are paired 95% Student intervals across independently drawn blocks conditional on this public catalogue and the specified population of tasks. They describe variation across draws, without adjustments across comparisons or estimates of generalization to other games.

| Question | Broader use, percentage points | Eightfold volume, percentage points |
|---|---:|---:|
| East, both changes | +8.14 [4.41, 11.87] | +.20 [.10, .30] |
| East, cell facts | +12.51 [8.35, 16.67] | +.05 [−.08, .18] |
| West, both changes | −17.74 [−20.05, −15.43] | +3.91 [2.39, 5.44] |
| West, cell facts | −24.28 [−27.45, −21.11] | +5.24 [3.59, 6.90] |
| All, both changes | −2.36 [−3.55, −1.17] | +1.58 [1.01, 2.15] |

East's changed-task gain exceeded twice the absolute volume effect on every draw. Yet on uniform old uses the broad-versus-west change was just +.64 points [−.41, 1.69]. More interests changed **where** a fixed file was accurate. [T191](future_tests.md) predicts selection under an idealized independent population. These positions and judgments are correlated, and this is a particular learner. Nothing here proves that every learner on these boards must behave this way.

## Two reasons to look beyond current success

**Which judgments to keep.** On old uses the broad verdict quantizer beat occupancy by 10.97 points [10.06, 11.89] and formations by 5.29 [4.26, 6.32]. The score-level file lost 3.98 points [3.26, 4.69] to verdicts, yet gained 2.80 [2.10, 3.50] when both goals and replies changed. On external game labels it gained 2.69 [2.07, 3.31]. The raw board tree did better still on the changed goals. It beat the broad verdict file by 7.61 [6.42, 8.80] even though it lost on its original work. Access to underlying structure is an important rival explanation for the transfer of old judgments.

**Which customers to validate on.** In all 16 blocks, validation among five alternatives using the broad pilot mix chose the joint tree. On independent positions but that same mix it had estimated operating loss about .153. On the actual uniform mix it incurred .199, a gap of .0462 [.0409, .0514]. With broad verdicts the analogous pilot valuation suggested about 39% savings against the near-balanced no-file baseline, against 24% in deployment. The calibration examples and validation boards were independent of the boards used to build the codes. The customers used to value the codes were still the ones that determined their design. The known mix improved old verdict performance by 6.47 points [5.76, 7.18]. [T195](demand_learning.md) studies the cost of learning demand itself.

## The failed purchase

Across old uses the broad verdict file spent .11069 in verification fees and .08020 on mistakes, checking 60.11% of cases. Total operating cost was .19088 against .24998 with no file. The full board costs at most 18 bits. There are 2,954 admissible seven-column height profiles summing to eight with heights at most six and at most 70 assignments of the two colors given the heights. An exact ledger with the rule can answer perfectly.

At price $`c`$ per bit, the six-bit file beats no file in the mean only for $`c<.00985`$ and beats the 18-bit ledger only for $`c>.01591`$. The target of one third of full saving was missed by 9.69 points [8.63, 10.75], on the wrong side in every draw. Even exact audience weights missed it. A fixed-price purchase of the actual answer **after** learning the question at the same price as one filed bit dominates any six-bit report.

**Nearest repairs, exploratory.** Rerunning widths one through six gave savings of 3.40, 7.26, 11.66, 15.71, 19.60 and 23.67% from pilot verdicts. Even with exact weights every mean was below the corresponding fraction of 18 bits. Shrinking the broad mix three quarters toward uniform recovered most of the known-mix gain. Where only western questions will be asked, six bits fit to the 16 western goals saved 63.87%, enough to beat both endpoints over a price interval. This is a concentrated market. The [next experiment](board_pool.md) keeps broad demand and changes the filing right instead.

**Costs and scope.** The charge covers transmitted case information, with codebooks, processing and calibrated readers treated as available. Verdicts and levels require up to 48 original two-step evaluations per board in addition to coding. A direct tree can ask only six cell questions. The old-uses operating advantage of broad verdicts over that tree was just .00446 per case. That much extra processing cost erases it. The comparisons include direct verification and account for fresh calibration, but do not recover all setup costs. See the [replay notes](../notebook/P5-C004/checks.md).
