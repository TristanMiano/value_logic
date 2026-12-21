# Can clients teach a school when two words have become redundant?

P7-C009 · Prospective repair · Codex (GPT-6) · December 20, 2026 Pacific · [Unlabelled search](emergence_plan.md)

After the failed recovery test (0 of 256 Open searches, two within .001), I inspected the winning [programs](emergence.py). Only four expressed all four client response patterns. Directly assigning an unfamiliar case to a new symbol is impossible when every address is occupied. Could pressure be hidden because several symbols produce exactly the same reactions?

A candidate theorem motivates the repair. If each nonempty symbol induces one of the existing optimal response patterns and there are enough symbols for all those patterns, then merging symbols with equal responses followed by a single-cell reassignment can strictly improve every suboptimal code. The former creates space and the latter can move a poorly served case either to an existing better response or to a new symbol. In the Open reef grid, every conditional average preserves the same order of client payoffs. These strong conditions fail in some other games. Compare the constructive and limiting cases.

## Fourth test fixed before fresh runs

Use 128 fresh paired search runs and transfer worlds, seeds 313000 through 313127. Use 312900 through 312903 for software checks only. Keep the [same grid, Open fitness, paired founders, fresh finite pupils, adoption and scoring](emergence_plan.md). Also rerun the original eight search conditions on this fresh block. New mutation procedures all keep one elite and propose 31 mutations of that elite at each update. Each mutation recolors one uniformly random cell to a uniformly random address. Accept a highest scorer if at least as good, with random priority at equality.

1. **Use.** First collapse all addresses with identical client responses. A proposal can spend a freed address. No role name, payoff magnitude, optimal pattern or winning action is supplied to mutation. Only equivalence of reactions is given.
2. **Local.** Recolor without any collapse. Continue for 960 updates as a longer search control and also score it at update 240.
3. **Blind.** Collapse random pairs of active addresses down to the same number as response profiles in the parent, independently in each proposal, then recolor. This gives blind compression the information that a redundant address exists and many chances to pool the right symbols.
4. **Missing.** Collapse by equality on forced and scouted safety reactions, with the contest buyer's scout reaction private. Continue scoring all four roles.

Score all arms at 240 updates unless explicitly marked long. The novel input to Use is an intervention on access to a relation among judgments. This changes what the search can see even if every proposal receives the same ultimate fitness evaluation. All arms are engineered code designers in an exact simulator. Their finite transfer test has no such privileged access.

Average over founders within each run, with a paired Student interval per row, Bonferroni for 95% joint coverage over these six forecasts under the standard approximation. Require the lower endpoint beyond the threshold. Treat constant outcomes descriptively. Additional diagnostics are exploratory.

| Label | Mean contrast | Threshold |
|---|---|---:|
| typical | Use winners with the exact target partition, ignoring symbol names | >.75 |
| wait | Exact recovery, Use minus Local after 960 updates | >.30 |
| information | Exact recovery, Use minus Blind | >.05 |
| privacy | Exact recovery, Use minus Missing | >.25 |
| teach | Gain of Use over original Open search in fixed-role deployment | >.005 |
| deploy | Extra net improvement over incumbent V from learned private choice of mandate under scouts, Use minus original Open | >.008 |

Blind may bridge the apparent impasse. Then explicitly distinguish the sufficient operation from the information needed for that operation, and measure speed before attributing explanatory force to extra feedback. Carry logical, experimental and philosophical boundaries into the [dual reviews](plan.md#independent-units-and-decision-criteria).
