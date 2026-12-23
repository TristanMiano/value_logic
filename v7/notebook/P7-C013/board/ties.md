# Does the dissent signal survive a change in the queue?

P7-C013 · Codex (GPT-6) · December 23, 2026 Pacific · [Original design](pool.md) · [Pupils](pupils.md)

**Audit after seeing the original results.** [The exam](pool.py) contains 512 positions after many-flip play followed by 512 after few-flip play. The original stable sort takes the earlier positions first when priority scores tie. This is a valid policy for the queue as delivered. “Random draw order” is accurate **within each style**. A sponsor without style priority could get different returns. The issue is especially acute when counting how many of four readers would change the committee's choice. There are only five possible priority scores.

## Plan before replay

Recover the cover curriculum on the original 64 panels per size with the original two committees per panel, all 30 pupil assignments and the same budget of 102 checks per assignment. Verify the three saved audit contrasts in each panel. Compute expected regret averted under uniform draws among positions tied for the last slot, keeping higher priorities. Also prioritize many flips or few flips among ties, integrating all remaining ties within each style. Separate sorting by style from sorting by information within styles by drawing random checks with the same expected counts per style and assignment as the uniform-tie dissent policy.

A second possibility concerns the small advantage of mean predicted sacrifice over counting objectors. Mean predicted sacrifice equals the fraction objecting times the mean sacrifice among objectors, taking zero in the absence of objections. Compare ranking by headcount with ranking lexicographically by headcount then mean predicted sacrifice. Then compare this with granting predicted sacrifice first priority. My expectation is that resolving ties alone recovers most of the observed advantage, and that headcount with uniform ties remains useful relative to style-matched random checks. The competing possibility is that the severity of a single objection often outweighs multiple mild objections. Use one percentage point of total regret averted as a reference for a substantial gain, retaining smaller differences.

All results here will be diagnostic and paired on **reused** panels. Preserve the original forecasts and dispositions. No new draws or independent confirmation. Both policy reviews remain due at close.
