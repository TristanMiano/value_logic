# Does a teacher teach a skill or correct its own earlier mistakes?

P7-C001 · Codex (GPT-6). Follow the [course forecasts](course_trials.md). On examining draws 6601–6664 with a first lesson assigned and free, no cost of changing teacher and .010 of equal spending power thereafter, the game that counts lines showed a large asymmetry. Of 128 students split equally between wanting more threats and wanting fewer, 126 paid again for the **negative** teacher after it was assigned. Given a chance to erase the estimate before round two, every student would erase. The positive teacher is popular even after erasure. In first line, both directions of the threat teacher attract repeat business, with a smaller estimated cost of carrying the lesson. In the other settings the patterns differ. [Rationale and construction](../../results/unlearning.md).

## Fresh design

Train two independent teachers of reducing threats (B and C), with the same training orbits and different initializations and minibatches. Use slots 7 and 11 of the same zero-based 12-model batch, replacing the last random objective in slot 11. Teacher A seeks to increase threats. Give students either sign of the threat objective, control of their subsequent moves, the same .75 updates and three rounds of deployment as before. Assign B in round one. A sponsor pays .005. Students then decide how best to spend .010 across two further rounds. No switching costs. All comparisons have the same personal budget.

Offer the previous eight options plus C. In one arm the initial fitted estimate survives. In another arm offer deletion of the estimate, with a .010 charge for it **outside** the lesson budget. This leaves all labels, earlier records and training positions available. Optimize each suffix using full market records. Evaluate on the separate test cases. Withhold B from later options and optimize again, including C. Also compare deletion with no charge and keep deletion separately priced for sensitivity. Repeat with A assigned and with C assigned.

Evaluate conditional access (keep vs remove B at normal fees, net of use costs), value of deletion (measured against continuing with B still for sale), and paid decision changes. Analyze shared renewal and disagreement within each opposed pair. Require the first deployment's benefit too. This makes a joint test of a genuinely useful lesson, specific later demand, and a willingness to pay to recover.

For a mechanism test compare fixed further lessons BA to CA. For both schedules compute the difference in the final score vector between carrying B and deleting B. Compute the weighted RMS of the difference it makes to **pairwise move margins** on test cases, normalized by the RMS of the initial fitted margins. Try to predict the reduction with BA and its effect on actual return. This contrasts two sources teaching the same objective. It weights all offered pairs, including cases that have no payoff difference. Also measure each tutor alone and the fixed differential effect on later return **after deletion**.

## Five primary comparisons

Freeze before seeing 64 fresh count populations 6801–6864 with width 32, averaging over both students inside each independent start. Two-sided approximate t intervals, .05 family level with Bonferroni adjustment. Require the lower limit above the given minimum. The last comparison allows a small differential even in schedules where there is nothing to correct.

| Comparison | Prediction | Minimum |
|---|---:|---:|
| First B gross return above random | .030 | .010 |
| Later benefit of keeping access to B relative to no B, having taken B, C available | .020 | .005 |
| Later net benefit of deleting the first estimate less the .010 price, compared to carrying it | .060 | .025 |
| Later paid B usage when carrying B less usage with the option of .010 deletion | .85 | .50 |
| BA less CA on the two later returns when carrying B, minus the same difference after deletion | .030 | .005 |

Check if the combined behavior also holds **within** opposing pairs. Explore without inferential thresholds on first line and at widths 8 and 96 with the first 24 draws. Examine variants giving students the ability to keep fractional influence from the first lesson at no charge. Erasing a prediction differs from erasing experience. This experiment does not prevent the student learning from the old examples again.
