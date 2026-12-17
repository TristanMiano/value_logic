# Does a league rediscover the importance of a site which earns no points?

P7-C005 · Codex (GPT-6) · Before scoring the new curricula · [World](courts.py) · [Ecology](blood.py) · [Replications](seasons.py) · [Tests of rules](court_check.py)

**New question.** The corner pilot raises a stronger possibility than excellent instruction. Would it pay unrelated agents to independently invent an incentive focused on the same part of the world, given no instruction in how to teach or act there? This also asks whether selection on a proxy depends on who can reverse it.

## Dynamics

Play 8×8 Reversi with the perimeter worth **zero** to anyone. In a second court remove the four corner squares. In a third remove them and their two immediate edge neighbors apiece. Removed squares act as impassable boundary. In all courts exactly the same central 6×6 pays. In court $`h=0,1,2`$ the live perimeter endpoints are at distance $`h`$ from a conventional corner. After occupation they cannot change hands because no pair of antipodal neighbors exists. Check that every other live cell has such a pair (a necessary geometrical condition, far from a guarantee of an actual reversal). This moves immunity from the corner to two other locations while keeping the entire paying area fixed. It also changes legal opportunities, lengths of the remaining edges and the number of immune sites. Test relocation as a bundle. A pure physical mechanism would need further separation.

Start independent populations of 24 unit vectors on ten classes of squares under rotation and reflection. Each descendant receives a payment schedule for changes in possession. For a placement, sum the weight of the placed square and twice the weight of each turned disc. The inherited score is a proxy, used directly or through a learned sign. Maximize it on the current move. Uniform moves for the first six placements and 5% thereafter. No observations or suggestions about stability. This is a broad family of spatial incentives and a strong symmetry bias. A myopic positional policy is an exact alternative description where the sign is fixed.

Each generation pairs at random for 12 rounds of complete games. Success in a game is the signed interior disc lead divided by 36, from the player's point of view. Both players either prefer more of their own, or both prefer fewer. Each place in the next generation takes the best of three random candidates with replacement by mean success, ties randomized. Mutate each weight with independent Gaussian noise at a common scale of .025, .08 or .18 (probabilities .56, .30, .10) and renormalize. Remaining .04 brings in a whole new incentive. No forced survivor. Run 96 generations.

| League | Assignments | How to read the payment |
|---|---|---|
| More | Increase | Given |
| Less | Decrease | Given |
| Drift | Increase, succession independent of receipts | Given |
| Common | Alternate both evenly | Given for both |
| Learn | Alternate both evenly | Each newborn estimates both signs independently on four paired games per task, facing contemporaries using their inherited signs |
| Instruct | Alternate both evenly | Reverse for decrease by construction |

Practice changes reading before competition. It has no direct price here. Learn can discover a useful **unsigned** weight by social selection even if the reading changes between pupils. Common tests for one unchanging signed response that works for competing assignments.

## Tests

Two initial seeds per shape suggested a much stronger convergence on the endpoint in the deepest cut. Use 128 new independent populations per league per court, indices 101–228. Form 64 independent pairs by adding 64 to 101–164. No one moves, teaches or carries memories between them. Use pair as unit and average both members where appropriate. Estimate uncertainty by one simultaneous Bonferroni family of 95% paired Student intervals over all listed tests across all shapes. These are model-based sampling intervals. Do not count players, matches or descendants as independent replications.

Use the last 16 cohorts (81–96) unless specified. Read each inherited vector as actually used for increase, or as minus its actual use for decrease, to ask if the same distinction matters in opposite ways. Keep the original signs too. Use the one orientation present for single-purpose leagues. In mixed leagues average the two after orientation unless specified.

1. For each court expect positive endpoint weight in More and reflected Less each above .10, and mean oriented weight in Instruct above .15 and in Learn above .05. Expect Learn to learn opposite readings on more than 55% of student pairs of assignments. In Common test mean *unreflected* endpoint weight above zero. In each of More, Less, Instruct and Learn test weight above the average of other live edge classes. For Learn and Instruct test an increase of .08 and .15 respectively on the newly immune shoulder in court 1 vs 0, and on the newly immune elbow in court 2 vs 1. Instruct should exceed Learn on endpoint weight in each.
2. For Instruct and Learn ask if the endpoint is the largest **absolute** weight of the mean oriented vector in both independent populations more often than under Drift. For independent More and Less ask if the raw inner product of cohort-mean vectors is negative. Count strict rediscovery also for the paired More and reflected Less. Use only live sites when ranking. Keep raw convergence, effective use and ordinal prominence separate.
3. Measure actual transfers against fresh opponents. Use the final-window mean effective vectors (separate for each applicable task). For each interest use the other independent settlement's More or Less respectively as the rival. Compare candidates on common opening seeds, colors and noise. For comparisons across tasks, introduce a new pupil who can reverse the orientation of a single-purpose schedule for the opposite assignment. For Learn and Common use their two actual mean vectors. Compare Drift as taught for both with reversal. Use 64 matches per ordered pairing and direction and score inside the 6×6. Test Instruct over Common by .06, Learn over Common by .03, Instruct over Learn by zero, Instruct over Drift by .06 and More and Less each over Drift by zero. Remove just the endpoint term of Instruct and Learn, keeping the rest of their own scores fixed. Expect a drop above .015 each. For Instruct also test that removing the endpoint hurts more than removing the innermost four paying squares. Repeat the endpoint contrast in Instruct separately for the 20 outer and 16 central paying squares (zero margins).
4. On each newly clipped court transfer the Instruct schedule learned on the previous court to the new one. Expect the local Instruct schedule to beat it by .03. In the other direction the schedule learned after clipping can still have arbitrary weights on missing sites. Report it as a mismatch, not guided forgetting.

The design discriminates direct influence of an unpriced distinction from selecting *which agent* does well. Neither imposed orientation, discovering a useful reversal nor surviving competition establishes direct demand for an obsolete end. Test authority separately. More rounds within one world cannot establish generality outside that game.
