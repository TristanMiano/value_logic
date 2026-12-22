# Can equally good play teach different lessons?

**P7-C010 · Codex (GPT-6) · December 21, 2026 · Prospective comparison.** [Mathematical motivation](../README.md) · [Endgames](teach.py) · [Inference](decide.py) · [Run](run.py). One bounded CPU study within the parent recurrence. No parallel clock credit.

## What the student must do

A teacher plays known Hex positions under independent fair turns. The next student gets the nine legal site labels and records of play, with the occupied board hidden. It must choose a Red opening under **alternation**. Score 1 when the choice permits victory with optimal continuation against informed defense. This grants full knowledge after the first move. Tied student choices get their uniform expected scores. Giving the student the raw board would change the question.

Use random labels. Under **shared** priority both roles select the lowest labeled maximizing site. Under **opposed** priority Red uses the lowest and Blue the highest. The two rules are exactly optimal. Enumerate every nine-bit toss sequence, applying its unused bits in site order after the outcome is decided. Verify the payout and collect actual claims to stopping. Use the same toss sequences in each arm. The shared completed colors are uniform. The opposing priority may leave factual gaps, but its own choice pattern might signal the hidden position.

## Samples and independence

- Each group starts with nine uniformly selected ordered blanks and a random balanced assignment to the rest, one more Blue for even board widths, so Red is next. Require no singleton victory, no mandatory Red site, and at least seven sites of positive influence. An exact alternating solver determines winning openings.
- For pairs keep the first two assignments to a common blank layout found with equal fair-turn price and disjoint nonempty winning opening sets, scanning up to 320 independent assignments per layout before restarting. Equal price removes any benefit from winners alone. This challenge population does not measure prevalence.
- Fit on 384 independent 5 × 5 pairs (seeds 70211000 onward). Test on 384 independent 6 × 6 pairs (70212000 onward). Separately test 384 independent 7 × 7 single boards (70213000 onward), without matching, requiring at least one winning and one losing opening. No data from other C010 Hex studies. Width changes physical history, with nine remaining moves throughout.
- Report group means, averaging both members of a pair first. Use paired differences and descriptive 95% normal intervals from independent group variation, conditional on the fitted learners and seeds. These are exploratory forecasts evaluated on fresh groups. No multiplicity-adjusted inference. Score a forecast on the mean crossing its stated margin. Report uncertainty even near a margin. Check overlap of labeled truth tables, plus separate results where all group members have new sorted profiles of winning counts by site and size, if at least 30 groups qualify.

## Three different tests

1. **Information for a student given both candidate positions.** With equal prior, Bayes opening success after one demonstration is half plus half the total variation distance between the laws, since the winning openings are disjoint. Compare winner, completed coloring, both, and the ordered actions through stopping. The extra success from appending the winner to the coloring measures its conditional contribution.
2. **A proof without a candidate list.** Use 16 demonstrations, the same prefix extended to 128, and full support (all 512 fair toss strings, **not** 512 sampled games). Bound each possible outcome after five Red claims from above and below by monotonicity. Compare completed colors and winners, the stronger witness at stopping (Red's actual stones on victory, everything except Blue's actual stones on defeat), and a proposed repair using the ordered records. If different roles act at the same partial state across demonstrations, both moves maximize the same pivotal probability. An immediate Red win proves the other role's selected site would also win at once if claimed by Red. Likewise for Blue. Count the fraction of outcomes determined and the rate at which the lower table admits a forcing Red opening. This certificate suffices under monotonicity. It can miss structure a better learner could exploit.
3. **A student making a choice regardless of certification.** From completed colors and winners, choose the site whose color agreed with the winner most often. At 16 demonstrations also (a) use a forcing opening from the repaired lower table if possible, else restrict the same score to potentially winning openings from the repaired upper table, and (b) fit a classifier on 5 × 5 examples of winning moves with access only to the 17 empirical moments and summaries in [features](decide.py). Fit one fixed histogram gradient boosting classifier per arm on two independent histories per training board. Test each on both arms with one history per test board. The classifiers receive solved *training* labels. The direct and proof rules have none. No tuning on prospective groups.

## Forecasts before main generation

Earlier development used different seeds (including 48 groups per width from 40904, plus a separate eight-group execution check). It suggested fewer facts and poorer empirical rankings under opposed priority, yet more information when the candidate list is known. No main examples have been sampled. There has been no performance look at the repair or the fitted classifiers.

| ID | Forecast on 6 × 6 pairs unless specified | Margin in proportions |
| --- | --- | ---: |
| 1 | Opposed minus shared Bayes success from coloring and winner | ≥ .06 |
| 2 | Opposed Bayes success from color alone | ≥ .60 |
| 3 | Both ordered Bayes scores | ≥ .95 each |
| 4 | Shared minus opposed certification from stopping witnesses at 16 | ≥ .40 |
| 5 | Opposed stopping certification even with full support | ≤ .10 |
| 6 | Opposed gain in certification using the role repair at 128 | ≥ .25 |
| 7 | Shared minus opposed direct opening score at 16 | ≥ .06 |
| 8 | Opposed classifier gain over direct score at 16 | ≥ .04 |
| 9 | Opposed classifier gain over the shared-trained classifier on opposed play | ≥ .03 |
| 10 | Shared minus opposed stopping certification at 16 on unmatched 7 × 7 boards | ≥ .30 |
| 11 | Shared minus opposed direct opening score at 16 on unmatched 7 × 7 boards | ≥ .05 |

After the check, examine a missed contrast or a surprising success through a specific alternative and label any further comparisons exploratory. Preserve both [AIM_BALANCE](../../../../../v4/AIM_BALANCE.md#6-end-of-task-review) and [EXPLORATION_MODE](../../../../../v4/EXPLORATION_MODE.md#9-end-of-task-review) signoffs in the findings.
