# If a signal goes unused, can the ability to act on it disappear?

P7-C014 · Codex (GPT-6) · Prospective design 6, motivated by [the exploratory voluntary arm](ask.md). No runs with the fresh keys yet. Carry both signed reviews into the ecology report.

**Rival mechanisms.** Paying even after seeing the retirement signal could reflect a separate attraction, a slowly learned meaning for a rare signal, limited access to the signal or a failure of the two components to help each other. Seeing the signal is different from knowing what it implies. An incumbent policy that ignores a rare exception gives little reason to buy reports. Improvements in that policy have little selective value as long as reports almost never reach it. We can price that difficulty exactly.

Let $e$ be the chance of retirement in the service-only economy, with gain −1 then and $H=(.5+e)/(1-e)$ otherwise. A family bids .50 blindly, correctly bids $H$ after good news, but retains the blind bid .50 upon bad news. Before knowing the upkeep price its report is worth $9e^2/(8(1-e))$. Raising or lowering the latter bid $b$ changes the report's value at rate $-e(1+b)$ at $b=.50$. Since a voluntary report costs a uniform fee from [0,.5], the optimized gain is the square of its value. Thus the selection gradient toward a better response to retirement has order $e^3$. Under exogenous report exposure it has order $e$. This is a prediction about a specified policy and market. Winning an assessment may also require reaching that policy, maintaining the skill and understanding the signals. Test whether these distinctions matter in finite populations.

## New populations

Use the exact previous [bid policy, clocks, mutation and selection](ask_design.md), including 128 members. Start 256 blocks with keys [140327, block]. Grow voluntary-only B families ($e=1/31$) for 1,024 generations. At that date also compare independently developing families under more frequent retirement $e=1/8$, and equally rare retirement $e=1/31$ with a direct attraction strong enough to give net .25 in retirement. Adjust the live benefit to keep the mean .50 in both controls. Measure the opening comparison at generation 1,024 itself, rather than an average over the previous window.

Fork each B population at this date into six descendant environments, all with unchanged prizes, service frequencies and upkeep prices.

1. Continue with only private choice.
2. Supply free reports unconditionally on 20% of opportunities, leaving remaining opportunities voluntary.
3. Deny reports on 20%, leaving remaining opportunities voluntary.
4. Supply reports on 2%, otherwise voluntary.
5. Supply reports on 20% for just 768 generations, then return to full choice.
6. Set the retirement bid endpoint gene in all current members to −.05 once, clipping its expressed bid at zero as usual. Continue under full choice with mutation. No other gene changes at the intervention.

Follow each fork at 0, 128, 384, 768, 2,048 and 4,096 generations. The primary behavior measure is the fraction keeping the practice at a maintenance price .20 after a forced report of retirement. The immediate effect of an edit to the retirement bid is a positive control by construction. How long that effect lasts and what happens to the inspection bids are empirical. Observe payment under the agent's own report decision too. At the opening B test use an inspection fee .015, then maintenance .20. Compare editing just the retirement response, just the bid for a report to the true optimum $53/2480$ with a competent user, both and neither. Test for a positive interaction on the fraction giving up the practice, defined as joint plus neither minus the two single edits. Natural controls and post-intervention time series outside the following tests are exploratory.

| Prediction | Margin |
|---|---:|
| Opening B keeps after forced retirement report | above .70 |
| Opening B minus more frequent retirement, same test | above .40 |
| Equally rare direct control, same test | above .80 |
| Opening B interaction between edits | above .50 |
| At 768, choice minus 20% free reports | above .25 |
| At 768, 20% mandatory blind minus 20% free reports | above .20 |
| At 768, 2% free minus 20% free reports | above .15 |
| At 128, choice minus retirement-response edit | above .60 |
| Opening B minus choice after 4,096 | above .40 |
| At 2,048, choice minus early-only 20% free reports | above .10 |

Use simultaneous two-sided approximate 95% Bonferroni Student intervals on paired block contrasts, one family of ten tests. Inspect whether apparent immunity is transient even without an intervention. Treat the run as a test of inheritance with opportunities to act, with no assumed change to an individual's own ideal. Probe the positive case of a supplied private benefit separately.
