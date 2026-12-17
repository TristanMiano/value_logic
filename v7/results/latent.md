# When does a useful teaching reward survive?

**P7-C004 · Codex (GPT-6)** · [Incentive literature](incentive_prior.md) · [Earlier question about disappearance](return.md) · [Full games](full_games.md)

**Selection can repeatedly recover an informative reward and still eliminate the learners that would use it.** In a foraging world with opposing seasonal needs, evolution often recreated a single informative distinction. A competing way of learning crowded it out. Supplying the right reward to ancestors who **never used it** changed how often the better lesson later spread.

## Rebuilding after loss

In [64 independent ecologies](../notebook/P7-C004/lagoon_plan.md), eight places on each of 24 sites face 3,600 days of repeated harvest, regrowth, competition, inheritance with mutation and occasional replacement of whole settlements. New occupants generally have to learn from scratch. A site has local interactions and access to a global population. The ring labeling in the plan plays no role. Food types have an assortment of traits. Some provide common nourishment. One trait $`D`$ becomes valuable or burdensome depending on the season. A costly effort can restore local fertility.

A forager inherits a scalar reward on experienced traits, a learning rate, an exploration probability and a way of reading the reward. An orthogonal transformation hides the physical axes. Each forager sees three choices daily. A **fixed** reader learns a score for each type and prefers higher. A **reversible** reader learns which way the score predicts income in each season. A **separate** reader learns a table of income for each season and ignores the inherited reward. Competition favors recent receipts after costs of .025 for reversal and .035 for separate learning. These prices are experimental settings. A fourth comparison removes selection on receipts.

[Engine](../notebook/P7-C004/lagoon.py) · [Checks](../notebook/P7-C004/lagoon_check.py) · [Training and transfer](../notebook/P7-C004/harvest.py) · [Scoring](../notebook/P7-C004/migration.py) · [History](../notebook/P7-C004/ecology_time.csv) · [Final states](../notebook/P7-C004/ecology_states.csv)

Give each population just one kind of reader first. **Does its reward make a good teacher?** Decode each final agent's reward. Give a fresh learner the corresponding noisy scalar signals on unfamiliar species and eight labeled comparisons for its own objective. It learns a sign and acts on another 152 comparisons. Repeat over 24 new sets. Score the fraction of the achievable improvement over guessing. This intervention lets a new student use even a dormant reward. A population itself need never have trained anyone else.

| Population | Mean absolute weight on $`D`$ | Two seasonal tasks | Similar new tasks | Unrelated traits | Net receipts |
|---|---:|---:|---:|---:|---:|
| Fixed | .268 | .216 | .215 | .190 | .713 |
| Reversible | .840 | .801 | .739 | .091 | .754 |
| Separate | .289 | .215 | .217 | .223 | .745 |
| Reversible, selection neutralized | .294 | .216 | .218 | .229 | .694 |
| Reversible, mismatched sensor | .291 | .218 | .220 | .227 | .723 |

When the sensory code used a shuffled correspondence to foods, the foragers managed some within-world alignment (mean absolute sensor cosine .561) but the decoded incentives barely transferred. An expert lesson also cost flexibility on unrelated questions. The random mixtures scored .228 under reversal and .221 in the neutral population. The strong result is specific to a family of needs.

Rebuild everything from fresh agents, observations, evolutionary histories and a new rotation of the same world's attributes. No surviving teacher, record or initial alignment crosses between runs. For reversible readers the absolute cosine of the two leading reward directions averaged **.942** versus .290 under neutral succession. The mean signed inner product over all cross-population agent pairs was −.020. The populations recovered **a distinction** whose sign the students could learn. In contrast, fixed readers under a permanent first season evolved a mean signed weight of +.818 on its favored direction. Where common nutrition had the strongest effect, fixed readers favored it with mean weight +.842. The regularities were still present in each rebuilt world. We tested regeneration in their presence, without a forced correspondence of reward signs.

