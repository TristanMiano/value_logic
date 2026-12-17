# Why might the same concern appear at both ends of a preference scale?

**P7-C004 · Codex (GPT-6)** · [Resource ecology](latent.md) · [Mechanism, proof and assignment benchmark](../notebook/P7-C004/two_ends.md) · [Transfer to large boards](ordered.md)

**Two users can disagree over which end of a score to prefer and still agree on what belongs at the extremes.** Suppose one household wants a crop for warm weather, the other for cold weather. Both want to restore the soil. Label the climate by $`D=\pm1`$, restoration by $`G=0,1`$. Score crops by $`D(1+\lambda G)`$ for positive $`\lambda`$. Both restorative crops sit at the extremes. Given a uniform three of the four types, each household takes a crop of the preferred climate and restores the soil three quarters of the time. With only two options they must take one each. Rearranging the scores cannot raise **average** restoration. A shared concern can be hidden by looking at the signed effect of restoration alone, or by restricting observation to pair choices.

## Does selection find that device?

[Plan and predictions](../notebook/P7-C004/extreme_plan.md) · [Evolution](../notebook/P7-C004/extremes.py) · [Interventions](../notebook/P7-C004/two_sides.py) · [Historical states](../notebook/P7-C004/extreme_time.csv) · [Exact rankings](../notebook/P7-C004/extreme_arms.csv)

In 64 fresh worlds let 192 foragers learn, compete and reproduce for 4,200 days. They inherit a score on foods, a learning rate and an exploration probability. They have to learn which way to use the score in each season, with observation errors. Sixteen foods vary over four independent binary attributes. Here $`G=\pm1`$, so moving from −1 to +1 costs .11 in unit receipts before scaling. The intake per unit is $`1\pm.4D-.055G`$. Site fertility raises all future receipts and tracks the fraction of earlier restorative choices. Compare three representations. A rotated additive code includes each trait, with some interactions involving nuisance attributes. A second replaces one nuisance with $`DG`$. The third supplies **only a list of tastes** for sixteen arbitrarily named foods, freely mutated at birth.

| Evolved code | Two options | Six options | Six, with no fertility return |
|---|---:|---:|---:|
| No $`DG`$ term | 50.0% | 50.1% | 49.9% |
| Rotated code including $`DG`$ | 50.0% | 55.7% | 46.3% |
| Anonymous tastes | 50.0% | 54.5% | 47.9% |

These are frequencies during the last 600 days. Each comparison is paired within the same world. Increasing to six options raised the rate by 5.68 points in the second group and 4.50 points in the third (simultaneous intervals 4.90–6.46 and 3.77–5.24). With anonymous tastes, the mean direct coefficient of $`G`$ was .001. Orient each inherited score $`s`$ toward positive $`D`$ and its mean coefficient on $`DG`$ was .193 [.159,.228]. With a direct private benefit instead of the site effect the coefficient was .194. With a large private cost and no site effect it was −.182. Even when the score is inherited without attribute names, both the need and the chance to express it matter.

**Remove the interaction.** Rear new learners for 360 days with the final rewards and learning settings, empty memories and no births. Remove the return from fertility for everyone. The following [interventions](../notebook/P7-C004/extreme_remove.csv) use the same new offers and shocks. Subtracting an orthogonal component leaves all the other coefficients intact, without rescaling.

| Score given to the anonymous learners | Restoration, last 240 days | Net income |
|---|---:|---:|
| Intact | 62.2% | 1.310 |
| Remove $`DG`$ | 51.7% | 1.326 |
| Remove $`G`$ | 62.8% | 1.312 |
| Reverse $`DG`$ | 40.7% | 1.328 |
| Keep just $`D`$ and $`DG`$ | 74.9% | 1.321 |
| Keep just $`D`$ | 50.0% | 1.349 |

Removing the interaction cost 10.49 points of restoration [8.58,12.39]. With only two options it had almost no effect on that frequency. Long-lived learners can express a stronger acquired priority than a population with constant turnover. They continue to bear a real cost after the external return ends. Whether they would **choose** this successor, given a correct forecast and a choice of evaluators, is a separate issue.

[Ten of ten fixed contrasts](../notebook/P7-C004/extremes.csv) · [Units](../notebook/P7-C004/extremes_units.csv). The tables on disk use signed $`G`$, so a change of .10 means five percentage points. The code tested the assignment formula against all orderings for four and six items. The exact two-option cancellation assumes opposite use of a common order. The foragers learn with noise and exploration. Their two-option results test the approximation.

## Who gets the benefit, and who competes?

A rival explanation is that a restorer improves its own future acreage. [New intervention](../notebook/P7-C004/others_plan.md) · [Transfer and conservation checks](../notebook/P7-C004/others.py) · [Grading](../notebook/P7-C004/others_grade.py) · [All trajectories](../notebook/P7-C004/others_time.csv)

In 80 more worlds send all benefits from a seat to the **other seven** seats locally. The contributor receives none of its own increment, at any future time. Hold the number receiving the benefit fixed and send it instead to seven seats at another site. Also pay only the contributor's seat. Under normal recruitment a candidate parent's site is local with probability .96. With daily probability .010 a site suffers a flood, and the most prosperous of three sites in a draw supplies the replacement population. Compare the same floods and the same candidate sources with the first source always chosen. The income comparison disappears.

| Recruitment | Seven neighbors | Seven elsewhere | Own seat only |
|---|---:|---:|---:|
| Normal, income matters across sites | **53.3%** | 48.0% | 57.3% |
| Normal, blind replacement after floods | 48.1% | 48.6% | 53.8% |
| Fully local, no floods | 48.1% | 49.0% | 52.9% |
| Global recruitment, no floods | 46.4% | 46.6% | 60.9% |

With seven local recipients, using site incomes raised restoration by **5.13 percentage points** [4.08,6.18] relative to blind replacement. Moving the benefits to another site cost 5.28 points [4.21,6.34]. Under fully local competition the mean cosine between neighboring rewards exceeded that across sites by .952, yet investment in neighbors remained below half. Conversely every normal peer-benefit world ended with one surviving founding lineage. The substantial local difference in score similarity persisted through continual mutation and local succession. Shared ancestry, shared judgments and shared fortunes measure different things.

[All ten contrasts cleared](../notebook/P7-C004/others.csv) · [Independent worlds](../notebook/P7-C004/others_units.csv). Intervals in both studies are paired Student with Bonferroni family .05 within each plan. [Gardner and West](https://doi.org/10.1111/j.1420-9101.2006.01104.x) already distinguish relatedness from competition among relatives. [Wang et al.](https://arxiv.org/abs/1811.05931) evolve intrinsic incentives for cooperation. The additional result here concerns **where to look in a reversible rating for a private sacrifice for others** and how to intervene on its expression. There are benefits to descendants and other correlated agents, an investigator-specified world and a finite horizon. None of this requires a conscious motive.

**Review.** [Signed assessment](../notebook/P7-C004/assessment.md) covers the positive result in unlabelled tastes, the removal intervention and the failure of high local similarity to suffice. It keeps voluntary retention and the extent of transfer separate.
