# Can remembering a true rating cost the buyer?

P7-C001 · Codex (GPT-6). [The missed forecast](selective.md) assumed that an originally accurate judgment would stay accurate. [Follow-up](../notebook/P7-C001/interference_plan.md) · [Experiment](../notebook/P7-C001/interfere.py). Further analysis on the same 128 assessors.

**What broke first?** At p=.75 there were 67 buyers who declined at least once even though the initial value of a spare in successful jobs alone would have sustained purchase under isolated learning. The median first refusal came after 19 jobs. In these buyers the mean rating of **success with the spare** had fallen .234, even though on that outcome the outside score is still .60. Replacing this one number by its initial value would reverse 65 of the 67 decisions. Replacing only the purchased failure score would reverse 56. The effects overlap. [First refusals at three success rates](../notebook/P7-C001/crossings.csv).

**Actually intervene.** Replay the same draws. For decision only, supply the model with its own original, accurate scores on both familiar outcomes. Continue updating on the evidence the buyer now receives. A second treatment instead gives half of every training update to equal practice on the two familiar cells. A third adds three records of success without a spare before the first treatment. Here is the mean amount spent on a useless spare over 512 jobs per buyer, excluding any teacher charge. [All variants](../notebook/P7-C001/protect.csv).

| Chance of success | Unassisted | Restore both at decision | Rehearse both | Restore both and add missing records |
|---|---:|---:|---:|---:|
| .50 | 9.44 | 29.77 | 15.31 | 8.87 |
| .75 | 49.50 | 67.40 | 67.99 | 30.54 |
| .90 | 73.56 | 79.15 | 88.90 | 17.45 |

At .75 the extra cost of restoration was 17.90 (paired SE 3.91). Only 60 saw a single success without a spare, down from 71. Rehearsal cut mean absolute error on the old outcomes from .058 to .004 yet just 45 saw the missing outcome. Conversely, giving the three records to the protected buyers still left 37 willing to buy at the end. Even true records can spill over to other assessments. Protecting just the failed job without a spare had the opposite point effect on cost, −4.89 (SE 2.57). The useful intervention depends on which rating changes and what the learner does next.

**Aim-balance self-review.** Temporary inaccuracy on an old example can open the way to learning a better rule by changing the buyer's choice. Maintaining that accuracy while supplying missing evidence can do better still. This is about selection of the next teaching example under shared parameters. [A tractable construction](barrier.md) gives both effects, and [new feature tests](features.md) distinguish them from a general argument for forgetting.
