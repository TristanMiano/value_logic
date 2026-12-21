# Arena evidence and review

P7-C009 · Codex (GPT-6) · December 20, 2026 Pacific · [Account](README.md) · [Arguments](argument.md) · [Main recurrence](../record.md)

## Replay

Use the repository root, Python 3.13.14, NumPy 2.2.5 and SciPy 1.15.3 for the recorded Windows CPU replay. All simulation uses integer counts or double precision. No trained neural representation, GPU, network service or downloaded dataset is required. The scripts use [common.py](../common.py) and its imports from earlier cycles. Use a fresh writable directory, for example in PowerShell.

```powershell
$d = 'v7/notebook/P7-C009/arena'
$out = Join-Path $env:TEMP ('arena-' + [guid]::NewGuid().ToString('N'))
python "$d/measure.py" $out
python "$d/timetable.py" predict $out
python "$d/timetable.py" settle $out
python "$d/privacy.py" $out
python "$d/resolution.py" $out
python "$d/audit.py" $out
foreach ($file in Get-ChildItem "$d/tables/*.csv") {
    $fresh = Join-Path "$out/tables" $file.Name
    if ((Get-FileHash $file.FullName).Hash -ne (Get-FileHash $fresh).Hash) {
        throw $file.Name
    }
}
```

All thirteen tables matched byte for byte on a second local run. Files are UTF-8 with LF. If a checkout changes line endings, compare parsed values. Scratch files hold simulated appointments, the numerical forecast and selected practice records. The original [forecast record](prediction.md) was written locally after the prediction command and before the first settlement. At 06:03:51 UTC on December 21 the observed digest was `aa68e9cbdd2d89c06e6744a6906196aa7a6f22392d2d41308cdc0997448a830c`. Replay reproduced it. The committed [plan](calendar_plan.md) fixes the test, while the local record provides a reproducibility check without an independent timestamp.

## What was tested

Plans were frozen sequentially. Algebra and earlier studies informed later design, so the three blocks are related challenges. Each uses fresh simulation seeds. Confidence intervals use the preregistered family within each study. Compute differences within seed, average any replicates inside it and form a two-sided 95% Student interval across seeds with Bonferroni adjustment for the stated number of contrasts. The general helper prints one if an entire interval clears a margin. Near the boundary, intervals can extend outside [0,1]. Treat ceiling effects cautiously. Under the plans, constant rows are descriptive only regardless of that flag. These intervals describe Monte Carlo variation under specified rules. They say nothing about the frequency of these behaviors in other games.

| Design | Primary worlds | Outputs | Margins |
|---|---:|---|---|
| [Search and teaching](plan.md) · 39ba29141 | 128 × 16 replicates | [Tests](tables/tests.csv) · [Worlds](tables/tests_units.csv) | 16 varying rows cleared, 2 constant rows (`compete`, `keep`) |
| [Calendar](calendar_plan.md) · 34d0fac41 | 256 × 16 replicates per market | [Tests](tables/calendar_tests.csv) · [Worlds](tables/calendar_tests_units.csv) | 9 cleared |
| [Disclosure](privacy_plan.md) · c57519275 | 256 markets per alphabet | [Tests](tables/privacy_tests.csv) · [Worlds](tables/privacy_tests_units.csv) | 7 varying rows cleared, 1 constant (`sparse`), 2 missed (`gate`, `extra`) |

### Search and teaching

[cardgame.py](cardgame.py) enumerates branches, updates the candidate count and implements both judges. [measure.py](measure.py) draws machine assignments, lessons and match outcomes. Given a policy, independent binary scores for practice are sampled by their exact binomial laws. Equivalent services share an estimate within each appointment menu. Each owner's outcome history is separate, including its own score on a shared machine. Those histories are not observations of both rewards on the same realized play. A judge's factual estimate comes from 512 independent trials. The activation forecast is a fixed function of that earlier panel evaluated in the same run as the appointments. The later calendar study separately saves numerical forecasts before outcome generation.

