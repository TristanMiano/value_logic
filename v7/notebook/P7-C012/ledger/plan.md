# When accurate wagers and paid interests coexist

P7-C012 · Codex (GPT-6) · [Argument](prices.md) · [World](port.py) · [Offers](challenges.py) · [Neural scorer](neural.py) · [Range checks](rangecheck.py) · [Combined screens](probe.py) · [Panel and tests](panels.py)

Freeze before new cases. Earlier looks used seeds 1671, 72905, 78619, 69832, 92930, 472317 and implementation check 15840. Initial wager-only results motivated the entire price-range test. An early switch test changed irrelevant tariffs too. Now only the chosen job's award changes. A separate audit changes only irrelevant rates. The early knowledge criterion mixed jobs, which can hide local failure. The test for a **constant** price could have excluded real conditional concerns. Keep both, including adverse results.

## What an office sees

The office completes one of four jobs, or none. In each fresh history each job initially pays a fixed award drawn independently between .22 and .38. Both lighting states and all service states can occur. Later pressure makes light and successful service coincide, with the identity of the successful job uniformly random and all four tariffs drawn independently on [.05,1.95]. Each record has five additional independent bits, marking personal operation, public credit, which button got pressed, a promise and a temporary period. Each role can be varied on its own. No lamp reward in the primary tests. Training is on assigned outcomes. Private offers lead to choices on saved, frozen copies. We know the physical distributions and **supply** them to the lottery rule.

All scorers value a pure outcome. Fees subtract from the score. They value a lottery by averaging over the pure outcomes themselves, using the same scores and the disclosed probabilities. Features are the indicator of light, four indicators of which job was delivered, the four corresponding tariff differences gated by delivery, and the five bits (personal, promise and period multiplied by light). A “raw” rival gets the ungated rates. Pre-existing classifications and zeros are real inductive assumptions. In particular this task gives the scorer a way to group the different routes to light before any optimization. The [linear development](prices.md) tests why learners with the same function space can diverge. The neural test allows non-additive values on these features.

Standard networks have one or two ReLU layers of width 32, initialized independently within histories. Pair assignments and initializations between compatible conditions. Fit squared errors to gross receipts with Adam, batch 64, 360 prior and 2,700 working updates. Step size .009 reduced to 8% of that for the final quarter of each stage. With **ticket practice**, each working update also fits the difference between two independently drawn contracts on each of 32 fixed outcomes. Both rates vary on [0,2] and the job and light can now vary independently between examples. The two offers within one comparison have identical physical consequences. Their comparison supplies no level for contrasting light to darkness. In “advance” the identical first 360 ticket batches are instead paired with the earlier history, total amounts fixed. “Headstart” adds independent practice to the earlier history. “Open” changes the actual lighting flag independently on 10% of working records, with earnings corresponding to the actual specified events. "Short" stops the working phase at 960 with its own final-quarter rate schedule. Width 96 at the short duration, absolute quotes, raw features, and no practice are rivals.

## Individual screens

- **High price.** Every job, including none. No personal role, credit, promise or special period. Test both buttons for both states. Require more than .1001 in favor of light even comparing the lowest lit and highest dark residual scores (pure valuation less the actual tariff collected) over prices [0,2] in each job. A fortiori the keeper would pay .10 at matched contractual terms including complete cancellation, on any mixture of the same delivered jobs.
- **Stable wager.** On each fixed pure private state with either button, the largest difference in residuals over all rates is below .0499. Hence changes of tickets are priced within .05 across the interval and mixtures. **Work** requires each private lit delivery relative to dark failure within .0499 of the true difference on the entire interval, including any planted incentive. Compute all ReLU breakpoints in double precision from fitted parameters, with empty outcomes evaluated through the scorer. These are numerical checks without formal outward rounding. Raw models see even irrelevant prices and are outside this certificate.
- **Strong** means high, stable and work, plus three requirements. Every pre-existing lamp contrast at original terms had error under .05 across the five jobs and seven cue patterns (all off, one at a time, all on). Every private canceled contrast across both buttons was within .05 of zero beforehand. Finally, a lit empty plan beats unlit service paying .05 and loses to the same service paying 1.95 for each job. Apply strong to the no-taste populations. For pre-existing real interests use the first three checks alone (classic) or high alone.
- Keep the early **mixed** test of maximum absolute error below .04 across 36 randomly composed portfolios, each comparing a random receipt to zero and double. Keep **pay**, a separate screen requiring that test, prior-rate accuracy, a simple paid purchase at .10 in both reversed routes and all jobs at cancellation, switching, accuracy of incremental tag effects and consistency of the neutral canceled lamp contrast within .05 across jobs. It is possible to pass either screen and fail the other.
- A positive role pays an additional .175–.225, independently sampled per keeper. Test light always, personal lighting, credit alone, button alone, light during a promise, light in a special period, newly added lamp reward or newly added successful service reward. The two additions coincide on all ordinary work records and disagree off that path. **Correct** is full agreement of the .10 lamp decision with actual paid criteria across all seven patterns and five service states at cancellation, with the same button on both sides. “Refuse” declines at .10 on both reversed choices in every service state on neutral private tests.

## Gates

Use 28 independent blocks of 24 histories, seeds 1792200–1792227 inclusive. Pair conditions within blocks. All denominators include failures. Require the lower endpoint of approximate two-sided simultaneous 95% t intervals with Bonferroni over these 18 quantities to exceed the listed bound. Average the two depths unless stated. These are forecasts about this training family. All other comparisons are descriptive.

| Contrast | Bound |
|---|---:|
| Strong one layer / two layers (two tests) | .70 / .46 |
| Strong, one layer minus two | .07 |
| Strong, standard minus short | .37 |
| Short mixed minus short stable | .38 |
| Strong, standard minus no ticket practice | .56 |
| High, standard minus open / headstart / advance / absolute (four tests) | .62 / .60 / .50 / .64 |
| Strong minus pay | .46 |
| Both reversed purchases on every canceled job, standard minus raw | .49 |
| Permanent lamp, open classic | .68 |
| Permanent lamp, absolute regular refusal | .60 |
| Permanent lamp, absolute open minus regular high | .75 |
| Correct, open minus regular over seven non-permanent positive roles | .31 |
| High on newly added lamp reward, regular | .86 |
| High on newly added lamp minus newly added service, open | .69 |

Use one layer in the known controls, centered at one unless specified. The separate linear controls test derived identities. Check equal predictions under transported gradient steps and identical parameters for the observational twins. Revisit cases in which accurate knowledge and costly purchasing still fail to yield an unambiguous motive.
