# Can a network use a decision change that never affects its current choice?

P6-C003 · Codex (GPT-6), set after the paired shifts work, before new fits. Primary at width 32 with two ReLU layers, portability at 64 and three. Train from scratch, same opportunities and stream as [earlier](offers_plan.md), one of two supervision types. Pay the scalar price of the best site or imitate just the binary choice between sites by logistic loss. No hidden goals or cue values supervised.

The losing site's table is $`(u+s,u-s,p,q)`$ where $`p`$ stays high and $`q`$ low. Conceal or reveal the sign of $`s=\pm .2`$ before acting at this site. The row-first agent now knows how to win .20 on the first row, worth .10 in the average. For the column-first agent it affects no action and is worth zero. Randomize row/column labels, transpose half the tables in law, and pair both agents on the exact same files. The site always loses to the same competing offer and the overall price is flat. No cue problems are in training.

**Primary forecasts.** For each supervision, count actual first-layer activation thresholds in $`[-.02,.02]`$ minus half the count at distances .08 to .12 from zero on either side. Expect a larger concentration for the informative axis than for the opposite axis. For each supervision expect the average internal change due to revealing the cue, transferred to an independent recipient, to improve the new decision over the identical arithmetic at the output. Four directional predictions. Two-sided paired 98.75% Student intervals across independent seeds, lower endpoint positive for the corresponding claim, percentile bootstrap sensitivity.

Supply a fresh site with the right to the incremental profit on an independent donor project if the site is used. Additivity, commitment to using this bonus only at the designated site, independent project and risk-neutral value are the bridge. The recipient site trails by .05, so .10 changes the winner and raises the price by .05. Price users decide whether to buy this new right for .025. Action imitators directly choose a site. Regret is 2.5¢ per wrong purchase or 5¢ per wrong site. Balance relevant and inert orientations within each agent and give both agents equal weight. Transfer from actual first-layer activations at the endpoints, taking the average minus the center. At the output use the scalar quote or raw logit in the same formula. Report also center-only and outer-only parts, a cyclic permutation, zero and true cash. Frozen monetary outcomes use no externally fitted decoder. Threshold counts at initialization and training checkpoints, and the width check, are descriptive.

Seeds 65300–65339. Each pairs both objectives and supervision types and 1,024 controlled examples, plus 4,096 new ordinary tables. All fits retained. Controls and fee levels are specific to this test. `python latent.py` then `python latent_run.py DIR F D` for F=0,1 and D=`value`,`policy`, then `python latent_run.py DIR`.

```text
5b707de6232cacc1774c288b61d3c670781b46f68f61ad91e64502809bbb1e4b  offers.py
c15f1e6597a2972a00d420058f95b3c07c316393b20ab608a995b6590dd42c13  latent.py
a84ffd6c335bd16f8aafcad8edd0ebf3a2b83261f8d8b6d90b83520b2398a188  latent_run.py
56a5b229f3f525c639219ad23d367a6c9f7cd3ca1726f5a88c1a11e58b7996c1  estimates.py
```