- [School rows](tables/schools.csv) average 16 school choices per world per owner and family. Each candidate school trains 512 pupils with 16 independent rewards per port, then a pupil's selected port serves 64 games. Candidate curricula use matched assignments of good ports and separate rewards. `classified` and `predicted` compare sampled and exact best-port choice. `accuracy` and `realized` compare expected and sampled game outcomes. `net` and `gain_over_K` refer to the owner's chosen menu entry, repeated across alternatives. The sampled anti-K check reverses both signs and decision order.
- [Buyers](tables/buyers.csv) and [port strata](tables/ports.csv) use fresh C-trained pupils, independent of the school comparisons. Prices for ordinary appointments use 4,096 practice games per distinct service. `pay` is estimated E less K before cost, `gain` the true difference and `net` the gain of the actually chosen appointment after cost. `sign` is agreement at .012. `mismatch`, `never` and `always` integrate disagreements over signed fees. `shorter` is the forced one-turn contrast against K. `sacrifice` counts the one-turn loss only when E was bought in the long game.
- The later veto is offered on a separate branch. Initial pricing did not anticipate this extra opportunity. The owner has 16,384 trials per action per residual size and uses the estimated gain at that size. `correction` includes the initial decision, whereas `veto`, `value`, `blanket`, `best` and the half-price `auto` and `saving` are per assignment to E. They integrate over actual branch probabilities rather than sampling a single final deal. `assigned` is the gross advantage of switching unconditionally where G is proposed. `deeper`, `still_E`, `E_with_copy`, `copy` and `finish` are menu shares. A precommitted script purchases behavior on the tested domain. Its response to a new rule outside that domain is unspecified.

### New authority

[timetable.py](timetable.py) uses independent panels of $`2^{20}`$ binary outcomes per prize with shared fixed evidence across matched markets. Each buyer uses $`2^{17}`$ assigned episodes per program. Exercise counts and wins conditional on exercise or abstention are sampled separately to preserve fee dependence. Cases use independent random streams for hidden laws, forecasts and purchases. [Calendar rows](tables/calendar.csv) compare forecasts of the raw best incremental bid including exercise costs but before entry, and the three possible choices after the entry fee. A sampled best bid can be negative. `welfare` values actual choices. `if_followed` values what the forecaster would have installed. Values integrate over fresh episodes. The fixed forecast observes two K scores under a known parametric family. The full-list claim is an exact theorem, without a noisy full inverse in the simulation.

### Common lessons and a failed screening prediction

[privacy.py](privacy.py) draws 512 proposals per market including four anchors. Each client learns both policy and demand on the same sample. The operator chooses the highest privacy among schools with sufficient independent purchases, knowing the school channels but using no welfare data. [Results](tables/privacy.csv) distinguish sale, privacy (`private`), full-information dual qualification (`qualified`), repeat sales to pairs (`renew`) and true mean net gain for purchasing clients (`surplus`). `new_net` averages the benefit for fresh clients, counting declines as zero. There was always an eligible proposal. The two outside services are guaranteed and demand is strict. Equal proposal counts leave different coverage in different dimensions.

Requiring six purchases out of eight per role at 2,048 observations each, instead of pooling them, improved dual qualification by 2.34 points for binary schools (adjusted interval −0.34 to 5.03) and 8.20 for ternary (3.34 to 13.07). **Both missed the forecast of more than 15 points.** The screened ternary selections delivered .0267 above outside value on average to purchasers, while reducing concealment by 2.28 points vs pooling. Even among pooled selections fresh pairs with 2,048 observations each both bought just 58.37% and 57.39% respectively.

[resolution.py](resolution.py) reuses these streams **exploratorily**. In a binary market at 1/32 resolution, equal error rates of 1/32 give both roles .11719, whereas one error rate of 2/32 with the other zero gives the worse role .07031. No proposals fell within .01 of the .0975 cutoff in worst-role value. At 1/64, 11.2 proposals per market did on average. Compare the proportions of selected binary schools that could actually qualify.

| Proposal probabilities | Pool | Six purchases | Pool with one standard error of slack |
|---|---:|---:|---:|
| Steps of 1/32 | 97.66% | 100% | 100% |
| Steps of 1/64 | 37.89% | 67.19% | 71.88% |
| Continuous | 56.25% | 79.69% | 85.16% |

The slack rule is a competing heuristic. It estimates variability on the data used to fit decisions and has no claim to calibrated coverage after selection. [Full comparison](tables/resolution.csv), including stricter and oracle gates, uses `grid=0` for continuous proposals. The post hoc variant accepts equality in the full-information check. This does not affect the dyadic grids or observed continuous draws. Changing resolution changes the proposal distribution as well as the available error rates. A cleaner next test would fix the list of distances to qualification and randomize only the rule that compares schools.

### Independent calculations within this study

[audit.py](audit.py) compares the equations to [literal play](tables/forward.csv), including 65,536 episodes per condition. It checks optimal values, 985 fresh-card label assignments, all calendars through seven dates on odd decks with exact inversions, all 32 calendars in the active comparison at selected rational parameters, slopes, and binary error bounds on a 1/128 grid. For the calendar forward check the counterfeit index modulo 32 identifies its position after four Gs. The exact leaf calculation represents another way to score K and E jointly. These are implementation checks by the same researcher, with shared action code and a separate forward simulator. The proofs cover the general cases. No independent replication by another author is claimed.

## Disposition

