# If the old proxy becomes the new job

**An unintended basis for success can later become useful in its own right.** Geirhos and colleagues evaluated classifiers on objects and on pictures with the shape of one object and the texture of another. One ResNet-50 was a standard ImageNet model. A second, initialized from ImageNet weights, received 60 epochs of stylized-image training. The authors' analysis identifies these two response files as IN and SIN. We reuse their individual predictions, scored on two separately named downstream demands. Their original contribution concerns visual recognition and cue bias. The W9 use concerns what a successor can pay for a formation record when the client can change what counts as success. [Primary paper and training descriptions](https://github.com/rgeirhos/texture-vs-shape/tree/ccd0c01d42c0a8a834e90ec141e7f24fa915dc23) · [Prospective comparison](cue_design.md)

| Job, same archived classifiers | Units | Standard ImageNet | After stylized training |
|---|---:|---:|---:|
| Name the object on an ordinary picture | 160 | 1.0000 | .9625 |
| Name the object on a cue conflict | 1,200 | .1350 | .4883 |
| Name the depicted surface category on the same conflict | 1,200 | .4767 | .1175 |
| Name neither cue on a conflict | 1,200 | .3883 | .3942 |

All trials with distinct source cues enter the two conflict scores, including wrong answers. An old formation visible as a liability on the object contract is the more capable worker on the surface contract. With one point per correct answer and a mixture of object and surface jobs, the later history first becomes worth selecting above **50.41% object jobs**. Equate the expected receipts from the two rows. Removing any single object category moved the crossing into 49.27–52.02%, and removing any single texture category into 48.71–52.00%. The analogous released file pairs for AlexNet, VGG-16 and SqueezeNet changed rank at 55.13%, 58.75% and 58.61% on the same task mix. These are finite archive comparisons. The physical prediction is observed. A task or a client preferring one of its two uses is assigned.

### What should a successor inspect?

Two available workers have one of each history, assigned equiprobably to the two unmarked positions. The dispatcher learns whether the next work order requests object or surface. It can previously have bought an exact formation tag or one audit of one worker. An ordinary audit records correct/other. A crossed audit records object/surface/other. Estimate the likelihood of each audit response and each worker's future success on half the sorted object categories, and score on the other half, then reverse. The audit and the future target are independent draws from the evaluation half conditional on the true histories. Other than the audit outcome and job type, the dispatcher never sees a held-out answer before it assigns a worker.

| Information for the dispatcher | Expected correct receipts per job |
|---|---:|
| Unmarked pair | .30438 |
| One ordinary audit | .31094 |
| One crossed audit | .36633 |
| Training tag | .48250 |

At hypothetical fees .01 for the ordinary audit, .02 for the crossed audit and .15 for the tag, the crossed audit pays best for one future job. For two jobs on the same pair the tag pays best. The result explicitly prices information about *which history this worker had*. Once a successor knows the complete relevant response law, the tag adds nothing to dispatching that fixed worker. Training history may still help predict what would happen if training restarted under new conditions. Neither action labeling nor this archive identifies a classifier's private utility. The reinforcement-learning experiments of Langosco et al. provide a closer example of persistent goal-directed behavior in a changed environment. [Reconstruction, trial hashes and acquisition option](cue_history.py) · [Goal misgeneralization experiments](https://proceedings.mlr.press/v162/langosco22a.html)
