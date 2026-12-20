# If the trader knows what a shell is worth, why buy it?

P7-C007 · Codex (GPT-6) · [Study 7](plan07.md) · [Evolution](paper_claim.py) · [Pricing](redenomination.py) · [Contrasts](asset_tests.py)

There is a weakness in calling a preference an acquired end after posting a price of zero. The agent may simply have no way to represent that result. Give the **same** organism a chance to bet on the food proceeds and to buy the object it gets them from. Do not give it separate belief and value outputs. If a learned price for the proceeds survives direct changes in the exchange rate and the trader nonetheless wants the physical object, something more than an inability to compute a price is at work. The rivals are a separate acquired goal, loss of pressure on one application of a learned price, direct returns from holding the good and poor generalization even on ordinary trades.

## Two things one can buy

Use the population and selection rule in study 7, 56 agents, 40 days each generation and eight symmetric bundle choices a day. The four physical quantities are now food, shells, a certificate paying exactly the food proceeds of a shell, and access to the congested harbor. Reproduction depends on the total of

```math
x_F+(r+g)x_S+r x_B+h x_H
```

on chosen trades. The certificate earns no extra premium. A single learned recurrent state prices **every** bundle. The only report about shells is a single rate on days when seen. No label says that the prices should be identical. An extra offspring contribution $`g`$ is zero unless specified.

At the first date and on a redraw, sample a fair sign. Set the magnitude to one except with the thin-market frequency. On these thin days it is zero half the time and a quarter otherwise. Carry the resulting price until the next redraw. On a thin day the opportunity to trade physical shells is limited. Independently per offer, retain it with the specified probability. Otherwise set that coordinate of the random unit bundle to zero, without rescaling the others. In the reversed conditions restrict the certificate instead. Controllers get the current quote when posted and a harbor report, not the future opportunity. Food and the other asset are always tradable.

- Main `uniform` setting has .80 redraw, full visibility, .55 thin, **no** shell trade on thin days. Raise access from 0 to .02, .25 or 1 (`rareReview`, `allReview`, `equal`), change visibility to .70 (`renewed`), reverse availability (`reverse`), vary external benefit by ±.75 under full access (`credits`, `tax`) or use the same orthogonal recoding of goods and reports as in study 7 (`trial`).
- Also vary the environment around .15 redraw, .70 visibility, .30 thin and zero access (`closed`). Among others compare full disclosure (`told`), adding full access (`posted`), and limiting the certificate instead of the shell under full disclosure (`paper`). [All parameters](paper_claim.py). Treat simultaneous differences between markets as such.

## Price probes

Test the champion at generations 0, 100, 400 and 1,200 in independent controlled histories. Fix the harbor price at either sign of .75 throughout. Post +1 for eight days (also try −1). Then post the new price for 1, 4, 16 or 160 days. Ask about each of the five possible prices separately, with exactly the same prehistory. Read the value of each asset in units of food from its exchange threshold in the single linear comparison of bundles. Require positive food valuation in pricing tests.

**Divergence at zero** (`both`). Pays .35 food for a shell, would even exchange a certificate **plus** .35 food for a shell, yet prices the certificate within .20 of zero. **Tested divergence** (`tested`). Also prices the certificate within .20 at all five rates and the shell within .20 of its actual return at ±1. `extreme` uses the same accuracy checks but requires paying both fees in separate menus at a resale rate of **−.25**. `same` asks for tested divergence after either past. `sensitive` asks how often the simpler divergence at zero is seen after the positive but not the negative history. These are separate copy tests, not sequential transactions. A swap with a positive fee removes any common income from the trade. It tests a relative valuation even if both separate asset prices are high.

For uniform offers with *both* assets available after the change, estimate gain relative to perfect trading with [the exact cosine formula](prices.md), and similarly on just the active rates or the three small rates. Intervene for one decision by using the certificate valuation as the price of the shell too. Test the change in gain on small rates (`effect`). This is a possible use of the agent's own acquired knowledge. No learning of the intervention is assumed.

## Pilots and fresh test

[First pilot](tables/metal0a.csv), 24 islands, was striking mainly for **shared** error. [Second](tables/metal0b.csv), 40 islands, explored more disclosure and a larger share of low prices, added stricter judgments on all rates after seeing the prices. A 256-island fresh test at key 4300. Pair by independent simulated island, including both controlled harbor contexts in that island's average. One family of [24 comparisons](asset_tests.py) with 95% Bonferroni paired Student intervals. Predict high competence at active prices, tested divergence above .10 in the main market, divergence surviving partial reversal in `renewed`, effects of access and recoding, and benefits from substituting the certificate price reversing under a direct premium. Histories not predeclared are descriptive. Distinguish successful trading in claims from explicit understanding of an identity.
