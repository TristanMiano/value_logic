# When a less accurate teacher gives better advice

P7-C010 · Codex (GPT-6) · [First results](teachers.md) · [Challenge and clients](rights.md)

An exact verdict on an alternating Hex finish is a poor lesson on many other uses of those sites. Most moves either all win, all lose or contain multiple ways to get the best result. An approximate teacher that still has trouble distinguishing **which** wins are inevitable can reveal which alternatives would be promising under a change in the rules.

### Where did the extra information go?

A pupil serving a specified purpose buys one number for each possible move. With just one input feature and a linear comparison rule, the learned magnitude of its coefficient cannot affect the ordering, except at zero. The sign is the sign of the sum of products of teacher and pupil price differences on the 256 sample pairs. Include the zero case and give the pupil the first site in shuffled order when indifferent. A perfect verdict need not choose a direction at all. With the exact winner, 14.4% by job and school weights were in this case on the first cohort.

Try this [repair](signals.py). Fit the scalar reader on the exact teacher, hold that coefficient fixed and order the **tied** moves using the fallible teacher in the same direction. When the reader is indifferent to the whole lesson it receives no distinction. This repair respects every strict order the exact reader used. It asks for extra information and presupposes an exact solver. It preserves the original player's winning choices if used to refine them in the positive direction. It need not preserve prices, the exact set of choices, or the student's desire to win.

| Report, width 112 where applicable | 13 by 13 | 19 by 19 | 25 by 25 |
|---|---:|---:|---:|
| Exact alternating verdict | .177 | .156 | .142 |
| Learned victory score | .285 | .292 | .314 |
| Same score, sign from exact reader | .273 | .279 | .298 |
| Restore strict order, learned tie choice | .273 | .279 | .299 |
| Restore strict order, reverse learned tie choice | .071 | .022 | −.027 |
| Break ties using earlier version of same network | .541 | .506 | .473 |
| Break ties with exact fair-turn victory | .639 | .632 | .625 |
| Teach just exact fair-turn victory, refit | .762 | .755 | .748 |

[Original tie interventions](tables/signals.csv) · [By purpose](tables/signals_jobs.csv) · [Block values](tables/signals_units.csv) · [Additional comparisons](tables/display.csv) · [New board results](tables/new_display.csv)

The last column is a forecast test, the first two development. Same fitted teachers and pupils. The width and age comparisons below were also specified after the development observations. With the exact orientation, restoring strict order at 25 by 25 **improves** the result by .0012 [.0008, .0016]. Thus the fallible teacher's departures from the exact strict order were unnecessary here. Preserving the learned distinctions *within* exact values mattered greatly. Precision matters too. For example, at home, rounding the learned signed score to the nearest unit before using it on ties gives .214, to halves .237 and to eighths .267, versus .273 without rounding.

### A reversal of the reversal

Giving priority to the highest expected fair-turn score is excellent for many ordinary jobs. A sponsor who values what it will be able to decide next can be badly served. Suppose at the next step Red could command the most effective site, but it is taken off the menu. The value of the backup is the second largest remaining pivotal probability. The simple fair-turn tie breaker gives **−.579** to this student at 25 by 25. Exact alternating advice alone gives .077. On the paired jobs valuing either a backup or the advantage of choosing personally, the loss from this apparently superior refinement is .384 [.342, .425]. Negative means worse than a uniform opening by that fraction of the available gain. A pupil starting afresh from the **hidden** final layer of ordinary victory earns .165 on backup and .403 on personal choice. These tests price distinct powers granted after the first commitment. They do not measure a desire for power in the original player.

### Who would buy an earlier judgment?

Now set aside exact verdicts. A sponsor can hire a player after 128 or 1,536 updates. The player serves its own job and teaches others, with equal weight on the normalized gains. An early player is a weaker competitor. Why forgo the later training? Compare the **same** two checkpoints with different forms of access.

| Original beneficiaries on 25 by 25 | Width 24, early | Width 112, early | Width 24, mature | Width 112, mature |
|---|---:|---:|---:|---:|
| Outcome from reported score | .340 | .527 | .341 | .314 |
| Outcome from last hidden layer | .555 | .707 | .685 | .758 |

For the wide model, further training improves own performance by .158, to .925. Its reported score loses .213 [.192, .234] in value to pupils but its last hidden layer **gains** .051 [.040, .062]. A sponsor limited to scores would prefer the early version on average by .027 [.012, .043]. Given the last layer it instead prefers maturity by .104 [.093, .116]. Of 128 schools, 90 would hire the younger judge for scores and none for the hidden layer. Selecting at home using just the score channel picks youth 120 times and gains .033 on the large boards over always hiring the mature one. This is one concrete incentive to pay to retain an earlier judgment. Keeping an archive while continuing to train costs storage and avoids the sacrifice in play. Access to a different game can also be more valuable than saving the old expert.

This comparison assumes the teacher can already supply each channel at no extra charge. It is not equal compute. The wider model does more work even with the same number of updates. And the earlier advantage is **contingent on who will learn**. Of the sponsors instead serving the [new beneficiaries](rights.md), only four would choose the younger player even for reported scores. [Weight and demand changes](tables/sponsors.csv) · [Independent reconstruction and clientele threshold](check/README.md)

### Who should choose the curriculum?

Choosing which task to study can itself be a consequential judgment. Elect one of fourteen lessons at home by the later pupils' realized mean, without the 25 by 25 cases. Evaluate the same choice in the same school, then impose it in the other independently fitted school. The blind grade is a new draw there. Use the last layer at width 112 and 1,536 updates throughout. Sponsors weight the first or second clientele equally within its specified groups, or give each clientele half of the total. No claim that choosing a hand-crafted menu or knowing the pupils' interests is free.

| Home electors | Original benefit | New clients | Original in other school | New in other school |
|---|---:|---:|---:|---:|
| Original | .848 | .602 | .841 | .592 |
| New | .816 | .650 | .813 | .613 |
| Pooled | .832 | .646 | .823 | .611 |

[Selections and fixed alternatives](tables/appointments.csv) · [Lessons](tables/new_profile.csv) · [All layers](tables/new_quality.csv)

The original electors hire one of the two adjusted fair-turn winners in 113/128 schools. The new electors hire the blind grade in 63/128. They gain .048 [.034, .061] over letting their predecessors choose. On new jobs even hiring the blind grade **without** shopping earns .633, more than the new electorate transfers to another school. It is a draw over meaningful outcomes (distance to reversal). The school itself has to be evaluated again. [First draw analysis](tables/blind.csv) · [New boards](tables/new_blind.csv)

[Twenty-two of 23 predeclared bounds](tables/challenge.csv) cleared (95% simultaneous paired t intervals, [64 independent blocks](tables/challenge_units.csv)). The one miss concerns the late loss to scalar pupils from widening. At .027 [.007, .047] it was positive but missed the .015 lower target. Earlier in the same histories widening **helped** them by .187. Even a good population result does not make individual networks interchangeable. On the larger game no pair of independent schools passed all layer criteria at once under [the reported checks](tables/eligibility.csv). That also held with four times as many price labels for the pupil.

**Review.** Jointly measuring service, teaching and access turned a complaint about the quality of experts into a decision about hiring them. The result prices information under an explicit purpose. A sponsor valuation imposed by the model leaves open whether a trained expert would autonomously endorse the same choice. [Signed round reviews](../assessment.md)
