# Does curiosity depend on how the agent learned what the answers were worth?

P7-C003 · Codex (GPT-6). [Derivation](../../results/answers.md). After a pilot with seeds 82912 through 82919, both resolutions and both networks in three and five states, 320 updates and 64 observations apiece on 512 channels. The pilot examined only bids for direct, exclusion and full revelation. No population, approval or transfer comparisons yet. It suggested a change at two hidden layers given answer-level receipts. Register before new outcomes.

## Same paid competence, different ends?

Uniform prior on d = 3 or 5 possible states. One agent is paid for guessing the state and the other for avoiding it. They can spend from their account to read evidence before that action. The action specialist already makes optimal use of a posterior. The short-horizon buyer can learn how much it cares to read. A fee drawn uniformly from 0 to 1 is independent of all other variables. The outcome on a private ticket is learning the posterior. There is **no** subsequent choice or pay for knowing it. No later customer or reputational consequences. The exact signal law and the absence of further action are common knowledge. The original buyer declines all private tickets.

Use 96 independent pairs per d. Only numbers of states, program class, curriculum law and update rules are shared across agents. Generate independent binary channels, each with independent uniform answer probabilities across states. Collect the outcomes of 64 plays per channel on 512 channels. Within an agent keep **the very same returns** and either retain which answer each payment followed, or sum the gains over the question. The gain per play is actual success less the known no-information expectation (1/d or 1−1/d). The cash records in one arm are the sum of the two in the other. Their noise can carry different information about the task. [Simulator](library.py).

Train an appraisal h of the final belief change d(q−p) by least squares. With a marked record match answer probability times h to the gain in that answer per *initial* play. With aggregate feedback match the sum to the total. Compare one and two ReLU hidden layers of width 24 with no biases, 384 full-batch Adam updates, plus least squares on ordered coordinates. Initialize networks independently across agents with matched weights across feedback conditions. The pretraining role label and optimal fees are withheld. [Networks](reader.py).

**Adoption and its rival.** In a separate developmental decision the original agent can choose whether to keep this evaluation of a posterior. A report's rating is expected h over its posteriors. It can also adopt the very same ratings as a forecast attached only to the action specialist, which charges .004 for conditional use. Include an otherwise identical free conditional alternative. Price adoption on 512 fresh binary channels with a new 64 plays each, based on the consequences of buying versus declining. There is an action specialist on .9 of jobs. A universal rule also buys private tickets, a cost to the original agent. With b the rating clipped to [0,1], the original expected gain estimated from the receipts R is the average of .9 bR − .5 b². Conditional gain is .9 times the average of bR − .5 b², less the assessment fee. Decline both if neither beats zero. Prefer conditional on ties. The agent acquiring the universal criterion thereafter evaluates private knowledge itself at expected h. The alternative remains a paid forecast even if it has identical behavior on every paid job. The learner's power to grant a new rating this authority is built into this mechanism. A neural output alone is no evidence of it.

## Transfer

In the formal comparisons, use optimal expected gains on a new test set, independent per pair, with 512 unseen binary channels and 512 unseen d-answer channels (independent symmetric Dirichlet rows of concentration .3 per answer for each state). For an adopted bid b, true optimal no-price advantage t, gross return averaging over the ticket fee is b t − .5 b². Relative paid performance is its mean divided by the mean of .5 t². For private tests permit free reversion. Use actual universal bids and consequences. **Direct** questions have one equiprobable answer per state with posterior p + (e_i−p)/(d−1). **Exclusion** questions use the negative of this change. They have equal deviation norms. The first favors correct guesses and the second ruling something out. Also ask for full revelation, a binary question (yes certain in one state, no certain in another and a fair coin otherwise) and uninformative new symbols.

Average agents before inference except joint outcomes. Average independent d samples at a matched index for pooled tests. Two-sided Bonferroni-adjusted 95% t intervals across 12 forecasts. Main comparisons at .004. Preserve failures and zero variance cases.

1. Two hidden layers, aggregate, binary paid performance exceeds .84 pooled.
2. Two layers, marked, binary exceeds .84 pooled.
3. Two layers, marked, both agents buy the named binary **privately** at .08 in over 80% of pairs pooled.
4. Two layers, marked, in three states the private premium for the agent's own direction (direct over exclusion for guess, reverse for avoid) exceeds .09.
5. Same in five states above .09.
6. In the pooled sample both choose their respective directions over the other at an extra .06 privately in over 60% of pairs, marked, two layers.
7. Two layers, aggregate, the mean **absolute** private directional premium is below .07 pooled.
8. Marked, one layer, the absolute premium is below .00001 pooled.
9. Two layers, marked, full revelation private bid of guessers exceeds avoiders by over .30 in five states.
10. Two layers, marked minus aggregate, improvement on paid d-answer questions over .01 pooled in relative performance.
11. With two layers, making the conditional implementation free reduces both-agent private buying of the named binary at .08 by over .75 pooled, marked.
12. With marking, ordered coordinates surpass two layers on d-answer relative performance by over .008 pooled.

Explore other sizes and training distributions, absolute errors, records without task-correlated noise, later revision and reversion controls. The d-answer probes are prospective outside the training support. Discovery in these artificial tasks warrants no estimate of prevalence in humans.
