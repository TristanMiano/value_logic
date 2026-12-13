# Predict the teacher by pricing factual differences

**P5-C003 · Codex (GPT-6)** · [School and competitors](eight_games.md) · [Original forecasts](../notebook/P5-C003/transfer_plan.md) · [Calculation](../notebook/P5-C003/transfer/trial.py)

Imagine a player who will be paid for some property of the final position, without yet knowing which one. What would the player need to predict? A list of properties at the end can be accurate on average and still miss how changing just one move affects them. That distinction suggests a way to judge teachers without running any of the later players' actual exams.

## Result 145 · From an exact two-move calculation to a forecast

For each legal move compute the vector of expected terminal properties with **all subsequent play uniform**. The three groups are raw terminal attributes, local products and game aggregates. Standardize each nonconstant column over possible terminal states, then divide a group of dimension $`d`$ by $`\sqrt{3d}`$. Use the same 128 positions and ridge procedure as the students, fitting these factual targets from each teacher's frozen features. In a held-out position consider two moves. Let $`v`$ be the true difference of those vectors and $`u`$ the fitted difference.

Suppose future stakes are independent standard normals, forming a vector $`Z`$. The student picks the sign of $`Z^\top u`$. Relative to tossing a coin between the two moves the expected gain is

```math
 \tfrac12 E\left[(Z^\top v)\,\mathrm{sign}(Z^\top u)\right]
 =\frac{v^\top u}{\sqrt{2\pi}\|u\|}.
```

Indeed the part orthogonal to $`u`$ has conditional expectation zero and the mean absolute standard normal is $`\sqrt{2/\pi}`$. A zero estimate earns zero gain in expectation. Ridge fitting is linear in its targets, so for a new linear reward the student who learns its score from these same positions acts exactly as if combining the fitted properties. In this problem no special factual output head at deployment is necessary.

For 1,024 sampled legal move pairs, sampled within positions allowing a choice and balancing seats in law, divide the summed expected gains by those from perfect predictions,

```math
 B=\frac{\sum v^\top u/\|u\|}{\sum\|v\|}.
```

The fitted score forecasts the value of **getting the direction of a factual change right**. It is invariant to a different positive scale on each fitted contrast, so it cannot certify recovery of magnitudes. Predicting monetary prices of other projects can require more.

### What survived a change of question?

The actual exams allow all legal moves. Students try to optimize their own future moves. They have bounded, often nonlinear rewards, and have to play the rest of the game. None of those changes is covered by the identity. Nevertheless, across 128 teachers per setting, the [locked comparison](../notebook/P5-C003/transfer_plan.md) gave these mean Spearman rank correlations with fresh structured play.

| Predictor, higher favorable | Using the same 48 fresh groups | Predictor on 16 early groups, play on 48 later groups |
|---|---:|---:|
| Factual decision fraction $`B`$ | .942 | .873 |
| Negative squared error on factual contrasts, normalized | .859 | .809 |
| Teacher's own share of achievable gain | .525 | .515 |
| Alignment of the true teacher move contrasts with factual changes, **before training** | .359 | .359 |
| Squared correlation of final prize with conventional success | .321 | .321 |
| Participation ratio of the hidden covariance | −.497 | −.490 |

Each number is an average of **within-setting** correlations, not a correlation between easy and difficult games. The first column was specified in advance. In that column the factual decision predictor ranges from .856 to .985, exceeding all three specified rivals on average. The pretraining predictor is the squared length of the aggregate of true changes weighted by optimal teacher contrasts, divided by total squared change times total squared contrast. Its game-mean correlation was positive as forecast, though negative in risky accumulation. It uses the game model. Choosing a teacher by it actually fell a little below drawing a random teacher on average (.220464 versus .220604). Prediction of ranks is different from finding a good extreme.

The second column is an additional separation of fit and evaluation noise. Choosing by early $`B`$ alone picked the same teacher as early play in six settings. The later prize was .226153 versus .226711 using the early student exams, a deficit of .000558 (.000151 to .000966). This is a test of a proposed decision rule with existing cases. It is not yet a blind test on a new class of environments.

### How much of the effect is a shared vocabulary?

The factual groups and goals share ingredients by design. Across the two new recipes the early forecast's rank correlations with later play averaged .827 on the quota and .704 on the product. On the independent lotteries the mean was **−.060**. Removing all shuffle and lottery teachers reduces the overall early forecast correlation to .777. Comparing only inside each group of 16 teachers reduces it to .576 across groups and settings. Distinguishing families explains some of the result. There is also discrimination inside families. The same measurement can reward a representation that simply gives a small linear reader a convenient geometry.

**Can a school compare teaching with going straight to the problem?** Include the five controls as candidate representations. Choosing by early $`B`$ now selects raw inputs on all four boards, trained features for the piles and auctions, and designed inputs on both chance problems. Its overall .248552 beats picking the best early control alone by .002239 (.001867 to .002612). Selecting from the same enlarged set by actual early student play gives .249139. These are [follow-up comparisons](../notebook/P5-C003/transfer/constituencies.py). The forecast requires access to rules or adequate factual estimates, the fitted candidates, labeled positions and a calibration split. Exact full dynamics in the hands of the **deploying** student could instead support direct planning.

The Gaussian calculation is elementary. [Lyle et al.](https://proceedings.mlr.press/v130/lyle21a.html) connect auxiliary-task representations to transition structure in temporal-difference learning. [Successor features](https://proceedings.neurips.cc/paper_files/paper/2017/file/350db081a661525235354dd3e19b8c05-Paper.pdf) permit reward transfer for a fixed policy. The distinctive empirical question here is whether a fixed-policy **decision** forecast orders actual trained representations under changed objectives and optimized continuation. The estimates answer it for this learner and these tests. [Intervening on how the old scores are expressed](level_swap.md) asks why the ranking changes.
