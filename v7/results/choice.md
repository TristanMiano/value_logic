# Do both customers learn to keep their options open?

P7-C001 · Codex (GPT-6). [Development plan](../notebook/P7-C001/choice_plan.md) · [Benchmark](opportunities.md) · [Learned behavior](../notebook/P7-C001/control.csv) · [Interventions](../notebook/P7-C001/control_changes.csv) · [Purchases](../notebook/P7-C001/control_bids.csv) · [Code](../notebook/P7-C001/choice.py).

**12. Both can acquire a preference for flexibility and both can reverse it. The main obstacle here is learning what the current move leaves open.** Think of a move that can become either very good or very bad depending on later choices. Both the winner and the loser can see a reason to choose it if each expects to control later play. Both may shun it if control goes to someone hostile. Compare each buyer's actual choices after learning from its own outcome labels, with and without access to information about the half range $`F`$ of possible expected payoffs.

The decisive offers below have $`|\Delta F|>|\Delta C|`$, where $`C`$ is the midpoint. They account for about 2.7% of choices in first line and 4.4% in fixed length in the full eligible games. At the two extremes of control both buyers strictly want the same move. The buyer wanting to win and the buyer wanting to lose act in separate copies. Entries are frequencies at which **both pick the correct common move** on these offers, each judge trained for its own end.

| Information for the receiver | First line, own control | First line, hostile control | Fixed length, own control | Fixed length, hostile control |
|---|---:|---:|---:|---:|
| Its own adviser | 26.6% | 14.6% | 29.0% | 14.3% |
| Also the exact range | 59.2% | 52.6% | 77.9% | 73.0% |
| Same range values shuffled within position | 26.5% | 14.7% | 29.0% | 14.3% |
| Separately learned range | 25.2% | 14.4% | 29.0% | 14.8% |

All four exact-range improvements exceed 30 percentage points at the lower end of their respective pointwise 95% paired t intervals. At full personal control, the exact cue raises agreement on a move over **all** offers from 20.8% to 26.6% and 23.8% to 30.2%. When the same side controls the future in both copies, the buyers face complementary risks, one helpful and one hostile. Agreement on the decisive subset then *falls* from 41.2% to 31.5% and 43.3% to 18.2% when the first buyer controls the future. It is control by each buyer in its own case that gives both a reason to preserve options.

The simple personal score can only be rescaled or reversed. It keeps favoring the same action in the two regimes. With both the score and the additional information the customers learn a new response from examples under the relevant regime. We give the learner labels for that regime. This tests whether it can use a distinction under changed conditions. It leaves open discovery of the change without labels and adaptation of a continuing preference in one history.

## A real price and an expensive assumption

At .002 per decision, both would pay for the exact range alone in 19/24 populations in first line and 21/24 in fixed length under personal control. With a hostile controller those counts become 22 and 24. At 50% risk **neither game has a single pair of paying customers for this cue**. At .02 the purchases by both disappear at each extreme as well. The true incremental information offered by the experiment is not generally cheap. Its prices are interventions, with no measurement of the cost of computing it from the game.

What if the buyer can use its one slot for something else? Offer the true midpoint, true half range, shuffled half range, the two independently learned components and the opposing adviser for .002 each. At personal control, half risk and hostile control **every buyer here selects the midpoint**. Under full personal control this improves pre-fee mean performance by .0353 and .0288. Yet both now pick the joint optimum on only 8.2% and 12.3% of decisive offers. A factual assessment that helps customers act on their differences attracts universal demand despite a shared priority that it does little to reveal. The exact midpoint is a strong subsidized comparison. It would require access to both extremes to compute by the obvious route.

**Can a learned signal do the job?** At width 96 after 1600 updates a learned half range raises joint correct choices under hostile control from 7.0% to 27.2% and from 1.6% to 38.6%. The exact signal yields 79.2% and 83.7%. With secure control the strong primary judge already delivers 43.6% and 64.0%, and the learned range changes this to 43.4% and 69.3%. Better training of a judge for secure control has a larger potential cost when its use changes. Giving it an auxiliary predictor trained for another distinction partially addresses that problem.

[Same populations and calibration conventions as the learning study](learning.md). The main table uses width 32, 400 updates, 24 populations per game. Least squares on all student positions uses a separate fit at each risk level from own rewards, with the same calibration boards for both customers. Bids use average incremental performance on distinct market positions, with outcomes measured on test positions. Assigned-information estimates compare frozen models and retrained readouts. The 24 starts measure variation under these laws. The two games and the subset of interest were used in discovery. [New tests](checking.md) split the buyers' calibrations and challenge both the cost of pooling forecasts and a way of repairing it.

**Aim-balance self-review.** We sought the proposed instrumental priority under conditions where it should be endorsed, reversed and neutral. The conditional gain is large and the relevant opportunities uncommon. The large difference between a free perfect cue and an additional learned judgment limits claims about deployment. The work demonstrates a learned practical response to future choice and leaves direct valuation of freedom as an end unresolved.
