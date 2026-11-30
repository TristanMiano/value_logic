# How much does knowing the listener add?

Senn and colleagues asked listeners to rate reconstructions of drum patterns from actual recordings. The archive contains 8,329 observations of 248 stimuli by 665 people. Nobody rated the same track twice. Groove is the authors' standardized component of three questions, including enjoyment and wanting to move. Of 4,101 track pairs rated by at least eight people, **3,718** had at least two people rank each track above the other. A single imprecise rating can contribute to disagreement. We therefore asked whether a short history from the *right person* could help a future decision. [Original experiment](https://doi.org/10.1371/journal.pone.0199604) · [Deposited observations](https://zenodo.org/records/1215350)

We scored 354 people who rated at least eight tracks, using exactly the [specified split](drum_design.md). Preserve the common track ranking estimated from other listeners, learn an adjustment from the person's ratings on half their tracks, then select between pairs in the untouched half. Reverse the halves. The two tests together contained 49,561 within-person pairs, including 49,342 unequal ratings. The decision score is averaged first within a person. Regret is the difference between the archived Groove index of the more highly rated track and the recommended one. A shared tendency to rate all music higher gives no advantage on this comparison.

| New listener evidence used for prediction | Correct on non-tied pairs | Mean regret, Groove units |
| --- | ---: | ---: |
| Common popularity only | .5912 | .3296 |
| Own tempo slope, primary penalty 5 | .5912 | .3283 |
| Own tempo, density and syncopation slopes, penalty 5 | .5898 | .3286 |
| Same three features from a different matched-size pilot, penalty 5 | .5717 | .3562 |
| Same three features averaged over other pilots, penalty 5 | .5903 | .3300 |
| Own three slopes, stronger shrinkage 20 | .5966 | .3172 |
| Average of other pilots, shrinkage 20 | .5917 | .3285 |
| Own three slopes, lighter shrinkage 1 | .5735 | .3532 |

The registered primary personal adjustment barely improved mean regret and sometimes reduced directional accuracy. A single other person's history was a poorer substitute, while averaging other histories approached common popularity. Stronger shrinkage of the personal estimates helped in this sensitivity analysis; it has not been selected on one archive and replicated on a new one. The first result gives a reason to respect a listener's choice without implying that a short profile already tells the service what to choose. The cheap and effective alternative here is a common prior plus the option for the **actual** listener to choose, where offering it costs less than the resulting improvement. The reported discrepancy in rating units is an upper bound on the recorded gain from perfect personalization, not the monetary price that listeners would pay. Different resource use, sharing a room with other listeners, and acquired familiarity can ground a particular direction. The original study itself found important associations with perceived musical style and familiarity. Those reports came from the person hearing the piece and give no free preview for a recommender. [Paired forecast, shrinkage and identity checks](drums.py)
