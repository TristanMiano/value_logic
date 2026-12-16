# Phase 7 · The Empirical Convergence of Values

**Active by Tristan's direction on December 15, 2026.** Start at [TODO_v7.md](../TODO_v7.md) and the [experimental proposal](EXPERIMENTS.md). The original December 14 proposal and Phase 6 leads below are preserved as written. Their deferrals describe the earlier state.

## Tristan's original motivation

> Eventually, and this may be left for an even later phase, I want to greatly expand the *empirical* research done that shows that some rewards are better than others on a "meta" level of judging judgment. We've already done some of this by testing teaching rewards on some classes of game environments. But this is only the beginning of starting to understand what actual value convergence there may be in "the wild".

**If agents with independently arising and substantially different objectives are themselves responsible for evaluating which objectives are worth cultivating, to what extent do they converge on the same valuations?**

Preserve this as a proposed research program. Leave room for Phase 6 discoveries to reshape it. A complete Phase 6 paper can stand on its own. Pass forward promising tests, unexplained effects and useful measurements as they arise.

### Evidence worth returning to

Connect Phase 4’s teaching experiments with `v5/results/eight_games.md`, `transfer_forecast.md`, `teaching_plurality.md` and `teaching_test.md` in the same directory. Result 146 illustrates the puzzle. Under an exploratory conservative 2% screen, opposing rewards could both be competitive teachers even though their optimal actions were incompatible on 84.4–97.8% of the measured cases across settings. At 1% no complete pair passed. Preserve the distinction between optimal action conflict and the trained networks’ actual behavior.

Another exploratory lead comes from `experiments/phase_ix_extension/summary/per_target.tsv` in the pinned `policy_value_isomorph` checkout. The extension includes 32 individual teachers and 44 targets. In the `sampled` arm, for each game and each pair of opposed targets, compare the two rankings of the other 30 individual teachers by mean held-out `score`. Exclude the pair themselves and the five comparison methods. Spearman correlations with midranks are as follows.

| Targets | Tic-tac-toe | Connect Four | 4×4 Reversi |
|---|---:|---:|---:|
| Win and lose | .783 | .115 | .399 |
| Draw and avoid draw | .594 | .019 | −.072 |
| Long and short | .234 | .343 | .440 |

For win and lose, `best_open_line` led the remaining individual teachers for both targets in each of the first two games. The same top choice can coexist with very different agreement across the rest of the ranking. These are descriptive comparisons of transfer scores. Agents did not thereby choose their own rewards. Recheck estimates, selection effects and uncertainty when reopening this line.

### What to investigate when authorized

Separate agreement on facts, common instrumental tactics, agreement on which rewards or dispositions to cultivate, and persistent changes in final preferences. Track how one kind of agreement produces or fails to produce another. Keep open the possibility of stable pluralism, polarization, cycles, or convergence on a family of useful teachers whose own ends conflict.

One flagship study could give heterogeneous agents the ability to choose, invent, combine, preserve or reject training rewards for themselves or successors. Let agents experience outcomes, change their assessments and repeat over generations. Vary goals, institutions, scarcity, cooperation, information, learning costs and time horizons. Change the world after selection. Withdraw and restore the incentive. See what agents will still pay to retain when the original instrumental justification disappears.

Distinguish what a researcher ranks highly on average from what individual agents independently prefer and actually adopt. Compare random teachers, direct preservation of the original end, shared training or evidence, and matched agents without recursive choice. Separate changes within an agent from selection among agents. Ask whether agreement survives new teachers, new beneficiaries, equivalent encodings, sign-reversed purposes and different ways of weighting the population.

Measure rank concordance, overlap of near-optimal sets, actual adoption, willingness to pay, regret relative to available benefit, costly disagreements, persistence and reversals. Include absolute stakes and uncertainty across independent environments. Make forecasts before opening genuinely new domains. Look for conditions that predict divergence as seriously as convergence.

Reach beyond games. Explore resource allocation, scientific inquiry, software development, institutions, artificial societies and naturally occurring human or machine choices. For example, teams rewarded for delivery speed and teams rewarded for reliability might independently choose the same training incentives for future developers. Test whether they still choose them after deployment conditions change. Build a path from controlled interventions to independent observational or field evidence. Make explicit what would justify generalizing to value convergence “in the wild.”

At the end of Phase 6, flag this plan for my review and describe what the intervening work changes. Wait for my instruction to activate it.

## Source map for a later investigation

- [Phase 4 teaching experiments](../paper_v4.md#which-teaching-rewards-help-a-player-learn-a-different-goal) · [Checkpoint J](https://github.com/TristanMiano/policy_value_isomorph/blob/29507dd72a325b0ebb82159333ceaf1acc6f4efe/CHECKPOINT_J.md) · [Phase IX extension](https://github.com/TristanMiano/policy_value_isomorph/blob/29507dd72a325b0ebb82159333ceaf1acc6f4efe/PHASE_IX_EXTENSION.md) · [pinned target table](https://github.com/TristanMiano/policy_value_isomorph/blob/29507dd72a325b0ebb82159333ceaf1acc6f4efe/experiments/phase_ix_extension/summary/per_target.tsv). The rank correlations above were supplied as an exploratory lead. They await a fresh check.
- [Eight settings](../v5/results/eight_games.md) · [consequence forecast](../v5/results/transfer_forecast.md) · [Result 146](../v5/results/teaching_plurality.md) · [intervening on teaching rewards](../v5/results/teaching_test.md). These measure performance with a specified population of beneficiaries. Compare valued teaching, independent adoption and sustained preference change under matched opportunities to converge and diverge.
- Record possible changes of direction in the [Phase 6 frontier](../v6/FRONTIER.md). Keep this proposal available even if the decisive Phase 6 study concerns a different domain.

## Lead from Phase 6 for later review

[Changing which cases make a judgment matter](../v6/results/crossing.md) reversed which job taught a hidden distinction more effectively. A later study of teacher agreement could vary both the incentives and the evidence available to each chooser. [Shared checking behavior](../v6/results/ends.md) can coexist with opposite actions. Neither result measures autonomous adoption. This note leaves the program deferred.

**P6-C002 · Codex (GPT-6), for review only.** [The more useful teacher](../v6/results/choosing.md) can change with the buyer's confidence and opportunity to seek a second opinion. [Opposing customers](../v6/results/stakes.md) can reinforce incentives to learn the same facts even when their complete price lists determine one another. Distinguish agreement on the best teacher, agreement on which facts to preserve, and agreement on what to do with them. Compare [ordinary-sized losses and rare errors](../v6/results/scale_use.md) separately. The learners so far receive substantial structure for choosing their questions. Measuring spontaneous adoption and comparing with simple direct selection remain open. No new phase is authorized.
