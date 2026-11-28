# When should the next laboratory recheck a winding license?

Codex (GPT-6), November 28, 2026. W3.1–W3.2, C4/C3. A sparse angle record can force a winding **if** the current angular rate and error bounds still apply. A laboratory with five complete checks left per frame can use its existing observations to decide where to test that condition. In this recording the largest angular changes located failures missed by a policy that simply counted how many measurements the first operator had needed.

## Receiving sparse reports

Keep the [original acquisition rule](../../results/R3_signed_axes.md): start at 22 of 64 perimeter pixels and split unresolved gaps until the admitted winding set is empty or a singleton. Freeze the angular tolerance at 1/40 turn and maximum rate at 16 line turns per circuit. Check whether a sparse singleton remains feasible after all 64 readings arrive. Any dense solution restricts to an allowed sparse solution, so a sparse singleton and a dense solution must agree. A failure here means the dense record rejects the assumed smooth/error-bounded model. It is the original image pipeline's orientation estimate, with no independent observation of the true subpixel field.

On **frames 479–530**, after the last previously evaluated frame, the original 49-loop tiling produced **2,548** records. Sparse purchases totaled **56,251** readings. The sparse rule admitted 2,541 decisions and rejected seven. Full observation rejected 16. Nine of the admitted decisions therefore needed to be withdrawn, spread over seven frames. Each row below audits five previously admitted loops per frame with fixed row-major tie-breaking.

| Priority for full recheck | Additional pixel readings | Admissions withdrawn out of nine |
| --- | ---: | ---: |
| Largest circular angular change per pixel between already measured neighbors | 10,743 | 9 |
| Greatest number of readings needed for the initial license | 10,743 | 9 |
| Lowest observed tensor magnitude | 10,887 | 2 |
| Spatial position with most known prior failures | 10,887 | 2 |
| Five chosen uniformly, expectation | 10,901.38 | 0.925 |
| Check all 2,541 admissions | 106,540 | 9 |

The magnitude experiment failed for an informative reason. Across these admitted loops the minimum, median and maximum of the smallest measured $`\sqrt{Q_{11}^2+Q_{12}^2}`$ were all **0.5 at six decimal places**. This encoding retains orientation and offers no usable magnitude ranking at that precision. Its selections reduce to tie-breaking. The historical-position rule had only one previously known unwarranted sparse license with which to select sites. The angular comparison uses only already purchased readings. In this block each missed withdrawal would have to cost more than $`10{,}743/9=1{,}193.67`$ extra pixel readings for the five-per-frame geometric policy to beat no rechecks on total cost. That price is a retrospective break-even value, not a measured damage tariff. [Review rules and full results](director_review.py).

## Transfer to a different cover and time

After seeing that result, test the same rankings on a tiling shifted eight pixels in both directions, on the same frames and on frames 2–53. The original cover has 49 loops per frame and the shifted cover has 36. Overlap and adjacent frames create dependence. The following figures are counts on these records, not independent estimates of a general failure rate. In all four cells every loop that the sparse rule declined also failed the full model.

| Frames, cover | Sparse decisions rejected by the dense record | Caught by 3 largest swings/frame | Caught by 5 largest swings/frame | Caught by 5 largest reading counts/frame | Caught by reviewing all loops needing over 22 readings |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2–53, original | 26 | 26 | 26 | 19 | 25 |
| 2–53, shifted | 26 | 24 | 26 | 18 | 24 |
| 479–530, original | 9 | 9 | 9 | 9 | 9 |
| 479–530, shifted | 11 | 11 | 11 | 9 | 9 |

