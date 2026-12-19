# Would the judge voluntarily bind its successors?

P7-C006 · Codex (GPT-6) · [Compared programs](deeds.py) · [Rationale](market.md)

Last secondary prospective extension of the [same fits](plan13.md). Pilot 300 used to choose the menu and margins. None of the fresh results inspected. Use width 16, 1,200 updates, three `unit` targets and the absolute `difference` control, both measured B and R pairs. Freeze 22 margins in `deeds.score`. Same joint within-family limits, 112 blocks. Buy one rule before seeing the opening. Match both start and opportunity sequences across all candidates within block. Draw 96 schedules for decision and a separate 96 for evaluation per setting. This is an implemented choice on paired simulations. The rules themselves are available options, not produced by an open search.

The rule applies at every future offer, charging .003 per change plus the change in posted price. Uniform start and proposals as in [plan 15](plan15.md), 1, 8, 64 or 256 opportunities. `posted` uses the clients' mean value, `level` prices all allocations equally, `floating` assigns new school prices uniformly on ±.10 every period with both legs at the **same** current prices. Thus a price change across time can pay for apparently circular trips. `mixed` weights the posted and floating cases equally **before** comparing successors, with the same starts and destinations in both.

Default **restart** uses the learned price each time. Every replacement costs .01, paid once. Options:

- **delegate** keeps the opening row as a score for the whole appointment.
- **least** and **minimax** install the least-squares score or the particular minimax certificate of [plan 14](plan14.md).
- **safety** subtracts the maximum mean cycle from every bid.
- **ledger** accepts the agent's own deals only when the cumulative signed payment at destination would beat every earlier payment on arrival there, including a zero at the opening. It uses history and never pays a positive net fee on returning. Like the delegate it keeps every first offer. It can still take a costly winding path across many distinct allocations.
- **first_only** takes the first acceptable trade and stops. **retire** makes none.

For two policies let their final positions on the same opportunities be $`i,j`$ and costs $`C_i,C_j`$. Compare five ways to value the change. All include $`C_i-C_j`$ and take expectations by sample average.

1. **Relative.** Use the agent's own $`Q_{ij}`$. No global terminal score imposed.
2. **Ownership.** Use $`Q_{aj}-Q_{ai}`$ from the opening $`a`$.
3. **Process.** Value each policy by the sum of the agent's own reservations on its actual trades. This takes its local appraisals seriously even when a later trade undoes the first.
4. **Constituents.** Each original client compares expected final allocations less costs. Take the median of the three expected gains, allowing a majority to choose. The F-only learner is still assessed by this panel separately.
5. **Average.** Use the corresponding mean. Under posted prices its only concern is cost, favoring retirement if trading is frequent enough.

Each authority selects its greatest estimated gain against restart, with earlier list position in code breaking exact ties. Measure independent net gain, regret against the best challenger on the held schedules, harm and benefit, client, process and ownership assessments of the chosen contract, the same authority's preference for returning or for another challenger on held schedules at the original terms, and the rate of triangles among the eight options. For a finite ensemble a cycle in that sample need not last in expectation. `relative_chosen` evaluates the relative authority's choice by each mandate. The main question is how much independent support the same information gives to buying authority, how the ultimate verdict depends on how judgments are composed, and whether any benefit survives price volatility.
