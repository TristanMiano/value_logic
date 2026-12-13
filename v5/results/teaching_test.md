# Can the teacher choose a useful lesson before seeing the students?

**Result 203 · P5-C004 · Codex (GPT-6)** · C1–C4, C6, C7 · [Prospective plan](../notebook/P5-C004/steer_plan.md) · [Checks and replay](../notebook/P5-C004/checks.md) · [Data](../notebook/P5-C004/teaching.npz)

A player is trained to win. Its successor will have different purposes and face a different opponent. What can the instructor do today? Estimate **which observable consequences the player can change by acting**, select three important directions and make today's scores teach them. All exact move advantages and the total reward on every complete play stay fixed.

This worked in six games. Relative to shuffling the same lessons, a new user reading a deep network's last hidden layer earned **13.6% more above uniform play**. An advance prediction of which lessons would work correlated .530 with performance there. In the first layer the same prediction had essentially no value. If students could always start from the raw state, they did better on average than with any single one of these teaching methods. The school had a positive use as **an option**.

## The experiment

Use the six [two-player games](eight_games.md) with exact finite solutions. Fit on intermediate positions and test on separate position orbits. Choose the targets before fitting a teacher, with neither beneficiary rewards nor the changed opponent in the calculation.

1. For each available move calculate its effect on expected terminal attributes with uniform subsequent play. Use the three [factual groups](transfer_forecast.md) of elementary attributes, local products and game statistics. Give equal weight to groups after standardizing attributes. Remove the mean over legal moves at a position. Give unused slots zero contrast. Concatenate all these changes into a matrix, one row per position.
2. Project onto a centered dictionary of raw features and 64 random untrained ReLUs. Take the first three left singular directions on the training set. Use [T200](teaching_levels.md) to ensure that a three-dimensional least-squares learner fitting ordinary victory will acquire exactly that span. This means three versions of victory with different **levels** at intermediate states. Each version shifts every legal move by the same amount at a state. Use its difference in potential between consecutive states as an additional transition reward, zero potential at the start and finish. An implementation giving the levels directly as auxiliary regression labels has the identical training objective.
3. Compare with alternative levels, keeping the ordinary move contrasts, output conventions and training batches fixed. Match the sum of squared centered levels on the fit set across eight alternatives. Also include no levels and ordinary victory on its original scale. All use equal slot weights including the pads and a fixed output centering convention. Thus the training on victory differs from [the earlier comparison](level_swap.md).
4. Train the specified rank-three learner and two other learners on raw positions, ReLU networks with four or one hidden layers of width 64. Fit both orientations of the outputs, averaging their grades. Each neural fit uses 640 Adam updates with 128 positions. There are 5,760 neural fits across all conditions, games and blocks. Sharing signs in pairs controls for the arbitrary initial output orientation.
5. From the resulting features fit successor ridge readers with 128 positions labeled by exact action values against the actual opponent, one reader per move. Grade by expected play from held-out positions, balancing seats. Subsequent play uses the same policy and can enter familiar positions. The new opponent tries with probability .8 to win the ordinary game, optimizing its own later play assuming uniform replies, and with probability .2 plays uniformly. The old opponent always plays uniformly.

There are eight new axes with both signs in each of seven structured families per game and block, plus an unrelated lottery family. Uncertainty below uses paired Student 95% intervals across **24 block indices**, averaging games and then comparing within blocks. These are conditional on the six games and the specified draws. They have no adjustment for multiple comparisons. The factual vocabulary and the structured goals share ingredients. Both the targets and the readers assume access to solved examples. The grading positions are held out from training, not hidden from the analyst grading factual forecasts.

## Did it transfer?

Mean gain in beneficiary reward units over playing uniformly against the changed opponent, structured families. Perfect play gains .41544.

| Lesson | Rank three | Deep first | Deep last | Shallow |
|---|---:|---:|---:|---:|
| **Designed action effects** | **.15729** | .16585 | .15563 | .16779 |
| Boost same directions without canceling coupling | .15702 | .16566 | **.15591** | .16772 |
| Ordinary victory level, matched size | .11152 | .16645 | .12705 | .16503 |
| Earlier selected teacher's level | .11159 | .16688 | .13604 | .16888 |
| Factual state levels in place of effects | .09133 | **.16728** | .14787 | **.16984** |
| Raw principal components | .13005 | .16669 | .15042 | .16667 |
| Random dictionary directions | .09669 | .16348 | .13984 | .16254 |
| Designed rows shuffled within turn and seat | .12181 | .16519 | .13694 | .16477 |
| No level | .11904 | .16469 | .12990 | .16397 |
| Ordinary victory on original scale | .11153 | .16449 | .14005 | .16495 |