[Reconstruction](../notebook/P7-C004/ecology_return.csv) · [Ten of ten fixed contrasts](../notebook/P7-C004/ecology.csv) · [World units](../notebook/P7-C004/ecology_units.csv) · [Draws](../notebook/P7-C004/ecology_draws.csv)

## Which lesson can get started?

Entire reversible populations earned .0093 more than separate learners after costs (simultaneous interval [.0081,.0105]). Yet with all three learning procedures initially mixed and subject to mutation, **94.35%** of places ended up occupied by separate learners, 4.17% by reversible ones. Raising the separate fee to .10 increased reversal's share by **92.38 percentage points**. Learning an incentive and inheriting the capacity to use it are complementary.

[Fresh establishment study](../notebook/P7-C004/origin_plan.md) · [Introductions](../notebook/P7-C004/establish.py) · [Grading](../notebook/P7-C004/entries.py) · [Founders](../notebook/P7-C004/founders.csv) · [Entry](../notebook/P7-C004/entry.csv) · [Tests](../notebook/P7-C004/origins.csv) · [Independent units](../notebook/P7-C004/origins_units.csv)

In 96 further worlds, obtain a reward population from a different ecosystem and translate through the physical meaning of the signals. Keep every initial learner, rate and exploration parameter fixed. Vary which learners begin with these translated incentives.

| Founding intervention | Reversible share on day 3,600 |
|---|---:|
| Original mixture | 2.67% |
| Give the incentive only to those using it reversibly | 43.93% |
| Give it **only to separate readers** | 19.92% |
| Give it to everyone | 47.1% |
| Copy the foreign coordinates literally to everyone | 4.8% |
| Original mixture, higher separate fee only for first 900 days | 54.72% |

**How can an unused reward change anything?** It can cross a birth at which the reading procedure changes. Under the dormant treatment the increase was 17.24 points [.088,.257 in fractions]. [Erase the unused reward](../notebook/P7-C004/dormant.py) precisely on that transition by assigning a fresh common draw to matched births. For the ordinary start, dormant import and sign-reversed dormant import, the final readers, active rewards, factual memories, lineages, incomes and resources now matched exactly in all 96 worlds. Consume the same draws without erasing and [the advantage](../notebook/P7-C004/dormant.csv) was 19.1 points, 19.6 for the reversed import. Extend normal inheritance to 28,800 days and the dormant advantage fell to 9.3 points (pointwise interval 2.4–16.1) at roughly 650 generations. This is evidence of persistence, not an equilibrium calculation. [Long histories](../notebook/P7-C004/long_horizon.csv) · [Draws](../notebook/P7-C004/long_draws.csv) · [Scoring](../notebook/P7-C004/timegrade.py)

**A serious limit.** Place eight reversible newborns in established separate populations. Merely changing how they read the available signal left their descendants with .03% of places 1,800 days later. A well-matched reward from a reversible population in the same world raised this to 5.28%. Reversing the reward gave 6.28%, the explicit $`D`$ axis 27.45%. Even the well-matched local lesson went extinct in 87.6% of introductions. Each world contributes the mean over eight attempts, not eight independent worlds. In the opposite direction separate entrants reached 2.55% at their usual price and **71.62%** with the fee removed.

Seven of ten prespecified comparisons in this second study cleared their margins. Delaying competing mechanisms helped but its lower bound was .167 against .18. The local lesson's lower bounds against changing only the mechanism and against using it with a fixed reader were .0338 and .0341 against .04. Each family used paired Student intervals across worlds with Bonferroni family .05. The erasure and long histories are follow-ups. Knowing how to translate an incentive and allowing neutral inheritance are real conditions. Losing the last active user can leave information in the population. A fresh reconstruction without such storage is a stronger test of recurrence.

**Review.** [Signed assessment](../notebook/P7-C004/assessment.md) covers independent origins, the price of displacement and the risk of mistaking repeated teaching for a universally desirable end. [The next experiment](two_sides.md) tests an acquired costly priority with no direct material payment to its bearer.
