# A priced preference about *when* to know

A person can care which of two experiences occurs even when the final prize and everything they can do about it are identical. Learning a result now and learning it later is such a pair. In Charpentier, Bromberg-Martin and Sharot's experiment, participants could use money to increase the chance of receiving news about their current portfolio or to increase the chance of avoiding it. The protocol fixed the portfolio within each block. Finding out could not improve its return. The researchers found that expected good versus bad news influenced information seeking. [Original paper, experiment 2 and payment rule](https://doi.org/10.1073/pnas.1800547115)

### What a successor could predict about the next request

Across 42 participants and four blocks of 50 trials each, the released record contains **2,661 bids to know, 1,225 bids to avoid and 4,211 zero bids**, with 303 missed trials. Forty people bid in both directions at least once. Eighteen did so at 20 pence or more in each direction. Earlier and later half-session mean bids both favored disclosure for 27 people, and both favored withholding for six. Thus a common desire for information, personal persistence, changes of mind and indifference are all visible in the same archive. [Authors' trial data](https://github.com/ccharpen/Info_seeking_PNAS/tree/494de6e222eca8a73c92b6d8228c9199cc5d5620) · [Design before scoring](../notebook/P4-R9-C001/early_info_design.md)

The bids were consequential. A zero bid gave an even chance of seeing the portfolio. Larger absolute bids raised the chance the requested treatment would occur, in tiers from 55% to 95%. Subjects knew that paying more helped and were unaware of the exact tiers. One trial was selected for payment at the end. A nonzero bid was deducted **only if the request was honored on the selected trial**. Taking a uniform draw from each person's 200 recorded trials gives mean expected charges of 5.46p for seeing and 3.94p for withholding. These figures are for the entire single random settlement. A 20p bid here does not identify a 20p utility for certain disclosure on every trial.

Fit policies on trials 1–100 and predict each person's last 100. Common policies use the first halves of *other* participants. Personal policies may use the person's own first half. The outcome to predict is their signed request under the actual task. The count score is the disagreement rate among directional bids. The bid-weighted score is the absolute recorded bid disregarded by the policy per answered trial. It gives zeros zero loss. Each participant receives equal weight; one had no directional response in the evaluation half. [Held-out scoring and source fingerprint](../notebook/P4-R9-C001/early_info.py)

| Information used when predicting a request | Directional disagreement (41 people) | Bid-weighted disagreement (pence, 42 people) |
|---|---:|---:|
| Common earlier preference | .375 | 2.935 |
| Common, with rising/falling market | .375 | 5.769 |
| Person's earlier preference | .302 | 1.877 |
| Person's earlier preference in that market direction | .314 | 2.421 |
| Common linear model with market, time and initial cursor | .375 | 4.813 |
| Same model with a personal offset | .290 | 2.087 |

The best reported personal score improves on the best reported common score in each column. The gains are uneven. Removing the largest beneficiary reverses the 1.058p average advantage of the simple personal preference over its common counterpart. The directional advantage in that comparison remains 4.90 percentage points after its own largest beneficiary is removed. Personal offsets improve the richer model in bid units for 26 people, tie for six and worsen it for ten. A policy that forecasts these bids can honor requests more often. Assigning welfare consequences to each penny of forecast loss would require another assumption.

Nielsen's independent experiment found different timing preferences under compound-lottery and information framings. Bennett and colleagues also found that people sometimes paid for payoff-irrelevant advance news at prices that reduced winnings. Together with the market archive these make a plausible *substantive* candidate. The timing of a truth can have a private price even when the truth is fixed, while expectations, the format of the question and the price can still move choices. [Nielsen](https://doi.org/10.1016/j.jet.2020.105090) · [Bennett et al.](https://doi.org/10.1371/journal.pcbi.1005020)

### What if knowing would improve a later action?

Here is a mathematical comparison with an explicit obstruction. A fair binary state determines which action earns one material reward of size $V$. A trustee sees the state. The holder, who prefers to stay ignorant until later, sees the trustee's act early with an independent probability $e$. Otherwise they see nothing until after the decision. Suppose each bit of early information costs the holder $d$ in equivalent private utility and the trustee charges $f$. The costs here are assumptions, independent of the human bids above. If a chosen action is observed, it can itself disclose the news.

Let $r\le1/2$ be the error probability of the trustee's binary action. Conditional entropy of the state given the action is at most binary entropy $h_2(r)$: knowing the action leaves only its error bit uncertain. An independent symmetric action error attains that bound. The best utility gain over acting blind is consequently the maximum over $r$ of

```math
V(1/2-r)-de[1-h_2(r)]-f.
```

If $de>0$, the maximizing error is $r=1/(1+2^{V/(de)})$. If actions stay private or there is no dislike, the trustee can act correctly throughout. With $V=d=e=1$, certain public action loses .50 relative to acting blind before any fee. A trustee correct two thirds of the time yields **.08496** of gross gain while revealing only .08170 bit. This pays a .05 service fee. If the same noisy signal can instead be delivered directly to the holder at the same cost, it implements the same frontier at $e=1$. Reducing public visibility to .25 raises the best gross gain to .27187. This is the binary rate–distortion calculation applied to the order of knowing and acting. [Sims](https://doi.org/10.1016/S0304-3932(03)00029-1) · [Matějka and McKay](https://doi.org/10.1257/aer.20130047) · [Asymmetric-channel enumeration](../notebook/P4-R9-C001/news.py)

If instead the holder's cost is proportional to the *increase in the probability of guessing the state correctly*, the result changes. Using the visible action as a guess gives an improvement of at least $1/2-r$ whenever it is shown, attained by a symmetric error. The gross optimum is now $\max\{0,(V-de)/2\}$, and partial disclosure has no strict advantage over the endpoints. At $V=d=e=1$ a positive service fee cannot be financed under this second valuation. Knowing the private value of the *time path of beliefs* matters to whether another useful factual judgment can be purchased. Neither form of discomfort has been fitted to the market data.
