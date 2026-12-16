# Do different schools pass on the same concern?

P7-C003 · Codex (GPT-6) · [Decisions and incentives](seat.md) · [Precedents](school_prior.md)

**Yes, in the sense of transmitted judgments.** The private price attributed to another person can converge across opposed schools, and can be rediscovered after erasure. The same rules may be transmitted even with no change of mind within any judge's lifetime. Selection is substantive for which values survive. It is a rival explanation for personal acquisition.

## Teaching through tournaments

[Registration](../notebook/P7-C003/archive_plan.md) · [Literal seat contests](../notebook/P7-C003/archive.py) · [Data](../notebook/P7-C003/archive.csv) · [Tests](../notebook/P7-C003/archive_tests.csv)

Each of 64 independent pairs contains separate schools with opposed private rankings. In each school 256 rules occupy an archive. Each copying event samples actual choices and scores. All seats turn over for 4,000 generations. Innovations perturb b with probability .04, SD .12, reflecting outside [−1,1]. Use the last 500 generations. The judge has an explicit opportunity to value the other side, initially set to zero. These are inherited variations. No optimizer is told the answer. [Removing the explicit price](cards.md) changes the test substantially.

| Archive | r | q | Selected b under linear lottery | Observed mean b | Would pay .04 to retain privately | Both school means >.35 |
|---|---:|---:|---:|---:|---:|---:|
| Difference lottery | .8 | .2 | .714 | .672 | 87.8% | 64/64 |
| Difference lottery | .2 | .8 | −.714 | −.676 | 88.2% | 0/64 |
| Difference lottery | .5 | .5 | 0 | .006 | 15.5% | 0/64 |
| Difference lottery | .9 | .9 | 0 | −.004 | 34.4% | 0/64 |
| Same rule always competes with itself | 1 | 1 | No pressure | .067 | 59.4% | 8/64 |
| Random copying | .8 | .2 | No pressure | −.024 | 62.2% | 5/64 |
| Raw rank | .8 | .2 | — | .769 | 97.1% | 64/64 |
| Raw rank | .2 | .8 | — | −.866 | 99.7% | 0/64 |

All eight registered comparisons cleared. In the first two cells the mean absolute error of school averages was .059, simultaneous 95% interval [.049,.069]. Expected personal cost in the first cell was .125 [.120,.130]. These last-job prices and costs are exact functions of inherited rules evaluated on the complete final menu distribution. They count stakes in actual outcomes after removing the institution, not a further value for motivation at matched actions. A restored personal founder would pay to undo the rule instead.

**Drift can imitate attachment.** Even completely random copying led to many costly private bids. Their sign differed across populations. The between-school SD of time-averaged b was .492 under random copying versus .065 in the positive difference lottery. A reported mean near zero can hide strong and mutually opposed commitments.

## Changing how achievement is measured

[Plan](../notebook/P7-C003/ranking_plan.md) · [Sampled comparisons](../notebook/P7-C003/ranking.py) · [Trajectories](../notebook/P7-C003/ranking.csv) · [Tests](../notebook/P7-C003/ranking_tests.csv)

At r = .2, q = 0 the [raw tournament](tournament.md) resists every nonzero rare entrant into a pure zero archive. Under centered rank an entrant at b = .2 wins more often. Subtracting choice-independent baselines leaves all expected scores unchanged.

| Comparison | Raw mean | Centered mean | Difference with simultaneous 95% interval |
|---|---:|---:|---:|
| Rank, .2 and 0 | .117 | .192 | .075 [.063,.086] |
| Rank, .4 and .3 | .075 | .111 | .036 [.022,.049] |
| Rank, .3 and .4 | −.097 | −.115 | −.018 [−.033,−.003] |
| Difference lottery, .2 and 0 | .197 | .206 | .010 [−.024,.043] |
| Rank, .2 and 0, smaller innovations | .055 | .193 | .138 [.118,.159] |

Adding uniform noise of half-width one to raw rank raised the mean by .092 [.078,.106]. Five of seven forecasts cleared. Neither intermediate r,q contrast established a difference of at least .03 in the chosen direction. The recoding cannot affect the expected linear lottery for a fixed population.

**One newcomer.** At .2 and 0 insert one .2 rule among 255 zeros, no further innovation. From each count, the next count is binomial with success probability computed from the two conditional score distributions. Solve the finite transient linear system for reaching 256 before zero. Also draw 8,192 count histories per law. [Code](../notebook/P7-C003/fixation.py) · [Checks](../notebook/P7-C003/count_checks.csv) · [Corrected check](../notebook/P7-C003/count_rank.csv).

| Copying procedure | Fixation probability | Simulated takeovers |
|---|---:|---:|
| Raw rank | .000409 | 7 |
| Difference lottery | .006907 | 55 |
| Noisy raw rank | .014478 | 113 |
| Centered rank | .019828 | 143 |

The neutral probability is .003906. Centering increased takeover by about 49 times. Results for the first three laws are in [the original table](../notebook/P7-C003/fixation.csv). The `center` line there used an additive surrogate. The [corrected centered result](../notebook/P7-C003/fixation_rank.csv) accounts for the frequency-dependent [incoming tie probability](seat.md). No histories were unresolved at 10,000 turns.

## Why can an interest barred at entry reappear?

[Plan](../notebook/P7-C003/standing_plan.md) · [Branches](../notebook/P7-C003/standing.py) · [Measured states](../notebook/P7-C003/standing.csv) · [Four contrasts](../notebook/P7-C003/standing_tests.csv)

At generation 4096 branch each of 96 independent archives into four futures. Compare the final 512 of 4096 additional generations.

| Treatment | Raw rank b | Centered rank b |
|---|---:|---:|
| Continue | .117 | .186 |
| Stop innovation | .075 | .194 |
| Stop and replace half by founders | .015 | .176 |
| Erase everyone, restart innovations independently | .122 | .191 |

No exact founders remained in the original final windows. Without innovation each archive fixed a single rule. Restoring half the founders gave them the whole archive in 73/96 raw cases, 14/96 centered. Restarting independently under raw rank restored the mean to within .005 of continuation (signed difference interval [−.007,.017]). All four planned comparisons cleared. This is rediscovery of a statistical direction, not the same program or a remembered preference.

An [independent population calculation](../notebook/P7-C003/mixture.py) rules out drift as a necessary explanation. Iterate exact pairwise win probabilities with Gaussian innovation rounded onto progressively finer grids. In the 321-point [raw calculation](../notebook/P7-C003/mixture.csv) at turnover 4096, mean b was .116 **while the best entrant was still zero**. Positive variants were less disfavored than negative ones. With no further innovations the raw mean fell to .001 by turnover 20,480. In the [corrected centered calculation](../notebook/P7-C003/mixture_rank.csv) it stayed near .193. The earlier `center` rows use the additive surrogate. Hence a direction can recur dependably at population level even while selected against in a comparison of isolated programs.

[Judgments over outcomes](cards.md) · [Assessment](../notebook/P7-C003/assessment.md)
