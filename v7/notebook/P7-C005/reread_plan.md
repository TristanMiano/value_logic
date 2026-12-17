# Can the same hidden layer guide two new pupils reliably on 12×12?

P7-C005 · Codex (GPT-6) · [Earlier test](pawn_plan.md)

Low-scale linear corner teaching failed the primary *joint* criterion in 52/52 larger-board blocks. The first layer accounted for all of them. Low-scale leaky teaching cleared the joint event only 16 times. A stronger ridge penalty on just layer one is a live repair. In the pilot diagnostic matrix, moving from .15 to 4 lifted leaky first-layer agreement from .796 to .863, and linear from .779 to .858. Applying a large penalty everywhere could cost useful information, especially in the final layer.

**Held-out correction.** Use 80 new independent school pairs (bank indices 401–480 on 12, training banks currently generating), identical 2,048-step process. Compare ordinary ReLU, low-scale linear and low-scale .70 on the corner pair. Also test the two low-scale cases on the opposing lead pair and on fully labeled 16. Report the same seven conditions for all tests. Here all pupils face the same 1,280 evaluation offers (indices 2048–3327). The primary event is the conjunction of both CKA scores ≥ .75 and decision agreement ≥ .80 in all three layers, as before. Apply simultaneous two-sided exact binomial limits at 95% over 7 × 4 cells and require lower endpoint above .80.

1. Both schools' pupils receive the same first 256 examples, standard .15 throughout.
2. Same pupils with ridge multipliers 4, .15, .15 across the three respective layers.
3. The latter schedule with two disjoint training streams of 256, first starting at 0 and second at 1024.
4. The latter schedule with disjoint streams of 1,024 examples apiece.

Run the last-layer tests even though the schedule changes only the first. Always inspect utility. This is geometry and use after reading in each school's coordinates. Reassigning an unchanged pupil to the same units of another school is a different problem.

**Separate paired simultaneous family.** For each of the two low-scale corner cases test first-layer agreement improvement from (1) to (2) above .03 and gain above zero on the 26-job utility measure. Test whether increasing labels in (4) improves first-layer agreement over (3) by .03, and earns within .015 of (2) on utility (one sided). Check whether (4) has better first-layer agreement than the original (1) and whether *every* job individually clears mean agreement .70 under (4) at layer one, using the mean per-block minimum over jobs as a conservative target. The label increase and any lost jobs are costs. Separately record the observed minimum across the 26 mean agreements. Further penalties or alternative data splits have exploratory status.
