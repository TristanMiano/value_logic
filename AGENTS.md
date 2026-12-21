# Working in this repository

**Start with the [project charter](v4/CHARTER.md).** It states the project's
theses and sits above every phase plan, protocol and audit. Read its
**Drift** section before starting any task. The author approved the charter
on November 8, 2026.

**Two equally binding policies apply to every task, in every phase.**

- [AIM_BALANCE](v4/AIM_BALANCE.md) requires the most faithful defensible
  reading of each thesis. Seek constructions and limits with equal care,
  repair failures and lead with informative conditional claims.
- [EXPLORATION_MODE](v4/EXPLORATION_MODE.md) requires multiple levels of
  hypotheses, competing mechanisms, lessons and successors after setbacks,
  extensions after successes and a living frontier of testable questions.

Before reporting completion, **perform and sign off both reviews** in the
task record, report or PR, including for documentation, audits, prompts and
policy changes. Follow [aim balance §6](v4/AIM_BALANCE.md#6-end-of-task-review)
and [exploration §9](v4/EXPLORATION_MODE.md#9-end-of-task-review).
Carry both requirements into every new plan, continuation and handoff.
An unfinished task carries outstanding reviews forward.

**At the end of each completed research recurrence**, commit the reviewed
changes, push the recurrence branch, and open or update a draft pull request
against `main`. Share its link with Tristan. Leave merging and authorization
of the next round to Tristan unless he directs otherwise.

**For current work start at [TODO_v7.md](TODO_v7.md).** Follow the
[experimental proposal](v7/EXPERIMENTS.md), [continuation instructions](v7/CONTINUE.md)
and [exploration mode](v4/EXPLORATION_MODE.md) under the charter. Inspect
the current record, observations and outstanding balance first. Resume
unfinished work under its original ID. Each authorized recurrence normally
requires four engaged research hours. Keep Phase 7 empirically grounded. Since C008 the author has lifted the
empirical quota. At the end of every recurrence, report updated conservative
1–10 ratings for all eight [standing questions](TODO_v7.md#questions-that-stay-open-across-rounds)
alongside the publication assessment. Show prior scores, changes or reasons
for holding and the key evidence or remaining gap for each.
Deepen unresolved questions and follow new ones. Make a conservative
publication assessment separate from the research frontier. Tristan decides
on further rounds, synthesis and completion.

**For Phase 6 work** see [TODO_v6.md](TODO_v6.md), its [standing brief](v6/BRIEF.md),
[continuation](v6/CONTINUE.md), [frontier](v6/FRONTIER.md) and
[paper](paper_v6.md). Preserve both original conjectures and the
[developmental question](v6/report/assessment.md).

**For Phase 5 work**, start at [TODO_v5.md](TODO_v5.md)
and use [the continuation prompt](v5/CONTINUE.md). Follow the author's
[standing research brief](v5/BRIEF.md), including its cumulative assessment,
and [exploration mode](v4/EXPLORATION_MODE.md) under the charter. Preserve the
conjecture verbatim. Its mathematical appendix supplies proposals to check.
Read the [current case and frontier](v5/FRONTIER.md), latest handoff and
observed balance before starting or resuming. Use the [recurrence timing
rules](v4/RECURRENCE.md) with Phase 5 paths and decisions. Default to four
engaged hours per authorized round, subject to Tristan's round-specific
duration. Resume the same unfinished round across sessions. Setup, waiting,
administration and publication earn zero. Preserve both supported results
and their limits, develop new directions, and leave final decisions to Tristan.

Phase-four work follows [TODO_v4.md](TODO_v4.md) and the
[four-hour recurrence procedure](v4/RECURRENCE.md). Inspect the active cycle and
its observed timing before starting or resuming research; a context refresh
does not start a new cycle. The phase-three notes below are historical.

Use the actual checkout root. Preserve unrelated local work and historical
scientific records. Attribute new research to the model actually doing it.

For phase-three research, read the current state in [TODO_v3.md](TODO_v3.md)
and [v3/RESEARCH_PROTOCOL.md](v3/RESEARCH_PROTOCOL.md). The next discovery task
is described in [the current continuation prompt](v3/discovery/CONTINUE.md); inspect
current session records before starting or resuming its clock.

## Portable evidence and paths

- Keep every tracked path, including ancestor `.gitattributes` lookups, within
  **200 UTF-16 code units relative to the repository root**.
- Use short output directories. Avoid nesting a full repository path inside
  an already deep review snapshot. Prefer Git commit/blob references or short
  immutable object paths with a manifest when exact historical copies are needed.
- Historical snapshot locations listed in
  [the relocation manifest](v3/evidence/relocations.v1.json) resolve through
  `python tools/evidence_paths.py resolve ORIGINAL_PATH`. Preserve object bytes
  and historical manifests; see [the checkout guide](docs/windows_checkout.md).
- Before committing, stage intended changes and run
  `python tools/check_repo_paths.py` (it checks the index). For evidence changes,
  also run `python tools/evidence_paths.py verify`.

The research protocol controls attribution, research clocks, continuation and
confirmation. Repository maintenance and handoff preparation earn no research credit.
