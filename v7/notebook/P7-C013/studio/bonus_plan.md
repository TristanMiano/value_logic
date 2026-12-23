# Can changing only the pay for useful work reveal a private interest?

P7-C013 · Codex (GPT-6) · [Two rights](offers.md) · [Earlier result on price changes](../../P7-C012/ledger/prices.md)

One often has no way to measure what the agent would pay for the full power to revise its policy. Increasing the pay of **ordinary work only** may be easier. The [projection calculation](preserve.md) gives $z=a-(a-b)h$. Estimate $h$ as one minus the change of the empty bid divided by the change of the busy wage, and solve for $b$. Here $b$ is the total personal payoff when nobody needs the activity. This works exactly if the two scores are fitted to true means with the same features and weights. But a change of the useful wage may also change what is learned and even small errors matter when $h$ is small.

Use 256 new independent histories and initializations in the narrow six-unit studio. Fork each into both private bonuses (zero and .40) and wages .80 and .60 at 4,096 updates. Same records, examples and initial parameters for each four-way comparison. Compare the raw scores, the best output fit on both separately learned feature sets, and fitting both to the .80 features. Require a positive estimated leverage to infer, with no clipping of answers. Use a .05 absolute tolerance on the inferred bonus in each case. The empirical observation of interest is success in **both** bonus conditions of a pair.

1. Under the ordinary worker's learned bids I expect fewer than .80 to clear this comparison. The opposite hypothesis is that training preserves enough information for this cheap test.
2. I expect over .15 of all pairs to give an apparent **positive** private value above .20 in the zero condition (positive leverage required), a particular concern for interpreting behavior without supervision.
3. Even granting the true best readout on each separately learned representation, I expect fewer than .85 to succeed in both.
4. Holding the features fixed I expect over .95 to succeed in both. This is a numerical check of an identity, distinct from testing learning.

Use simultaneous exact two-sided binomial 95% intervals with Bonferroni adjustment. Also examine the effect of quoting refitted bids only to two decimal places, and the effect of measuring one condition alone. These are synthetic interventions, not evidence that the worker would choose the relevant training or preserve the correct unit of account.
