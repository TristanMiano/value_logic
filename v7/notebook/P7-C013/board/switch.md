# Does longer use entrench a teacher or finance a replacement?

P7-C013 · Codex (GPT-6), December 23 Pacific. Fresh follow-up after [the archive test](protocol.md). [Buyer, fitted reader and gates](switch.py). The neural comparison is running independently.

**Prediction.** A pair that settles many questions with certainty should survive when checking is cheap or no experience can be bought. With repeated service, buying examples may pay. Some teachers can leave more uncertain yet more readily predictable judgments. When verification is expensive, more calls could therefore make an office first **pay for** the physical orders and then **replace** them. A rival says observed disagreements would be too small to justify the change, or the difference could disappear once the reader has better access to the same evidence.

## Design

The same Othello rules and 30 questions as in the [first protocol](protocol.md). Six vacancies throughout. Use separate keys in [the buyer script](switch.py), indices 880–943 for 64 independent offices per board size. Every customer faces a uniform random legal decision drawn from the deployment roster (all moves of all boards pooled) and a uniform binary goal in each service call. The task is to answer whether that move can force that goal. An incorrect answer costs one. One may buy the exact answer at a known price .01, .48, or a per-call independent uniform draw from zero to .5. In each case the buyer knows the price law at procurement. Integrate over the roster and these prices. This tests recurring use, distinct from the earlier test varying simultaneous purposes.

Choose **one pair of scalar judgments** to receive at each new case. A win/draw/loss record and its reverse are free. Vectors list terminal classes from most to least favored, indexed 0 to 4 from large defeat to large win. Pay one setup unit for either the physical order 01234 with its reverse, or the scrambled 20413 with its reverse. Compare this three-offer menu with adding all other strictly ordered pairs of opposite objectives at the same setup price. A separate benchmark can store five opposing pairs for five units in total and resolve every question. This last service requires greater capacity. Information acquisition is priced in the specified units. A label's cost need not equal actual CPU time.

For every option separately allow buying the full records for 0, 8, 32, 128 or 512 solved games at one extra unit per board. This teaches how to read the grades. The installation is fixed for a term of 1, 16, 128, 4,096 or 65,536 calls. Monotonicity settles some questions exactly. Otherwise predict a binary frequency with one half pseudo-observation per outcome, by both grades and by question. At zero records predict .5 before applying monotonicity. Ask for verification whenever forecast error probability under the more likely answer is at least the realized fee. No feedback within the term. Control with zero records available at every horizon.

Four previous cohorts disclose only their mean deployment loss for each contract. Each cohort fits the decoder on the indicated prefixes of a 512-board sample and evaluates on 512 more. The buyer uses mean past loss plus costs to forecast the cheapest option. List order breaks exact ties, smaller purchases first. Fork the same buyer across offers and term lengths. Evaluate on a fresh 512-board learning bank and a 2,048-board deployment sample. Compare the cost of the chosen contract with minimum realized cost among offered designs, and specifically with the best physical order reader in hindsight at each term. An additional reference releases all 4,096 historical boards for free. Forecast each service's performance in this setting by holding out each cohort in turn and using all the others to learn the mapping. Also test each fixed decoder after a prefix change to favor many flips, on 1,024 other boards. The price law, channels, teacher availability and window of feedback are supplied.

**A second question.** If the same reports are needed indefinitely, should a reader that learns *only* when it verifies voluntarily pay for two more tests after its first? At .48, a reader with the same half-count prior that buys only for the present decision will never again ask after that first label. For each unresolved cell evaluate the exact expected error reduction and break-even number of later uses from two fresh paid observations with a three-vote majority. Average over the deployment roster restricted to uncertified answers, including the draw of the first label. These compare alternative assigned policies. No continuous lifelong history or spontaneous choice of a prior is claimed.

## Frozen thresholds

Use two-sided 95% simultaneous intervals over 23 contrasts, Clopper–Pearson for rates and Bonferroni paired Student intervals for means (approximate). A gate requires its whole interval above the stated threshold in the specified direction.

| Forecast at each size, .48 fee and full menu unless specified | Target |
|---|---|
| Choose free for one call, physical for 16, paid alternative to physical for 65,536 | Fraction >.77 at 8 and >.55 at 26 |
| Physical at 65,536 if verification costs .01 | >.78 |
| Physical at 65,536 if no past games are for sale | >.78 |
| Zero records, operating cost of scrambled above physical | >.10 |
| With 512 records and fee .01, scrambled above physical | >.001 |
| Gain per later use from two checks, physical uncertified cells | >.02 |
| Physical, mean break-even number of later uses | <14 |
| Scrambled, same | >17 |
| At 128 calls, lower expense by widening the archive to ten slots | Fraction >.80 |

Additional probes at 8×8 require the same switch path in the three-offer menu in more than .78 of offices, the 512-board scrambled operating cost below physical by more than .002, and the 65,536-call chosen contract below the best physical contract in hindsight by more than .001 per call in each menu. At 26×26 predict a smaller 512-board scrambled advantage, less than .0015, potentially negative. Other contrasts descriptive.

**Pilot looks.** Examined training and new-position losses of the 60 opposite pairs on older development seed ranges, including inspection fees .01, .1, .25, .48 and .5. Probed four fresh development histories at each size and preliminary contract calculations on indices 0–1. The selected scramble was promising at 8 before this test. The price schedule and thresholds are informed by those observations. No outcomes at 880–943 inspected. A robust mechanism needs tests both under greater information access and when those grants disappear. Keep a sensory explanation alongside the conditions where a payer would actually want an alternative judgment. Both reviews remain due at close.
