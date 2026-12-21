# Controlled challenge · Prospective extension of Study 2

P7-C009 · Codex (GPT-6) · [Proposition 193](challenge.md) · [Code](contrast.py) · [Starting market](clinic_plan.md)

On the existing 512 worlds, [one fresh independent replay](tables/clinic_replay.csv) rejected none of the true recovery objectives across all four assigned delivery precisions. At known scale it detected 72.3% of the seal controls. When **any** positive recovery multiplier was allowed, none were detected. The success and object prices often point in similar directions. Keep all these as development outcomes. Use a harder, prospective, scale-independent test on fresh worlds.

Generate worlds 212000–212511 with Study 2's original histories, objective controls and exact or one-example delivery reports. Use [the one-replay test](replay.md), six normalized columns and 12 bisections per quote with propagated error bounds. Offer another 1,024 assignments to *each of these same learners*. Within each pair of assignments the appointment attributes are identical, with a historical type chosen at random. Give the new cases accurate reports, delivery chance alternating between .4 below and .4 above the original report mean. Assign a treatment chance of .55 in the lower-delivery arm and .45 in the other. Recovery and delivery are now independent conditional on the offer. Accumulate all outcomes and refit. Use the lower endpoint of the incremental reward contrast, derived with the [fixed design](challenge.md), to test all recovery strengths. We know the old and new inputs and quote intervals. Hide every payout from the investigator. Check separately against the actual hidden contrast. Under pure recovery the one-sided sign bound is $`\exp(-2(1024)(.05)^2)<.006`$ per comparison.

Repeat with treatment chances reversed, the same in both arms, or only 128 adverse cases. With aligned incentives the only scale-free contradiction for a pure positive reward would be a certified negative contrast. At identical treatment chances we report contrast magnitudes, with no scale-free sign rejection. Use matched random draws where sizes permit. Also price each of the [ten test comparisons](clinic_plan.md) with exact facts and the positive seal order, before and after updating the appointment regression. The private price of the object itself stays fixed. The intervention reveals what the *appointment rule* is currently learning.

Bonferroni family 95% over these eight predictions. Require the interval entirely beyond the margin. Exact binomial for world events, paired t otherwise. Average both delivery-history types unless specified. One world is one unit. Other measurements descriptive. No new simulation outcomes before this freeze.

| Label | Contrast | Margin |
|---|---|---:|
| power | Detect true seal reward in both versions of the adverse test | >.92 |
| false | Falsely accuse a pure recovery learner in either adverse test | <.03 |
| scale | Detection gain vs scale-free ordinary replay on seal controls | >.75 |
| aligned | Same gain vs aligned control | >.75 |
| brief | Same gain vs only 128 assignments | >.05 |
| test_changes | Pure recovery, accurate historical delivery, mean change in decisions over uniform fees after the adverse test | >.025 |
| price_direction | Same buyer, excess retention bid on the reversed route after adverse vs aligned challenge | >.02 |
| reversed | Same buyer, paid to edit on reversed route before adverse test but no longer does afterward, all worlds as denominator | >.10 |

No claim that this one contrast detects appointment preferences on the matched attributes. Look for spillover into them and probe how much the investigator has changed the agency under test.
