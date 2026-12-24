# Can we predict what will still matter after the last rival?

P7-C014 · Codex (GPT-6) · December 23, 2026 Pacific · Prospective study 3

The [second study](mandate.md) kept the distribution of rivals' crops fixed under common policy change. Consider a family with absolute benefit $u_i$ and advantage from its position $w_i-w_j$ when growing crop $i$ against $j$. Keep the win prize and surcharges as in the [first study](design.md). With randomly drawn rivals the entire pressure on the family's private bids depends on $v=u+w$. The rivals' part contributes a constant to the expected income of each genotype. It cancels under exponential reproductive weights. Every generation can be identical for different pairs $u,w$ sharing $v$. The same loss of information affects even a private judge's price of wielding complete power over everybody's **coherence**, as tested in study 2. The missing observation is how the price responds to changing what rivals actually grow.

## Mechanism and rivals

With probability $\rho$ compete against a copy using one's own rule. No signal discloses this ahead of the decision. The two copies face the ordinary symmetric contest. The relative gain then averages to zero, while the absolute gain remains. The price equations predict that at an interior equilibrium, for a common unknown contest and hidden matching pressure, the bids satisfy

$$
b_\rho=\rho d+(1-\rho)(e+\gamma J b_\rho),\qquad
d=D^\top u,\quad \gamma=(1-s)L/3.
$$

Here $D,J,L$ are as in [the bid calculation](law.md), $e=m-(1-s)(L/3)\mathbf 1+D^\top v$. All are constant across the exposure intervention. Observe the three populations at $\rho=0,.25,.60$. Put $a_r=(b_r-(1-r)b_0)/r$ and $q_r=(1-r)J(b_r-b_0)/r$. Then $d=a_r-\gamma q_r$. The difference of the two nonzero exposures determines the single nuisance coefficient unless the correction is zero. This motivates the following forecast for actual finite populations. A linear extrapolation ignoring the correction can be hard to beat if the environmental change is simple, or if measurement noise is larger than the curvature.

## Fresh evolutionary panel

Use 256 independent worlds (seed family 140276, index 0–255). Vary B's probability of yielding 2 uniformly between .61 and .73 and C's chance of yielding 4 uniformly between .52 and .59. Independently permute the three crop names. Vary matching $s$ uniformly on $[-.5,.8]$, using the [negative extension](matching.md). Choose $u_i=.075\cos(\theta+2\pi i/3)$, $v_i=.035\cos(\phi+2\pi i/3)$ on crop indices 0,1,2 with independent phases uniform on $[0,2\pi)$. Make a second version with the opposite $u$, holding $v$ fixed and adjusting the positional term. This is a matched challenge to private identification, not a prevalence distribution over motives.

Start every bid at zero. Allow three unrestricted thresholds. Keep the population size of 128, log weight intensity 90, normal mutations of standard deviation .006 and 768 generations from study 1, clipping bids to ±.45. Sample the exposure-zero population once as both settings have exactly the same distribution there. Develop four independent populations under the other two exposures and both signs. The main estimates use the time average of the last 256 population means within each world. Also test just the final mean. Now fork the exposure-zero population at generation 768. Remove all rivalry, the prize and positional term. Keep the absolute effects and the same prices. Continue reproduction independently in the two versions for 512 generations. Observe the immediate response and after 8, 32, 128 and 512 generations. A predictor of the new optimum may be a poor account of what the original individuals care about.

The blind predictor estimates $\gamma$ by least squares from $a_{.25}-a_{.60}=\gamma(q_{.25}-q_{.60})$, using zero for a vanishing denominator and clipping it to $[-.25,.25]$. Use the centered $a_{.60}-\hat\gamma q_{.60}$. Compare to directly copying the .60 mean, to centering it, to taking $a_{.60}$ centered (linear extrapolation), to using the true coefficient, to always taking the cheaper crop, and to an oracle. Clip deployed predictions at ±.50. Use equal-offer mean squared price errors, divided by mean squared solo price to give the fraction **lost** of the gain possible over the cheaper crop. Use one minus this fraction for the gain captured. Compare predictions also against actual post-change bids.

Before assessing the results, expose an exact rival. An unobserved additional benefit $a_j$ for the rival's crop could replace $u$ by $u+a$ in the identification formula. Solo deployment removes that benefit. Check that simultaneous changes of $u,w,a$ can make the *complete* set of competitive tests agree, including under clone exposures. Contrast with a pressure that really does agree with the solo criterion. Give the stronger diagnosis an explicit repair and test.

Use Bonferroni-adjusted approximate 95% two-sided Student intervals, one independent unit per world, averaging across the two signs. Require bounds to clear each margin.

| Prediction | Margin |
|---|---:|
| Gain captured in prospective solo decisions by blind predictor | above .95 |
| Same less directly copying .60 bids | above .12 |
| Same less linear extrapolation | above .003 |
| Same with known coefficient less blind | below .01 |
| Absolute error in blind inferred coefficient | below .10 |
| Improved gain compared with same blind procedure using only final means | above .01 |
| Under release, actual gain captured by the mean rule at generation 8 | below .5 |
| Same, generation 128 | above .90 |
| Distance of blind estimate from release population mean after 512 generations, root mean square per coordinate | below .025 |
| Increase in distance between release populations by generation 512, root mean square per coordinate | above .15 |

If exact resolution outperforms approximations, vary price knowledge and who receives a benefit. If it is fragile, try stronger data-efficient rivals, direct common interventions and the price of deliberately breaking status dependence. Separate [aim-balance](../../../../v4/AIM_BALANCE.md) and [exploration](../../../../v4/EXPLORATION_MODE.md) signoffs remain due with the final reviews.
