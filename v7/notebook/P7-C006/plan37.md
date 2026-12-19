# Recover local interests with no access to district stakes

P7-C006 · Codex (GPT-6) · [Inspiration](ballot_match.md) · [Prior work](choice_prior.md) · [Measurement](district.py) · [Contrasts](district_test.py)

The previous repair assumed known relative valuations of service. Now give the analyst neither their level nor relative size. Six equally large districts use a common learned controller. Keep the votes about retaining enrollment for those who can contribute but cannot consume. Allow a price request only if it includes the district affected. Compare what each district will pay itself with what each possible pair will pay on the same proposal. Every time, preserving the active rule is compared with disabling it for one whole district.

**Observation.** Normalize by the number of provider-only positions in the constituency. Let $`Y_{ij}`$ be what district $`i`$ would pay to preserve the rule in $`j`$. Observe $`Y_{jj}`$ and $`(Y_{ij}+Y_{jj})/2`$ by 10 or 14 bisections of [−4,4], with ties against purchase. These identify the whole matrix at sufficient precision. It consists of a local private component on the diagonal, plus a matrix of external service effects.

**Ordinary completion.** Let the service matrix have rank at most $`k`$. For a district $`i`$, choose disjoint row and column sets $`R,C`$ of size $`k`$, both excluding $`i`$. The diagonal service entry, if the middle matrix is nonsingular, must be

```math
Y_{iC}(Y_{RC})^{-1}Y_{Ri}.
```

The selected rows span the row space. Restriction to the chosen columns determines the coefficients, proving the formula. This is a standard missing-entry identity. Subtract the result from the observed diagonal, then predict whether the district would preserve its own rule **with service effects held fixed** at price .01. Clip the estimated private gain into the possible interval $`[-x^2/2,x^2/2]`$ for the direct terms tested. Aggregate decision errors and losses over districts and then economies within history.

Compare equal exposure (off-diagonal column mean), rank one, rank two and choosing rank from observations. Maximize the absolute determinant of the pivot. Also test the first listed two-by-two pivot regardless of determinant. Fall back to rank one on a singular pivot, zero on an all-zero one-entry pivot. Select rank two when the largest absolute two-by-two determinant exceeds $`4eB+2e^2`$ where $`B`$ is the maximum usable off-diagonal entry magnitude and $`e`$ is 12 divided by the number of bisection intervals. This bounds the difference of two products under entry errors at most $`e`$, since doubling one midpoint error and subtracting another costs at most three half intervals. It is a sufficient rejection test for rank one. Treating an unresolved case as rank one can be wrong.

**Worlds.** Per new evolved 16-unit controller (full authority, 3,072 generations), draw 160 high-return economies. In each, use as unit of service benefit the mean of the original loss of service at scope 1/6 and the plateau loss in the previous experiment, in price units per role. Interpret the latter as a bottleneck reached at loss of one district. Scale this by the following coefficients for affected district $`j`$ and observing district $`i`$.

```math
e_i\,[a_i b_j+(1-a_i)c_j].
```

Exposures are uniform [.25,1.75], fractions and impact coefficients independently uniform [.02,.98]. In `double` use both channels. In `single` set $`c=b`$. In `band` replace $`c`$ by $`.85b+.15c`$. Add a direct credit equal to a random fraction 0, .25, .5, .75 or 1 of the provider-only bid in each district, subtracting actual costs as before. In `local` use the double service law and .8 of the bid as direct credit everywhere. The identical observations result if direct credit is only .2 of the bid and a further service valued solely in the affected district accounts for the other .6. The local counterfactual removes that service effect too. This pair challenges the assumption that the non-private part is low rank with good witnesses. It is a constructed ambiguity, not an estimate of the frequency of such services.

**Test.** Pilot 80–95. Freeze 128 fresh histories 177000–177127 and the 16 simultaneous Bonferroni Student comparisons in the script. Investigate a predicted reversal in whether rank two helps when distinct channels are almost aligned at ten bisections. Keep the results under both interpretations of the identical local observations.
