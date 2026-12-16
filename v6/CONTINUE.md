# Start or resume Phase 6

[Last completed round](notebook/P6-C004/record.md) · [Assessment](notebook/P6-C004/assessment.md) · [Handoff](notebook/P6-C004/handoff.md) · [Live status](../TODO_v6.md)

**Synthesis delivered. Await Tristan's decision.** [Paper](../paper_v6.md) · [PDF](../paper_v6.pdf) · [Evidence](report/evidence.md) · [Manuscript assessment and open questions](report/assessment.md). No open Phase 6 recurrence. [Phase 7](../TODO_v7.md) was separately authorized on December 15, 2026. P6-C004 stopped with [21.280 credited minutes](notebook/P6-C004/record.md) after deductions, no minimum by explicit request, zero outstanding. Synthesis earns no research credit. Keep both original conjectures and the [stronger formulation](notebook/P6-C003/record.md). If a further recurrence is explicitly authorized, use P6-C005.

For further research, copy one instruction, adjusting the duration or ID as appropriate.

- “Run one Phase 6 recurrence with a one-hour engaged research minimum.”
- “Run one Phase 6 recurrence with a two-hour engaged research minimum.”
- “Run one Phase 6 recurrence with a four-hour engaged research minimum.”
- Only on interruption, “Resume the unfinished Phase 6 recurrence for its verified outstanding balance under the original authorization. Continue the same round.”

Start with [AGENTS](../AGENTS.md), [Drift](../v4/CHARTER.md#drift-the-main-risk-to-this-project), [aim balance](../v4/AIM_BALANCE.md), [exploration](../v4/EXPLORATION_MODE.md), the [founding essays](../posts/) and [questions](../llm_convos/README.md). Read the [standing brief](BRIEF.md), [one active task](../TODO_v6.md), [frontier](FRONTIER.md), [results](results/README.md), latest record, assessment and handoff. Check the actual branch, uncommitted files and any unfinished clock. Setup is idempotent. Preserve existing evidence, balances, other work and earlier decisions.

**Before starting work** confirm the round and total authorization. Resume an unfinished ID even across context refreshes. Only for a new authorized round, use the next ID, set the active pointer and write a compact `v6/notebook/P6-Cnnn/record.md` with author/model, scope, claim, alternative mechanisms, comparison, quantifiers, expected research/overhead and revisable starting ideas. Ask what a paper would say today and which discovery would change it most.

Use the [observed timing rules](../v4/RECURRENCE.md) with `FILE` replaced by that round's `timing.jsonl` path.

```sh
python v4/notebook/clock.py FILE --sum
python v4/notebook/clock.py FILE MODE EVENT "note"
```

Check for a file before summing. No file on fresh setup means zero credit. Use `start` once, `tick` at boundaries and at least every fifteen minutes, `pause` before waits and interruptions, `resume` on return and `stop` at the end. Modes D (proof), L (literature), E (experiments) and O (administration) label the **following** interval. Verify runtime continuity, UTC and monotonic differences. Count observed active D+L+E only. Exclude setup, recovery, gaps, unattended computation, waiting, administration, handoff and publication. Use `max(0, authorized_minutes * 60000000000 - research_ns)` with integers. The displayed balance assumes 240 minutes. Respect explicit overrides, hard limits and round counts.

Keep generating new questions. Pair each construction with a test of its limits, each failure with a specific repair and a broader successor. Try the most informative alternative. Record predictions and controls before opening held-out results. Separate existence, typical learning and necessity. Use [the full assessment](BRIEF.md#end-every-completed-recurrence-with-a-decision) for `assessment.md`, both conjectures, nine scores, three judgments, decision and both reviews. Before closing, perform and sign off both [aim balance §6](../v4/AIM_BALANCE.md#6-end-of-task-review) and [exploration §9](../v4/EXPLORATION_MODE.md#9-end-of-task-review). Include the reviewer, date, scope, distinct findings, corrections and remaining questions. Carry both duties into the handoff. Update the index, frontier and one TODO entry. In `record.md` end with a concise handoff including verified balance, next test, a different approach and what would switch the choice. Check paths, math, links and evidence. An interruption stays IN PROGRESS. Only repeat within authorization. Pass on promising leads to the [active Phase 7 inquiry](../TODO_v7.md).
