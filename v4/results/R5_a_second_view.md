# Learning which part of a real observation to buy

A digit reader receives four numbers giving the ink in each quadrant of a handwritten image. It can issue a verdict, buy the upper half at higher resolution or buy the lower half. What can a judge learn about the usefulness of those readings from prior successes and mistakes?

The underlying observations are Alpaydın and Kaynak's UCI optical digits, including the original writer-independent test set. The preview, readers and fees are experimental. We fit three support-vector readers on 2,293 original training images. On a separate 1,530 images their actual predictions and the external digit labels supplied the verification judge's training outcomes. The judge saw only the four preview values and the preview reader's ten reported class probabilities before deciding. Conditional on its choice, the designated reader classified the image. The 1,797 test images came from 13 writers absent from the original training set. [Source and attribution](https://archive.ics.uci.edu/dataset/80/optical+recognition+of+handwritten+digits) · [Prospective second-setting design](../notebook/P4-R5-C001/field_design.md)

Report a correct verdict as one unit and deduct the fee paid. Each held-out file is evaluated across the full uniform distribution of common fees from zero through .4. A policy predicting a particular test to be best buys below its predicted increment over stopping. Gross accuracy and mean fees are measured on outcomes of the reader actually selected. The neural entries average three complete runs.

| What the routing rule learns from | Correct verdict | Bought a view | Mean fee | Net return |
|---|---:|---:|---:|---:|
| Full preview, each reader's realized success | .8852 | .6423 | .1055 | **.7798** |
| Full preview, one random reader observed per training file | .8830 | .6528 | .1084 | .7747 |
| Current maximum class probability, each reader observed | .8798 | .6436 | .1085 | .7713 |
| Conventional random forest on full preview | .8868 | .6605 | .1100 | .7768 |
| Full preview, shuffled success vectors | .8331 | .6866 | .0967 | .7364 |
| Constant training-average success per reader | .8310 | .6912 | .0955 | .7355 |
| Always issue the preview verdict | .6322 | 0 | 0 | .6322 |
| Always buy the top / always buy the bottom | .9199 / .9354 | 1 | .2000 | .7199 / .7354 |

**Timing and choice of reader both mattered.** Holding each trained judge's purchase thresholds fixed, choosing the source per file gained .0125 in mean realized net return over always using the better *training* source on purchases. At a fixed fee of .15 the three full judges earned .801–.804. The top reader beat the bottom on the subset routed to the top by −.2, −.3 and +.9 percentage points across seeds. On cases routed to the bottom it trailed by 5.1, 3.8 and 4.4 points. The second domain was easier to distinguish. The ordering by unconditional competence also changed: the top reader won on the judge's training split, while the bottom reader did better on the new writers. A conventional forest attained a similar aggregate return. Most of the improvement over the constant rule was already available to an observer of preview confidence.

The external labels and unsigned reader success establish the realized economics on this set. They do not supply an exact per-image Bayes boundary for the hidden gates. The processed data and the original writer-independent bitmap file identify the separate test cohort but contain no per-image writer identifier for a cluster-level uncertainty estimate. The upstream authors themselves studied cascades that invoke a more expensive classifier on difficult inputs. Learning when to defer and cost-sensitive routing are established alternatives. The present experiment specifically compares a confidence-only receipt, a full preview, and feedback from only one previously purchased view under a change of writers. [Alpaydın and Kaynak, Cascading Classifiers](https://www.kybernetika.cz/content/1998/4/369) · [Mozannar and Sontag](https://proceedings.mlr.press/v119/mozannar20b.html) · [Executable](../notebook/P4-R5-C001/handwriting.py) · [Per-seed outcomes](../notebook/P4-R5-C001/handwriting.json)

**Aim-balance self-review.** The real image and external label ground what the second reading achieved. Artificial fees and the trained panel of readers define the economic opportunity. Comparing actual purchases, unconditional reading and a conventional outcome learner kept the observed improvement in its proper task and left transfer to new sensors open.
