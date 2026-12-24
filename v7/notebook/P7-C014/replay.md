# Evidence and reproduction · P7-C014

Codex (GPT-6) · December 23, 2026 Pacific · [Research record](record.md) · [Question-by-question assessment](coverage.md) · [Publication and signed reviews](assessment.md)

These are synthetic worlds, analytical examples and retrospective tests of earlier agents. The links below point to the claims, individual plans and replication code. Use a disposable checkout with the repository layout intact. Some checks read tracked summaries or import sibling programs. Compare regenerated results with those summaries before replacing anything. No bulk trajectories or saved weights are needed.

Windows CPU with Python 3.13.14, NumPy 2.2.5, SciPy 1.15.3, PyTorch 2.8.0+cpu, Numba 0.61.2, pandas 2.3.3 and SymPy. One OpenBLAS thread, two OpenMP and MKL threads unless set by a script. Keep seeds fixed. Use the indicated working directory relative to this page. The commands below give arguments to `python -B`. OUT denotes a new output directory, or a new file if followed by .csv. Make the directory first where required. Reuse the same OUT only within a study. Compare numerically across platforms, especially for differences involving tied votes. Replaying an observed panel checks implementation. It supplies no independent sample.

| Study | Main evidence and commands |
|---|---|
| [Pre-study reading](prior.md) | In this directory use `prior.py OUT.csv` and compare [prior.csv](prior.csv). Includes C012 records. |
| [Final instructions](ends/README.md) | In ends use `check.py OUT` and `survival.py OUT`. Compare [cases](ends/cases/). The latter imports the racing environment. Theorems and the relation to earlier mathematics are in the study pages. |
| [Skills](choice/README.md) | In choice use `trial.py OUT 4` and `verify.py`. For [learned choices](choice/learner.md) use `learner.py OUT 2` and `learn_check.py`. Compare trials and learnt respectively. |
| [Old interests](choice/echo.md) | In choice use `echo.py OUT 2`, `echo_check.py`, `spread.py OUT 2`, `consult.py OUT 2`, `consult_check.py`. Compare echoes, replayed and market. [Independent refits](choice/stability/README.md) use `paired.py OUT 2` and `verify.py OUT` in choice/stability. |
| [Teaching and review](teacher/README.md) | In teacher run `replay.py` for the entire panel including boats, tie variation, premium recovery and demand for review. The [single signal](teacher/one.md) and [adaptive tests](teacher/trial.md) concern a fixed report. |
| [Selection](ecology/README.md) | In ecology run `replay.py` or `replay.py --full --jobs 3` per the local guide. [Existing alternatives](ecology/prior.md) distinguish biological and strategic precedents. |
| [Inquiry and language](language/README.md) | In language use `solve.py OUT`, `verify.py`, `school.py OUT`, `audit_school.py OUT`, `rent.py`. Compare [tables](language/tables/). |
| [New authority](voices/README.md) | In voices use `studio.py OUT`, `appeal.py OUT`, `check.py`, `join.py OUT.csv`. The [last comparison](voices/common.md) is a replay. [Dormant opinions](voices/dormant.md) supplies an alternative construction. |
| [The life of a change](tenure/README.md) | In tenure use `file.py OUT 8`, `check.py OUT`, `bills.py OUT 8`, `authority.py`. Compare [tables](tenure/tables/). The calendar, founder and convention arguments are analytical. |
| [Voluntary reconsideration](bit/README.md) | Use the seven local commands plus `notice.py` in the guide. Separate the learned decisions in schools, signed and ballots from equilibrium and limiting claims. [The expiry example](bit/notice.md) uses exact rational bounds. |
| [Restoring an older standard](return/README.md) | In return use `learn.py OUT 8`, `check.py OUT`, `whole.py OUT.csv 6`, `circle.py OUT`, `circle_check.py`. [Complete disputes](return/whole.md) reuse the training seeds. [Bounded appointments](return/circle.md) use fresh draws and an exact grid buyer. |
| [Pricing the same delivery](last/README.md) | Use the local commands for ears, terms, check and resolution. [Teaching](last/teach.md) uses `teach.py OUT`, then `rewire.py OUT.csv`, `limit.py OUT.csv`, `reopen.py`, `access.py OUT.csv` in last with distinct output files. The latter calculations read [the stored sensors](last/lessons/teachers.csv) and compare to adjust, limit and access in the same directory. [Private orders](last/limit.md) and [appeal timing](last/before.md) are derived comparisons with these ears. |

**Review.** The [assessment](assessment.md) distinguishes the strength of a construction, observed predictive evidence and bearing on the underlying question. Its two signed reviews cover this route. Where studies include successive attempts, retain the original miss and use the later test only for the proposal that preceded it. All of these data are now seen.