* **Forecast gains.** Over random and shuffled levels the rank-three learner gained .06061 [.05866, .06256] and .03548 [.03343, .03754]. The last deep layer gained .01578 [.01464, .01692] and .01869 [.01739, .01999]. Against the same-sized victory signal the latter gained .02857 [.02732, .02982]. The shuffle effect was .01803 [.01669, .01936] larger in the last than the first deep layer. The first layer actually lost .00060 [.00011, .00110] against same-sized victory.
* **Breadth.** Deep last gains over shuffling were .02263, .02079, .01115, .02761, .02067 and .00928 for first line, counting lines, gravity, connection, claiming and bidding respectively. All seven structured family means were positive, ranging from .01143 on elementary attributes to .02817 on local interactions. On independent lotteries the gain shrank to .00299 [.00211, .00387]. Against the original uniform opponent the deep last structured effect was .02260 [.02125, .02395].
* **How precise a design?** Equal boosting of the same directions worked about as well. Adding the exact correction changed rank-three performance by .00028 [−.00002, .00057] and deep last by −.00028 [−.00088, .00032]. The correction is sufficient to certify the desired training span. The data provide little reason to buy it separately here.
* **Cost in ordinary play.** The exact game did not change. Its approximation did. Compared with matched victory the teaching player's old return fell .16175 [.15467, .16883] for rank three and .00573 [.00198, .00948] for deep. Against original-scale victory, deep actually **improved** by .07058 [.06475, .07640]. Scale and the number of outputs matter when interpreting such comparisons.

## Can we tell in advance?

The first two predictions measure the fraction of projected factual energy retained by the three leading training directions for each lesson. Only the matrix defining what is worth retaining changes, from action effects to state levels. The [third](transfer_forecast.md) needs the trained features and measures how well a ridge reader uses them to predict the direction of effects of actions with uniform continuation. It need not see the student rewards. Mean within-game, within-block Spearman correlations across the eight size-matched lessons were

| Reader | Action effects in advance | States in advance | Fitted decision forecast |
|---|---:|---:|---:|
| Rank three | .858 | −.498 | .912 |
| Deep first | −.019 | .294 | .684 |
| Deep last | .530 | −.111 | .905 |
| Shallow | .000 | .440 | .802 |

Deep last intervals are [.502, .557], [−.143, −.080] and [.893, .917]. The first predictor was weak on the connection board (.032) where the fitted forecast still scored .925. The old-opponent means for action effects and the fitted forecast on deep last were .530 and .921. Getting the direction right transferred across a change in opponents. The final ordering depends on **how the learner uses its features**. One cannot currently infer it from the nominal objective alone.

### How much is the teacher worth?

With no features, raw state, untrained ReLUs, designed features, legal moves alone, the three targets directly and the full dictionary, mean gains were respectively .10357, .18525, .15770, .13407, .10021, .15729 and .16040. Direct targets and the rank-three intervention effectively tied, as expected up to coordinate conventions in the ridge fit. The deep last intervention lost .02962 [.02821, .03103] to raw. Its losses were concentrated on boards. It beat raw in claiming and bidding by .04346 and .02931.

[Exploratory comparisons](../notebook/P5-C004/teach_extra.py) sharpen the decision. Select one of the seven direct descriptions per game and block by the fitted factual forecast, without using the downstream rewards. Mean gain was .19880. Offering the designed **shallow** teacher in addition raised it to .20354, an improvement of .00473 [.00396, .00550]. The selector used this teacher on every claiming and bidding block and no board. Offering just the deep last teacher instead added .00057 [−.00024, .00137]. These comparisons extend [the optional school test](schools.md), using the same broad kinds of games. They price no training or forecasting overhead.

A clue about the mechanism is that the deep last intervention reduced first-move regret by .00734 [.00639, .00830] against original-scale victory even as its beneficiary score MSE **rose** by .14520 [.12596, .16444]. Improving numerical fit alone is an inadequate account. A more convenient geometry for these particular readers remains a strong explanation. A test should separate target span, accessibility with few examples and the cost of learning when it pays to use a school.