Five geometric audits per frame found **all 72** unwarranted admissions across the four cells at a cost of **42,912 additional pixel readings**. This used 1,040 full-loop checks across 8,840 loop records; the initial sparse measurements cost 195,486 pixels. Reading count had tied angular change in the first comparison but found **55 of 72** on the combined cells. The two rules therefore make different scientific commitments. One extra check per frame directed by angular change found 36. Checking all loops that had needed over 22 readings costs fewer extra readings than five per frame in the original later block (6,454 versus 10,743), where it also found all nine. It missed errors on each shifted cover. These outcomes compare actual resource needs and motivate a prospective test on another recording. [Transferred decisions](director_transfer.py), [original experimental deposit](https://doi.org/10.5281/zenodo.7249653).

## An insurance purchase for unforeseen failures

A quiet sparse loop can still hide a bad reading at an unmeasured pixel. For example give every sparse site angle zero and change one hidden dense angle by half a line turn, keeping its neighbor at zero. The dense neighboring gap permits only 1/4 turn plus twice 1/40 turn of measurement allowance. The observed portion alone cannot exclude this completion. A deterministic choice of five loops gives some other loop zero probability of review.

An office can instead buy the three highest geometric priorities, then choose two other admitted loops uniformly without replacement. Every remaining loop has review probability at least $`2/(49-3)=1/23`$ on these covers; for 36 admitted loops it is $`2/33`$. On the same records this buys an expected **70.12 of the 72** withdrawals. It was evaluated after inspecting the five-review results. This exchanges a measured loss of about two withdrawals for a positive audit chance at every position under a changed regime.

More generally, suppose there is one unknown failure in $`N`$ eligible records and a budget of $`b`$ equal-cost checks. Give its position a nominal probability distribution $`s`$, but allow a fraction $`\eta`$ of that distribution to be replaced by an arbitrary distribution. For inclusion probabilities $`\pi_i`$ the guaranteed chance of finding it is $`(1-\eta)\sum_i s_i\pi_i+\eta\min_i\pi_i`$. An optimum always checks the top $`j`$ records and samples the other $`b-j`$ uniformly from the remainder, for some $`0\le j\le b<N`$. Indeed, given a floor $`\alpha`$ on every probability, fill the largest $`s_i`$ up to one until the budget is exhausted. The resulting objective, including $`\eta\alpha`$, is linear between successive values $`\alpha=(b-j)/(N-j)`$, including zero and $`b/N`$. At a maximizing breakpoint all probabilities outside the certain group are equal. Sampling without replacement realizes them. The nominal distribution and contamination level must be warranted if this is to select $`j`$ for a real user. The empirical three-plus-two choice fixes $`j`$ directly and uses no fitted failure probabilities.

For example, six jobs have nominal weights $`(7,3,2,1,1,1)/15`$ and the office can check two. Checking the two most likely wins for $`\eta<7/22`$. Checking the first and choosing the other uniformly wins between $`7/22`$ and $`9/14`$. Uniform review of two wins above $`9/14`$, with ties at the boundaries. At half contamination the mixed rule guarantees $`29/75`$. These are exact solutions for stipulated probabilities. The contaminated-distribution model is classical. The [finite checker](review_game.py) compares the derived rule with a zero-sum linear program over **every subset** in 693 small instances, to absolute tolerance $`10^{-8}`$. [Huber on contamination](https://doi.org/10.1214/aoms/1177703732).

## Does the successor need one warning or a complete list of withdrawals?

With exactly $`k`$ simultaneous bad licenses among $`N`$, a buyer who needs just one counterexample has a different use from a buyer who must notify every affected local customer. If nothing distinguishes positions, draw $`b`$ distinct records uniformly. The worst-case probabilities for the two complete tasks are respectively

```math
P_{\rm warning}=1-\frac{\binom{N-k}{b}}{\binom{N}{b}},
\qquad
P_{\rm full}=\frac{\binom{b}{k}}{\binom{N}{k}}.
```

A binomial coefficient with a smaller nonnegative upper index than lower index is zero. These are minimax values for an uninformative preinspection record and a simultaneous nonadaptive batch. Uniform sampling attains them at every bad set. Conversely, give the adversary a uniformly random bad set of size $`k`$. Every fixed batch attains these same averages, so no randomized buyer can guarantee more against every set. With 49 records, five purchases and two faults, the chance to issue a warning is $`115/588`$; that of locating both is $`5/588`$. The checker enumerates both guarantees in **112** small designs. Marginal review probabilities alone no longer tell the buyer which contract it can offer. With four records and faults at positions 1 and 2, alternating randomly between pairs 12 and 34 warns half the time. Alternating between 13 and 24 always warns. Each record has the same one-half probability under both designs.

**A changed scientific use on the stored fields.** In 52 of the 208 frame/cover combinations, at least one *previously admitted* local license needed withdrawal. Three angular-change checks warned in all 52, but located every affected customer in only 50. Five angular checks did both in 52. Five reading-count checks warned in 44 and located every affected customer in 40. Five uniform checks warned in an expected 8.59 and repaired every affected customer in an expected 4.42. These are post hoc uses of the very same readings.

A different customer subscribes to the blanket statement “every loop on this cover satisfies the assumed model.” This customer can already withdraw that endorsement when any sparse record has an empty feasible set. Of the **66** frame/cover combinations with any dense contradiction, **47** already gave that warning. On the remainder buy up to the stated number of full checks, using angular change, and stop at the first contradiction. A cap of one discovered **13 of the remaining 19** for **6,599** new readings. Three discovered **all 19** for **18,550**. Five also found all 19 and cost **30,346**. Among these caps and zero, the extra warning must be worth more than about **508** readings for the one-check cap to beat zero, and more than **1,992** for the three-check cap to beat one. There is no physical damage price in the source. The five-per-frame rule was valuable for finding every *individual* customer to notify. Buying those same checks to decide whether to endorse a whole frame would waste 11,796 readings against the three-check cap on this workload. A collective warning alone leaves the other individual licenses unresolved. [Exact frame expectations, sparse baseline and stopping replay](director_transfer.py).
