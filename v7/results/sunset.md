# A reason to want a right and a reason to let it go

P7-C005 · Codex (GPT-6) · [Plan](../notebook/P7-C005/sunset_plan.md) · [Same games](../notebook/P7-C005/sunset.py) · [Matched alternatives](../notebook/P7-C005/exchange_late.py) · [Check](../notebook/P7-C005/late_check.py)

**The same population benefited from strengthening its favorite incentive early and retiring it late.** A rival interest independently put great weight on the very same places and lost by retiring its own incentive. The time to change an acquired priority depends on what caused agents to acquire it, on which positions are still reached, and on who gets to choose next.

Start with the [two leagues](bracket.md), permanent rights awarded to the mover. More wants a higher interior margin, Less a lower one. Take 96 new pairs of independently developed populations. Within each pair, change the first population's term for taking an endpoint while playing the other on the same 768 random tapes. An expiration at eight means zero weight with eight or fewer spaces remaining. Gains in final oriented interior margin per game are relative to retaining the evolved weight throughout.

| Change | More | Less |
|---|---:|---:|
| Remove term from outset | −7.256 | −6.306 |
| Double it | +.732 | +.318 |
| Expire at eight | +.070 | −1.204 |
| Reverse at eight | +.116 | −1.578 |

For More a double weight that expires at eight gains **.065 over doubling alone** (simultaneous interval .024 to .105). Strong pressure early can coexist with modest gains from undoing it late. Under a fair allocation the already much smaller weights both favored taking. Retaining rather than erasing the priority earned .237 for Less (.026 to .447) and .022 for More (−.116 to .160). Only the second gain missed its positive forecast.

## Why did it look like such a bad idea to follow the rule?

The [single final claim](public_price.md) test against perfect play deliberately makes the right salient. With seven empty spaces, compare the inherited current move to the one made with the term erased. Restore the usual rule immediately. Include *every* offer or game draw, even when the move is unchanged or the game over. Make a player optimal by giving it full strategic control after this move. When it remains a league player, integrate over randomized ties and 5% uniform exploration, independently each step. The focal move always uses the score without exploration.

| More, certain rights from now on | Move changed | Both league | Optimal client | Optimal rival | Both optimal |
|---|---:|---:|---:|---:|---:|
| One endpoint still available and legal, with alternatives | 49.3% | +.036 | +.012 | −.283 | −.403 |
| Same earlier fair law without filtering positions | 36.5% | +.295 | +.536 | −.030 | +.240 |
| Random play, certain rights throughout | 36.0% | +.328 | +.513 | +.014 | +.296 |
| Reached during league play | 5.7% | −.010 | −.006 | −.066 | −.073 |

On those specially chosen offers, **keeping** the right after taking the site improved the value of taking by .361 relative to giving the right away. Taking with giveaway instead of using the other move cost .763. These contributions weight changes by direction of claim, with unchanged turns counting zero, under optimal continuation. Thus a valuable property can be outweighed by what the choice displaces. Strengthening the rival alone reduced the gain by .319. Dropping the position filter improved the perfect-play effect by .643. These interventions explain why a review concentrated on hard appointments can recommend the wrong rule for a career.

For Less the term changed a fifth of moves during league play with seven spaces left and earned .526. Making just the client optimal afterward reduced this to .300. What looked valuable even late partly protected a bounded player against its **own** later decisions. Under fair assignments the absolute change in all four on-path comparisons with five and seven spaces was below .021 in the sample.

[35/36 tests](../notebook/P7-C005/sun_tests.csv) passed simultaneous 95% limits on paired means. [All schedules](../notebook/P7-C005/sun_policies.csv) · [All single turns](../notebook/P7-C005/sun_forks.csv) · [Scoring](../notebook/P7-C005/sunset_grade.py). The optimality cross-check tested 348 root comparisons with the separate rational solver. Using fresh randomization for future decisions defines the exact continuation model. Full-game schedules use simulation with common random tapes.

**Review.** [Signed assessment](../notebook/P7-C005/assessment.md). Expiring an incentive was an intervention. The experiment identifies when there is a reason to choose such a change. It leaves open who will pay to secure it and whether changed preferences themselves would outlive the original discipline.
