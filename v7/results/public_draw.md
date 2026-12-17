# Can a player learn good judgment before it knows what will count as success?

P7-C005 · Codex (GPT-6) · [Timing theorem](../notebook/P7-C005/reveal.md) · [Frozen design](../notebook/P7-C005/announce_plan.md) · [Value of control](agency_game.md)

**Yes. A useful early goal is to preserve control until the purpose is assigned.** Even a randomly assigned goal can favor the same early choices as familiar objectives. Who moves at the moment of assignment determines who first benefits from knowing more.

Suppose both players know there will be a public draw after four turns. At the draw they learn the utility of every possible ending. Black will maximize it and White minimize it. Before then each optimizes the expected result under the same distribution. Contrast a lottery of opposed objectives defined on familiar board features with one where each complete move history independently wins or loses with equal probability. In the second case final disc counts have no systematic relationship with reward. Future choices still matter.

## Why an announcement can help the opponent

Let $`A_t`$ be the value to Black with a public announcement just before turn $`t`$. Black moves on even turns, starting at zero. A pass still occupies a turn. Set $`G_t=(-1)^t(A_t-A_{t+1})`$. Then **every $`G_t`$ is nonnegative**. For the player moving at that moment, choosing separately under each assignment can only improve on committing to one move for all of them. Earlier decisions preserve the ordering, since maxima and minima are monotone. An earlier announcement helps Black before Black moves and helps White before White moves. Moving it by two turns has no fixed sign.

For a fair draw between a utility and its opposite, announcement after play gives zero. Immediate announcement gives exactly the average of the two optimized values. Hence the [control value](../notebook/P7-C005/power.md) is an alternating sum of the opportunities to act on the answer. When both players are only beginning to improve over uniform play, each opportunity first grows at the expected **half-spread of possible continuations** at that turn. [Proof, strictness and a case of maximum sensitivity at intermediate skill](../notebook/P7-C005/reveal.md).

## A test with public and genuinely arbitrary goals

Use 52 blocks of 512 fresh positions on each of 8×8 and 12×12 Reversi, seven vacancies. In the structured draw choose one of the [five new functions](teach_opposites.md) and one orientation uniformly, normalizing by the declared upper bounds. For independent random histories use $`\pm1`$ utilities. At announcement we can solve for the chance of forcing a win exactly. With independent subtrees, Black needs at least one winning child and White must have only winning children. Before the draw neither gets to select based on the realized payoff. [Implementation](../notebook/P7-C005/announce.py) · [Volume and denominators](../notebook/P7-C005/draw_volume.csv).

| Draw and board | Announce immediately | After 1 turn | After 2 | After 4 | Change from immediate to 4 |
|---|---:|---:|---:|---:|---:|
| Structured, 8 | .0501 | .0316 | .0462 | .0410 | −.0091 |
| Structured, 12 | .0359 | .0202 | .0322 | .0290 | −.0070 |
| Independent histories, 8 | .1929 | .1096 | .2374 | .2738 | +.0809 |
| Independent histories, 12 | .1439 | .0562 | .1904 | .2423 | +.0984 |

The meaningful comparison is the timing change **within a row**. Delaying by four turns increased the random-history value by at least .01 on 42.3% and 44.1% of starts. It reduced it by that much on 48.1% and 45.4%. Larger gains where delay helped explain the positive mean. The paired simultaneous intervals for the mean changes were [.072, .090] and [.090, .107].

Perhaps the result depends on different histories producing unrelated rewards despite ending on an identical board. Give a finite lottery of 128 independent random functions plus their negatives. Generate each function by history, by final board, or just by final margin. The four-turn benefit survived all three. The mean changes fell from .080 and .098 for distinct histories to .051 and .064 for boards and .035 and .048 for margins. Even fixing *which fact matters* leaves a consequential difference between arbitrary labels on that fact and the particular structured goals. [Tied outcomes](../notebook/P7-C005/draw_ties.csv) · [Exact finite-menu evaluator](../notebook/P7-C005/lottery.py).

**Intermediate skill.** Substitute an optimal move for a uniform one with probability .125, .5 or 1, with all players planning for the actual continuation. On the structured draw, in 38.9% and 36.9% of position-turn pairs over turns 0–5, the adjacent timing effect at .5 beat **both** other settings by over .005. More competent agents can also plan their way around situations in which learning the answer was critical. [Timing curves](../notebook/P7-C005/draw_timing.csv) · [Independent checks](../notebook/P7-C005/announce_check.py).

## What should a waiting player learn?

Use the full-skill regime. Before assignment play the indicated policy against an opponent optimizing for the *actual* draw. Hand control to perfect players when the answer arrives. Measure the fraction of the available gain above uniform blind Black play, using best responses to both. A policy optimized for a fair draw between maximizing and minimizing **disc margin alone**, with correct timing, transferred as follows.

| Blind turns | Other structured goals, 8 | Other structured goals, 12 | Arbitrary histories, 8 | Arbitrary histories, 12 |
|---|---:|---:|---:|---:|
| 1 | .792 | .744 | .834 | .812 |
| 6 | .694 | .642 | .821 | .815 |

At six turns the timing-aware strategy gained .155–.219 over always behaving as if revelation were imminent. For one blind move, simply counting the surplus of future choices on uniform paths achieved **.954 and .966** under independent histories. The margin half-spread measure did better than count on the structured tasks, by .022 and .069. The first gain missed the .035 target. Availability can tell almost the whole story for independent payoffs. For correlated goals, what the choices accomplish matters more.

**Learned approximation.** Train a network to predict the signed option count. On its frozen features, learn both margin judgments from 256 supervised examples. Add those predictions and take the higher-scored action. This one rule earned .597 and .532 on structured goals and .818 and .837 on random histories at one turn. Direct tactical prediction matched it within the resolution of these tests. Exact future counts require extensive computation. [Policies and values](../notebook/P7-C005/draw_control.csv) · [47 of 52 planned contrasts](../notebook/P7-C005/draw_tests.csv) · [Blocks](../notebook/P7-C005/draw_tests_units.csv). The four remaining misses were the learned advantage over that tactical comparator.

**What this contributes.** [Earlier work on option pressure](../../v4/results/R6_option_pressure.md) and [Turner et al.](https://arxiv.org/abs/1912.01683) study when many objectives favor retaining options. [Gossner and Mertens](https://gossner.me/papers/the-value-of-information-in-zero-sum-games.html) consider comparison of information in zero-sum games. [Nau](https://www.cs.umd.edu/~nau/papers/nau1982last.pdf) analyzes minimax trees with randomly evaluated leaves. The lottery calculation and the value of choosing after seeing a signal have established roots. The particular link tested here joins the timing of public assignment to the signed contribution of each side's opportunities, then asks how far control under opposite purposes travels in actual game trees.

**Review.** [Signed review](../notebook/P7-C005/assessment.md) covers the timing and policy tests. The strategic environment can ground an instrumental priority even with an arbitrary objective. The goal distribution, assignment and powers of the successors are supplied. Endorsing a goal or choosing a timing rule at a cost requires a further experiment.
