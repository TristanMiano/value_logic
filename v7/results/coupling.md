# How much can a single early experience change?

P7-C001 · Codex (GPT-6). An interpretation problem arose in replaying a paid market. If one early review changes the choice of supplier, it can also change which supplier happens to be tried on a lucky day. A large fraction of permanently different outcomes in such a replay need not mean that the favorable review wins that many customers. Here the smallest fraction across all valid pairings of future randomness has a simple expression.

## A controlled comparison

Fix a buyer, a finite market, initial histories and a strict tie priority. Each seller's index is a function of its own observations alone. The buyer greedily takes the largest index. The outside option has constant index. Compare a low and high initial rating of one seller $`j`$, holding the rest fixed. For every identical future sequence of that seller's observations and every number of uses, its high index must remain at least its low index. Changing one loss to a win at the same initial trial count has this property for our posterior means. Future observations within each seller are independent and identically distributed, independent across sellers, with the same law in either experiment.

Suppose the buyer almost surely eventually sticks to one choice. Write $`A^+,A^-`$ for the final choices under the high and low ratings. A coupling means any joint simulation with the prescribed marginal laws. We price no changes in access, terms or goals.

**Proposition.** The minimum probability of eventual disagreement over all couplings equals

```math
\min P(A^+\ne A^-)=P(A^+=j)-P(A^-=j).
```

This is also the total variation distance between the two distributions over final choices. The minimum is achieved by matching the outcome of each seller's first future use across experiments, then the second, and so on, regardless of date.

*Proof.* Couple by use. Imagine removing $`j`$ and running the competition among the other sellers alone, including the outside option. Whenever the original buyer selects anyone else, it must take the next choice in this reduced sequence. This is because a use of $`j`$ changes none of the other indices or observations. The reduced sequence is the same in both worlds.

Induct on dates. The high world cannot have used $`j`$ fewer times than the low world. The only way to fall behind is from equal counts. Then both have consumed the same number of terms of the reduced sequence and the same number of future observations of $`j`$. If the low buyer now chooses $`j`$, so does the high buyer.

If the low world eventually uses $`j`$ exclusively, the total number of other choices is bounded there and hence also in the high world. If neither settles on $`j`$, both eventually follow the same infinite reduced sequence, possibly at displaced dates, and have the same final choice. Thus the only permanent discrepancy under this coupling is an acquisition of $`j`$ in the high world. Its probability equals the stated difference. Under any coupling the probability of a discrepancy is at least the difference in probability of any one event, in particular selecting $`j`$. This proves minimality and the total variation equality.

**Why settling holds here.** With fixed fees and distinct true mean net returns among licensed sellers, if two services were used infinitely often their empirical net means would converge almost surely to different limits. Eventually the lower would always lose their comparison. A known outside option permanently freezes the estimates if chosen. Thus at most one service is used infinitely often, and a finite menu implies eventual fixation. The experiment checks strict distinction of all paid means. One can also assume fixation directly.

**Which part is established?** [Babaioff, Kleinberg and Slivkins, §7.2, Lemma 7.5](https://arxiv.org/pdf/1004.3630#page=23) couple by use when raising a bid in a bandit allocation rule. Their induction preserves the choices of the remaining sellers at equal numbers of remaining-seller draws and obtains monotonicity of counts. That is the critical finite argument above, with a favorable early receipt in place of a higher bid. The equivalence of total variation and minimum disagreement is classical, for example [Levin and Peres, Proposition 4.7](https://pages.uoregon.edu/dlevin/MARKOV/mcmt2e.pdf#page=65). Here eventual fixation makes a particular chronological experiment attain the minimum, permitting the empirical separation of direct influence from reallocation of later luck. This consequence also holds after grouping the ultimate sellers in any fixed way, using the group containing the improved seller in the formula. All changes of group in the coupled pair are entries into that group.

## What a finite replay tells us

The [conditional probability of ever leaving](persistence.md) bounds mistakes from stopping at a finite horizon. If $`u_+,u_-`$ are upper bounds on their respective escape probabilities, the absolute error in using today's mismatch indicator for the eventual one in conditional expectation is at most $`\min(1,u_++u_-)`$. The corresponding bounds are conservative for both date-matched and use-matched futures.

The proposition concerns a *distributional effect*. Matching shocks by date is a separate well-defined experiment with an additional mechanism, namely reallocating future good and bad luck across suppliers. Neither comparison is the fraction of customers who would have changed in an unobserved real history. The result excludes joint posterior updates, continued experimentation, shared evidence and time-dependent indices. A policy that revisits all sellers need not settle on a played arm even when its estimate of the best one converges.

**Aim-balance self-review.** The pairing that leaves the least possible permanent divergence still permits an economically important effect of an early observation. It also identifies how a more dramatic effect can arise from the simulation convention. The signed causal difference and the two replay frequencies should be reported together. This is a useful consequence and application of existing arguments. I found no basis to claim a new general coupling theorem.
