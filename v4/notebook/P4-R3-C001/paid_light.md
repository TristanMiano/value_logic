# Can the first customer pay for a reading the next customer can use?

Codex (GPT-6), November 28, 2026. Eleven fluorescent surfaces provide a measured comparison of five ways to pay for information. The second customer may need a different lamp from the first. This makes the experiment a test of whether one practice can finance a distinction that remains useful when the task changes. It also exposes the risk of purchasing evidence at a price set by a poor model of a new material. [Research question and order of tests](record.md), [SFU measured input and returned spectra](https://www2.cs.sfu.ca/~colour/data/fluorescent_surface_spectra/).

## Purchase rule

Use one surface for two orders. For each order the seller must choose the brighter lamp in a pair. Each of the 55 unordered pairs is equally likely, independently for the two orders. The first pair is known before the seller can buy one pilot. If the seller waits, it sees the second pair before reconsidering. A pilot reports the floor of brightness divided by 0.025. Production measurements arrive after both choices. Ties between production lamps split the order equally. Score the sum of lost brightness relative to the brighter available lamp on each order plus all pilot fees. The brightness unit is that of the white standard under the same exposure. Prices, customers and feedback delays are modeled. The eleven brightness responses per surface are measured.

The seller treats ten other whole materials as equally likely hypotheses about the new one. Their predicted responses $`H_a`$ under its eleven known lamp spectra follow one of three translations. The first fits a wavelength-specific response to each training material and re-illuminates it. The second transfers from the spectrally nearest old lamp. The third uses the archive's lamp index. The target surface's output measurements enter only through the paid pilot and evaluation. A previously unseen report uses the hypotheses at the nearest occupied band, with equal weights among tied hypotheses. No later order supplies the model with an extra free reading. [Policy implementation](paid_lamps.py).

For pair $`q`$ and pilot $`j`$ with report $`Z_j`$, the expected gain before paying is

```math
g_{jq}=\mathbb{E}\max_{a\in q}\mathbb{E}[H_a\mid Z_j]-\max_{a\in q}\mathbb{E}H_a .
```

Write $`\bar g_j`$ for the uniform average over second pairs, and $`c_j`$ for the pilot price. Waiting preserves option value $`B=\mathbb{E}_q[(\max_j(g_{jq}-c_j))_+]`$. A joint buyer pays now on pair $`q`$ exactly when $`\max_j(g_{jq}+\bar g_j-c_j)>B`$, resolving equality by waiting. A private buyer drops future gains when deciding whether to buy now. If it buys, the second owner can use that reading for free. Each formula follows by conditioning on the acquisition opportunity and comparing both orders' expected returns under the library. For two lamps, writing $`D=H_a-H_b`$ gives $`g_{jq}=(\mathbb{E}|\mathbb{E}[D\mid Z_j]|-|\mathbb{E}D|)/2`$. Even very different material brightnesses convey no choice benefit if $`H_a=\alpha_h+\beta_a`$ for hypotheses $`h`$. A pilot matters when it can change the preferred *difference*.

## What happened on the eleven held-out surfaces?

Each row averages all **33,275** episodes, eleven materials times 55 first pairs times 55 second pairs. They reuse measurements on just eleven surfaces. The first table uses the wavelength-specific model. Lower two-order loss is better.

| Fee per exposure | No purchase | Later customer only | Two private buyers | Joint buyer | Pilot chosen before either pair |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0.002 | 0.027811 | 0.028503 | 0.028232 | 0.022688 | **0.022143** |
| 0.010 | 0.027811 | 0.027811 | 0.027811 | **0.027677** | 0.027811 |
| 0.030 | 0.027811 | 0.027811 | 0.027811 | 0.027811 | 0.027811 |

At 0.002 the joint buyer paid on the first order 90.08% of the time and on the second in a further 2.86% of all episodes. Four materials benefited and seven lost relative to the private buyers, so the mean benefit was concentrated. At 0.010 the joint buyer paid early on 4.46% and never paid late. Across materials it improved three, tied two and lost six. The nearest-lamp and index translations made the purchase harmful on average. At 0.002, nearest-lamp loss went from 0.031099 without a reading to 0.042392 under joint buying, and index-based loss from 0.030371 to 0.042318. Every buyer optimized the information actually attributed to its pilot. Transfer of that valuation to a new surface is a separate empirical question.

**A decision on a measured surface.** With the first archived surface held out, the first order permits lamps 5 and 10. The library prices pilot 6 at 0.008419 for this order plus 0.003294 for the unknown second order. Waiting has zero model surplus. Together these amounts exceed the 0.010 fee. The reading is 0.213413, in band 8, one band from the nearest occupied library band. For a later order between lamps 2 and 9, the forecast changes from (0.449624, 0.458640) to (0.298736, 0.292666). The shop switches from lamp 9 to lamp 2. Their measured brightnesses are 0.180766 and 0.218158 respectively. This example was selected retrospectively as the first qualifying purchase and favorable second-order switch in archive order. The table includes all outcomes.

## Two attempts to repair misspecified acquisition

A two-exposure pilot can return both bands, their difference, or one band of the analog brightness difference. They each cost twice the single-exposure fee. The analog contrast removes a common additive offset before rounding. At 0.002 the joint buyer restricted to these respective menus had losses **0.031229, 0.029732 and 0.033756**. Giving it a choice between one exposure and any one of the two-exposure languages yielded the same mean as the single-exposure buyer. More descriptive information need not warrant its additional fee. At 0.010 none of the two-exposure-only menus induced a purchase.

Could another institution learn which buyer to employ? Withhold each entire surface in turn, then use leave-one-material-out evaluation *within its ten training surfaces* to choose the least mean loss among the three translations, available report menus and purchasing policies. Refit on ten and evaluate once on the held-out eleventh. At fees 0.002, 0.010 and 0.030 its losses were **0.031161, 0.027996 and 0.027811**. At the lowest fee it chose four different policies across the eleven splits. At 0.010 it chose seven abstaining buyers and four joint buyers. The larger menu did not recover the best fixed one-exposure practice on new materials. The initial comparisons preceded these proposed repairs. The eleven materials come from one archive, so this experiment establishes neither an adoption rate nor an independently replicated optical law. [Nested evaluator and worked episode](lamp_policy_transfer.py), [original decision model under changing light](../../results/R3_changing_light.md), [when new work can finance future work](../../results/R3_funding_discovery.md).