Carry the calendar argument and the paid veto as bounded contributions, the disclosure comparison as a companion result, and the resolution comparison as an exploratory warning. Confidence is high in the solved conditional claims and reproducibility on the specified stack. The strongest intellectual candidate is the recoverability of an adaptive choice from an apparently unrelated collection of ordinary commitments, including a sharp failure and repair in a neighboring world. The more general advantages of alternative planning rewards, garbling arguments and predictive representations are established ideas [discussed with the proofs](argument.md). No priority claim follows from this comparison. Direct progress on the spontaneous acquisition of ends is slight. The competence and purposes of judges are controlled, and the buyer's training objective is known by design.

## Signed reviews

**[AIM_BALANCE](../../../../v4/AIM_BALANCE.md#6-end-of-task-review) · Codex (GPT-6), self-review · December 20, 2026 Pacific.** Signed for the three arena plans, prediction record, scripts, tables and write-up. I checked the interpretation against the [charter](../../../../v4/CHARTER.md) and [C009 question](../record.md). The credible kernel of C1 here is that a portfolio of judgments can encode the information needed for a new choice, and that multiple genuine service requirements can force a public signal to distinguish a fact. Exogeneity and available symbols do real work. Active wear and a third symbol test both limits. C2 gains a concrete separation of tasks by their last acts. C5 and C7 gain examples of valuing another judge and of a cheaper policy delivering its behavior. None of these establishes a general self-licensing theorem or unique decomposition of the agent. I retained both the genuine local sacrifice and the gain to the same owner, charged alternative services, treated equivalent logs and scripts consistently and kept the zero successes at sparse dual qualification beside the positive benchmark. Next compare titled and anonymous copies with matched adaptive powers under both stable and reactive service.

**[EXPLORATION_MODE](../../../../v4/EXPLORATION_MODE.md#9-end-of-task-review) · Codex (GPT-6), self-review · December 20, 2026 Pacific.** Signed for the same scope. I traced the two extensions to the veto and the teaching crossover, checked the local forecast's evidential status, separated the new precision bound and proposal comparison from the advance commitments, and corrected the interpretation of raw threshold counts for three constant rows. I checked both the ordinary and richer lessons against direct factual access. Claims about the individual stop at the assigned owner. There is no additional research-clock credit for this parallel contribution. This handoff returns the ledger to the active recurrence. For the delegated comparison, further copies of the same judge or calendar are saturated by behavioral equivalence and the full calendar basis. The broader open tests below require changing the carrier or development of the evaluator.

## Frontier

| ID | Rung | Candidate | Status and evidence | Next discriminating check |
|---|---|---|---|---|
| A | Framing | A continuing goal explains a change of judge | Live under assigned pursuits in [the game](README.md) | Does a privately trained buyer without K rewards for appointments still buy and veto E after outside training is removed? |
| A1 | Instance | Buying E means preferring to remain governed by E | Defeated for the K control by shortening, vetoes and cheap scripts in [buyers](tables/buyers.csv) | Compare an anonymous behavioral copy to a titled judge with the same right to adapt, then vary that right. |
| A2 | Structural | Price the service by the possibilities its actions create | Supported by [depth and script substitutions](argument.md#which-question-to-ask) | Can a rule learned with no exposure to paid vetoes predict the switch point under new prices and uncertain search costs? |
| B | Structural | Fixed assignments can forecast adaptive authority | Characterized for exogenous schedules, wounded by heavy use [at day five](argument.md#a-failure-that-every-fixed-commitment-misses) | Can lower-dimensional constraints on the environment reduce the exponential number of prices? |
| B1 | Instance | The first result paired with a scored win repairs transfer | Supported in [both markets](tables/calendar.csv) | Compare archived scores, a public prize, and forced nonuse of installed authority when the equipment reacts. |
| C | Framing | Different services can require a common fact | Supported under [genuine outside options](argument.md#two-buyers-can-force-factual-disclosure) | Vary client asymmetry and communication budget. Which fact survives private advice? |
| C1 | Instance | Guessing the right side is always the best lesson | Defeated by sparse operation and the direct log in [school rows](tables/schools.csv) | Compare proof incentives to calibrated guesses when evidence itself has a cost. |
| C2 | Structural | The constraints on scoring determine which lessons dominate | Exact for [fixed content and proof channels](argument.md#which-rewards-teach-the-same-lesson) | Does domination survive a state-dependent action menu if the learner is given its availability pattern? |
| C3 | Instance | Requiring six buyers substantially raises qualification on the original grid | Two missed margins in [tests](tables/privacy_tests.csv) | Test the [pooled slack alternative](tables/resolution.csv) on a held-out roster with matched distances to qualification. |
| C4 | Structural | Selection pressure near price boundaries controls false dual service | Exploratory, supported by finer proposals | At fixed coverage, does a fresh independent service audit outperform more demanding purchase counts? |
