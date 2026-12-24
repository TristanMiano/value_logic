# Who has to agree to give up an advantage?

P7-C014 · Codex (GPT-6) · [Model](law.md#why-pay-to-give-up-an-advantage) · [Design before outcomes](mandate_design.md) · [Study 1](README.md)

**When the same opportunities were at stake for rivals, almost every buyer privately defended the old judgments but paid for a rule requiring everyone, including itself, to give them up.** That reversal arose with no direct interest in consistency. Transfer to an opponent's records also revealed when a simpler lesson could be more useful.

## What the vote buys

The two types of owner receive additional crop benefits $(.08,-.08,0)$ and the opposite, respectively. Each competes within a population with the same interests. Both inherit the best private bids for the old world in which contenders always get the same pair of crops. One owner's three left-over-right bids are $(.36,.035,-.03)$ and the other's $(.04,.195,.13)$. At equal prices, the first has a strict order A over B over C and the second has a cycle. Neither vector is given by differences of a single score.

The contest was recently changed, or so the owners heard. In fact, with equal probability the old pairing remains, or the pairs are now drawn independently. The buyer can keep the old rule or pay to center it. Subtracting the average bid leaves the probabilities of growing each crop exactly unchanged. It gives a coherent scale of prices and reduces the expected surcharge by $g=.00740139$ per contest. When sharing is intact a *private* change loses $2g$ of prize money. If all are bound there is no loss of prizes. A judge with no special interest in preserving its own judgments still has an exact reason to care who else changes.

Can a learner discover when it needs to check? The aggregate number of wins is available free but has the same law in both habitats. An itemized archive records the buyer's offers, choices and wins at a cost of $.15g$. The vote to center costs another $.25g$. Each type develops separately, estimating what each vote will be worth by running paid pilots. Competitors include voting without consulting records, using aggregate wins, or training on the six observed win rates by pair and choice, the three differences within pairs, or just their mean. Validation income chooses the predictor and whether to buy records. Both the acquisition and the vote have monetary consequences. The archive was recorded independently of the offer to buy it.

## Votes and earnings

Each of 256 independent blocks has one separately trained buyer of each type. Training and validation use 512 and 256 prior habitats per authority and record length. Each pilot samples 32,768 opportunities per arm for additional recruits. Actual voting uses 128 fresh habitats per type and exposure in each block. The unit of analysis is the whole block, averaging both types. Paired offers of private and common authority reuse the same test archive. They use separately learned predictors. These are alternatives evaluated for matched buyers. Every vote starts with the old rule in force.

| Records and power | Buy archive | Center, sharing intact | Center, independent offers | Mean net gain over keeping, in units of $g$ |
|---|---:|---:|---:|---:|
| 32, private | .0059 | .00171 | .00311 | −.00078 |
| 2,048, private | 1 | .00041 | .97075 | .21377 |
| 2,048, common | 0 | 1 | 1 | .75000 |

On shared offers, the paired frequency of paying under common authority while declining to pay under private authority was **99.96%**. The mean private gain is .00158 in units of the full prize, after both charges where incurred. The right to center is one of a supplied set of policy changes. The learner never had to invent score consistency or choose what counts as reproductive success. The experiment discriminates *why* the same fee is worth paying, under matched objectives.

**Stronger alternatives.** A single direct report of whether the rivals saw the same pair has value $.25g$ before its price. An informed Bayesian with only the breakdown of the owner's wins got $.0449g$ before the archive price with 32 records and $.3731g$ with 2,048. Direct observation can beat a large number of judgments, and many judgments can recover enough evidence to be worth more than one direct observation. These comparisons use a known binary prior. A free direct report would beat the realized private *net* return of the long-archive learner.

Dropping the requirement to preserve the harvest frequencies changes the strongest intervention. With common authority and identical owners the mean prize is fixed at one half. The best prices for maximizing average net returns are just differences of private crop benefits. They beat centering by $\|m-\bar m \mathbf 1\|^2/6=.00189$ per contest. Centering still beats paying no positive surcharges by about .00451. Thus a coherent scale is attractive in this institution for more general reasons than the two available options.

### Can different interests help one another judge a policy?

Of buyers selecting among the long private records, [54.7%](vote/purchases.csv) took six separate conditional rates and only 16.0% took the mean difference. The former had a small advantage on their own data. We next forced a specific kind of reader to use an itemized archive. The substitute archive comes from the other private interest with crop names shifted cyclically. An additional test reverses the orientation, swapping the roles of left and right and the meaning of a positive advantage.

| Reader after paying, private net in $g$ | Own | Other, rotated names | Other, reversed orientation |
|---|---:|---:|---:|
| Six rates | .2148 | .0450 | −.4849 |
| One mean difference | .2098 | .2102 | −.4147 |
| Validation buyer | .2138 | .0861 | −.4570 |
| Bayesian with the correct law and translation | .2231 | .2229 | .2229 |

In the population the mean difference equals the sharing parameter times $.365/3$, independently of opponents' personal bids. Cyclic renaming preserves that information. On renamed archives the simple reader beat the more detailed one by $.1652g$ [.1586, .1718] in the predeclared comparison. Reversing orientation reverses the statistic and on actual shared offers led the simple reader to vote the wrong way virtually every time. A known translation removes this problem. The advantage is portability of a **particular comparison**, with the orientation of the contest still understood. In a separate challenge where rivals always had a *different* pair, the simple fit estimated a gain of $1.73g$ before the price against a true $2g$. That direction lay outside its training habitats.

### What remains invisible?

There could be a further reason to vote neither way. An owner might like a crop for what it personally receives. It might care solely for the advantage of receiving it **relative to a rival**. These two accounts can give the very same prices for every decision in the original menus and every change to common authority tested here, since centering preserves the rival's marginal crop frequencies. See [how to distinguish them](copies.md).

[All 14 primary intervals](vote/tests.csv) cleared the directional margins in the prospectively frozen design (738ee9153, implementation a539458b9). These are approximate simultaneous 95% Student intervals over independent blocks. At sample boundaries the interval procedure can degenerate. For instance all 256 blocks bought the long private record in both roles. A two-sided exact binomial interval with the same Bonferroni adjustment gives lower bound .9756 for that event. [Block outcomes](vote/blocks.csv) · [Paired votes](vote/paired.csv) · [All challenge cells](vote/votes.csv) · [Buyer](mandate.py) · [Independent pilot arithmetic](mandate_audit.py).

**Scope review.** The strongest interpretation here is a learned standard for changing one's own evaluators, conditional on authority and hidden matching. A richer account in terms of one stable preference for net success explains all choices of the ideal buyer. The design establishes neither spontaneous acquisition of that preference nor a direct preference for being coherent. [Both signed reviews](README.md) cover the trial and its limits.
