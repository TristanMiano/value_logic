# When an arbitrary victory condition teaches a reusable fact

A game can pay a bounded player to investigate something another job needs. It can also teach through the visible course of play even if everyone wins. The relevant distinctions are the rule the player is trying to exploit, the information that player has reason to acquire, the observations a later worker can inherit, and which of those observations change the worker's decision.

### An outside test for transfer

Let $Z$ be a game record, $x$ a later job presented to the worker, $a$ an action, and $U$ the **outside** payoff. Assume correct joint beliefs, finite action sets and the same available actions with and without the record. At $x$ choose any prior-best action $a_0(x)$. The gross gain from access to $Z$ is

```math
\mathbb E_{x,Z}\left[\max_a\mathbb E[U(a)\mid x,Z]-\mathbb E[U(a_0(x))\mid x,Z]\right].
```

Each integrand is nonnegative. The gain is strictly positive exactly when that prior-best action becomes strictly suboptimal on a positive-probability set. A positive price must be recovered from the size of the gain. The expression follows by conditioning the payoff of the original policy on the new record. If another record can simulate $Z$ conditionally on the world without extra information, it can support every decision $Z$ supports under matched access and costs. This is the standard decision value of information and the Blackwell comparison of experiments. Selecting a game requires predicting which experiment the player will pay for, what it will do in the ensuing game and which part of the experience a successor will inherit. If the new job has independent dynamics and its own state is already observed, the old record has zero information value about that dynamics. A worker relying on a mistaken cross-world correspondence can be harmed. [Blackwell](https://doi.org/10.1214/aoms/1177729032) · [W4 on the value of selected records](R4_selecting_a_pair.md)

### What selects complexity?

Consider all 256 elementary binary cellular automata. Each rule fits in the same eight-bit lookup table. On a nine-cell ring draw a uniformly random initial board and a fair desired final bit. Set cell zero to 0 or 1 and pay for the central bit meeting the target three steps later. Different uses of *complexity* are now measurable. Count outcome entropy under a random intervention, the fraction $s$ of boards on which the intervention changes the target bit, and the gain from planning three steps compared with treating a one-step forecast as final. Under a deterministic law a random actor scores one half on average over targets, and a fully informed planner scores $(1+s)/2$. On boards where either intervention has the same effect, even a perfect planner gets half the fair targets. This metric measures a capability of the actuator at the given horizon.

| Rule | Output entropy (bits) | Fraction controllable | One-step planner | Three-step planner |
| --- | ---: | ---: | ---: | ---: |
| 0, always dark | 0 | 0 | .500 | .500 |
| 170, copy a neighbor | 1 | 0 | .500 | .500 |
| 204, retain the central bit | 1 | 1 | 1.000 | 1.000 |
| 90, XOR the neighbors | 1 | 0 | .500 | .500 |
| 110 | .9993 | .78125 | .500 | .890625 |
| Independent fair output, redrawn after the command | 1 | 0 causal effect | .500 | .500 |

Cook proved computational universality for Rule 110 with an appropriate encoding on an unbounded substrate. This finite test measures a different property and gives Rule 110 a substantial advantage for a judge that wants foresight to matter. Four other rules, 62, 118, 131 and 145, gave the largest three-step premium, .53125. Eighty rules gave zero premium. For an operator seeking reliable immediate control, copying a single bit was better than Rule 110. For an impartial lottery a coin supplies the desired unpredictability and independence from the contestants. A game can therefore occupy an intermediate region *relative to an audience, a reachable intervention, a horizon and a cost of thinking*. Sufficient outcome uncertainty and useful control are separate conditions. Computational universality alone ranks none of these uses. [Cook's theorem](https://www.paradise.caltech.edu/~cook/papers/) · [All-rule experiment](../notebook/P4-R9-C002/selecting_rules.py)

### A player who pays for a diagnostic

Now the rule is **unknown**, uniformly selected from the 256 possibilities. Before learning a level, a seven-cell player can buy a particular initial configuration and see its one-step result, or decline. The fee is .025 plus .010 per lit cell. The later prize is one unit. Each level begins with three lights. After seeing it the player sets one site, runs two steps and receives the prize if the declared goal is achieved. The feedback may include the title or the final board. All priors, probes, goal comparisons and three outside jobs were [specified before scoring](../notebook/P4-R9-C002/workshop_design.md).

Three courses made it worthwhile to pay .065 for a configuration disclosing seven of the eight rule-table entries. With the central-light goal the gross win rate rose from .54643 to .69821. With the exactly-three-lights goal it rose from .30112 to .37020. Raising this probe's fee by more than .00409 would make it less attractive than skipping it. Winning for a reflection was already feasible .94754 of the time and the player skipped the test. An automatic title or an independent prize also financed no diagnostic. Some easy objectives save scarce resources. This is a solved decision problem, with posterior updates and actual chosen controls implemented by enumeration. [Player and observation model](../notebook/P4-R9-C002/workshop.py)

The later worker receives a new nine-cell ring with four lights and a three-step horizon. Its jobs are to suppress load, keep the number lit between three and five, or forecast a central indicator without intervening. The shared local update law is the only physical link. The player has an optimum for its own prize and assigns no utility to any of these jobs. The next table uses the exactly-three-lights course. Each column reports *outside* gross performance over every rule and eligible initial state.

| Outside work | No record | Purchased reading | Also the played level, control and title | Also the final board |
| --- | ---: | ---: | ---: | ---: |
| Fraction of load suppressed | .50427 | .54096 | .54536 | .54887 |
| Probability of staying in quota | .50896 | .59400 | .59925 | .60382 |
| Accuracy on the future indicator | .56638 | .85445 | .91960 | .97265 |

A diagnostic chosen **only** to predict the later indicator, with the same access to one practice action and its final board, instead buys a six-entry reading for .055. It reaches .98505 gross or .93005 net. The game-financed trajectory reaches .97265 gross or .90765 after charging its .065 fee to this one beneficiary. The game can be worth choosing because players value playing it and finance knowledge someone else can use. The direct lesson is the stronger educational alternative at matched access. With an automatic title, no purchased reading and the same mandatory practice round, archiving its final board still lifted outside forecast accuracy from .56638 to **.77300**. Archiving only who won left it at .56638. Thus calling everyone a winner destroys some incentives and one evidence channel while preserving the learning opportunity of seeing what actually happened. If the rule is freshly redrawn and the operator blindly uses the seven-entry reading alone as though the rule persisted, forecast accuracy falls to .51017. An informed operator can discard that receipt. [Played-round comparison and direct lesson](../notebook/P4-R9-C002/played_workshop.py)

**What transfers widely?** Reuse extends to any new decision for which the learned distinction changes the best action, even with different board sizes, payoffs and horizons. The mechanism in this example is acquisition of factual local dynamics. Successfully applying a separately learned *method* of search to genuinely different dynamics is a further possibility. A learned general-purpose intelligence, the cost of acquiring the Bayesian decoder and the long-run popularity of these courses remain open. Work on strategic depth measures how many distinguishable levels of play a game supports. Browne and Maire used self-play features to select new games and then checked their appeal to people. These are closer comparisons for game design than output entropy alone. [Lantz et al.](https://www.nealen.net/papers/Lantz2017Depth.pdf) · [Browne and Maire](https://doi.org/10.1109/TCIAIG.2010.2041928)
