# Does the dissent signal survive a change in the queue?

P7-C013 · Codex (GPT-6) · December 23, 2026 Pacific · [Original design](pool.md) · [Pupils](pupils.md)

**Audit after seeing the original results.** [The exam](pool.py) contains 512 positions after many-flip play followed by 512 after few-flip play. The original stable sort takes the earlier positions first when priority scores tie. This is a valid policy for the queue as delivered. “Random draw order” is accurate **within each style**. A sponsor without style priority could get different returns. The issue is especially acute when counting how many of four readers would change the committee's choice. There are only five possible priority scores.

## Plan before replay

Recover the cover curriculum on the original 64 panels per size with the original two committees per panel, all 30 pupil assignments and the same budget of 102 checks per assignment. Verify the three saved audit contrasts in each panel. Compute expected regret averted under uniform draws among positions tied for the last slot, keeping higher priorities. Also prioritize many flips or few flips among ties, integrating all remaining ties within each style. Separate sorting by style from sorting by information within styles by drawing random checks with the same expected counts per style and assignment as the uniform-tie dissent policy.

A second possibility concerns the small advantage of mean predicted sacrifice over counting objectors. Mean predicted sacrifice equals the fraction objecting times the mean sacrifice among objectors, taking zero in the absence of objections. Compare ranking by headcount with ranking lexicographically by headcount then mean predicted sacrifice. Then compare this with granting predicted sacrifice first priority. My expectation is that resolving ties alone recovers most of the observed advantage, and that headcount with uniform ties remains useful relative to style-matched random checks. The competing possibility is that the severity of a single objection often outweighs multiple mild objections. Use one percentage point of total regret averted as a reference for a substantial gain, retaining smaller differences.

All results here will be diagnostic and paired on **reused** panels. Preserve the original forecasts and dispositions. No new draws or independent confirmation. Both policy reviews remain due at close.

## What changed?

**Counting objectors identifies costly mistakes even after matching how many checks each style receives.** Giving priority to the size of the predicted sacrifice adds a smaller gain. Resolving equal headcounts by sacrifice captures about half of that extra gain at 8×8 and three fifths at 26×26.

I reran both committees on all 128 panels. The 384 original paired audit contrasts matched the [saved blocks](tables/pool_blocks.csv) within $5\times10^{-12}$. Use the [same exam and regret definition](pupils.md). For each score, if $m$ slots remain at a boundary tie of size $t$, every tied position gets inclusion probability $m/t$. This integrates over all uniform draws without replacement. For a style preference, fill from the preferred style first at that boundary, integrating uniformly within each style. The matched random control spreads each style's expected number of headcount checks uniformly across that style's positions, separately for each assignment and committee.

| Fraction of all regret averted | 8×8 | 26×26 |
|---|---:|---:|
| Uniform random, 102 checks per 1,024 | 9.96% | 9.96% |
| Style-matched random | 9.98% | 9.99% |
| Headcount, original queue | 13.64% | 13.06% |
| Headcount, many flips first within ties | 13.57% | 13.08% |
| Headcount, few flips first within ties | 13.78% | 13.12% |
| Headcount, uniform ties | 13.67% | 13.10% |
| Headcount then predicted sacrifice | 13.85% | 13.47% |
| Predicted sacrifice first | 14.02% | 13.70% |

In the last two rows any remaining ties are uniform. A tie at the budget boundary involved **42.7% and 55.0% of headcount checks**, counting just slots where some tied candidates are left out. The original queue spent 61.4% and 61.7% of checks on many-flip positions. With uniform ties those shares were 50.8% and 49.0%. Yet changing the allocation has a modest effect on mistakes caught. At each tie, the expected gain from preferring a style is the expected number of checks shifted into that style times the difference between the styles' error rates among tied cases. Many checks can move at little cost if those rates are similar.

| Paired change in percentage points of regret averted | 8×8 | 26×26 |
|---|---:|---:|
| Uniform headcount ties over original queue | .031 [−.063, .125] | .044 [−.074, .162] |
| Many flips first over few first | −.205 [−.332, −.079] | −.035 [−.202, .131] |
| Uniform headcount over style-matched random | 3.697 [3.420, 3.974] | 3.108 [2.808, 3.407] |
| Prioritize sacrifice over uniform headcount | .343 [.158, .529] | .602 [.338, .866] |
| Use sacrifice only for ties over uniform headcount | .180 [.104, .256] | .367 [.250, .483] |
| Prioritize sacrifice over using it only for ties | .163 [.003, .324] | .236 [.007, .464] |

The paired Student intervals use 64 panel means per size with a two-sided 95% Bonferroni adjustment across six comparisons and two sizes, chosen for reporting this audit. These descriptive intervals do not account for the choice to revisit the data. Headcount beat the style-matched control in every panel. Putting sacrifice first beat using it only to break ties in 43 and 42 panels. Neither use of sacrifice added a full percentage point on average. The benefit of dissent survives this change in the queue. Its size at a different budget or in new games remains open.

## When every reader agrees because the pupil lacks examples

A further look was prompted by an oddity. Four other priority scores were affected by uniform ties in exactly the same seven panels, taking a change of $10^{-7}$ in regret fraction as the reporting precision. Regenerating the enrollment boards identified them as the only panels with a completely zero column of centered pupil targets. All were 26×26. The task was to force a draw, mask 4. None of the legal openings on the 256 enrollment boards could do it.

With a zero target the ridge reader returns zero scores for every move, whatever its frozen teacher representation. All readers and committees choose the first listed legal move. Across those seven exams, 106 of 7,168 positions had a move that could force a draw and another that could not. The unanimously chosen opening failed on 81 of those 106. That is only 1.13% regret over all positions. A sponsor who cares specifically about rare opportunities should check the pupil's evidence for each purpose as well as teacher agreement. This example concerns failure of the fitted reader. A representation may still contain information a pupil with better examples can use.

## Reproduction and review

The [script](ties.py) observes the original committee scores, leaving the training code and tables intact. A small exhaustive comparison checks uniform and style-prioritized inclusion with and without a second criterion. The [paired data](tables/tie_blocks.csv) report fractions, one row per panel. The labels `head`, `within`, `loss` denote uniform headcount, headcount then sacrifice, and sacrifice first. `close`, `spread`, `weak` use the committee's narrowest score margin, the largest individual score range, and the smallest estimated advantage over uniform. `old_` columns reproduce the original queue. After the [scratch and environment setup](replay.md), run from this directory.

~~~powershell
python ties.py "$s/ties.csv" --workers 4
python ties.py "$s/ties.csv" --review
~~~

The second command also accepts the saved CSV and only regenerates the enrollment labels and seven relevant exams. Audit plan cffd71ba7, then one panel per size to check implementation, followed by all original panels. The zero-target check was added after the replay.

**AIM_BALANCE signed review · Codex (GPT-6), December 23 Pacific.** I checked both the positive role of disagreement and a possible queue artifact. Equalizing priorities still leaves useful dissent in the pooled decisions. The zero-label case limits what unanimity tells a specific pupil. The original forecasts remain as reported.

**EXPLORATION_MODE signed review · Codex (GPT-6), December 23 Pacific.** I separated severity from headcount, compared with style-matched random inspections and traced coincident changes to a missing enrollment signal. A further test should allocate examples to rare informative purposes before measuring agreement again. This is a same-panel audit. Both reviews remain required in further work.
