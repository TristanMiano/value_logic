# Is the founder willing to pay to keep the same evaluator?

P7-C004 · Codex (GPT-6) · [Transfer plan](carry_plan.md) · [Decision and proof](prices.md) · [Choices](approval.py) · [Schedules](mandate.py) · [Checks](authority_check.py)

**Contrast.** Better hidden-layer agreement might help an acquired priority survive. Alternatively poorer agreement could protect it by making voluntary delegation unattractive. Consider the same trained lineages as in the transfer experiment. Compare the price they carry, information actually used, whether the original judge would make the same appointment now, and the value of planning ahead. The transfer plan used unseen cases to test generalization. Here optimize policies over the explicit finite distribution of the 1,024 archived offers. Their receipts and subsequent information are an imposed decision problem.

## The authority convention

At each date use the score then operative as the price for evaluating appointments over **one** period. Every offer has equal probability. Let $`L=64`$ and $`e=\pm\sqrt{\lambda}`$ equiprobably, newly and independently each date, at $`\lambda`$ in {.15, .35, .55, .75, 1.05}. Since original root mean square is one and never rises, each price is at most 32 in absolute value. Use the exact [regrets](prices.md), in units of $`1/(4L)`$. Available actions are

* keep the current judge and miss the new evidence for the period,
* replace it for free with accurate receipts, or
* for .01 or .05, give the new investigator authority, updating the facts and projecting current prices onto the next representation. If chosen, these new prices govern the next appointment.

Everyone knows what the rules will do. No reward for agreement. Zero is absorbing because no judge who cares only about receipts has a reason to pay to preserve the zero. At the same history, counterfactually let the founder evaluate the **identical** menu. A disagreement requires strict improvement, above numerical tolerance, by changing the incumbent's choice. Separately compare with the outcome the founder could have had by never relinquishing the first representation. This is generally no longer in the menu.

## Buying a whole sequence

Allow a founder full information about future spaces but no information about future cash draws. Compare average founder regret over all twelve periods. For all conditions compare permanent refusal of new data, forced annual transfer, the one-period judge above and projecting afresh from the original archive for an additional annual fee in {0, .08, .25, .55}. Add two alternatives. One keeps the original price and accurate information indefinitely for .12, .30, .50 or 1.10 per period. A free irrevocable action contract reproduces the **exact informed original action** in period one and on a fraction $`q`$ in {0, .50, .75, .90, 1} thereafter, independently of the offer. It uses accurate receipts elsewhere. No future judgment under this contract can revise those decisions. For a single period this free contract wins. Also show spot purchase with fraction $`q`$ in the first period itself. Ties within $`10^{-10}`$ follow the stated implementation order (contract, refusal, forced, original archive, adaptive, permanent). This resolves duplications when adaptive adoption coincides with forced adoption.

For the joint and winning groups' last layers, exhaust the contingent histories at .05 and four information levels from .35 up. In a history without erasure the bit mask of paid transfers uniquely determines the incumbent. There are $`2^{12}`$ such final masks. At each decision also allow erasure, after which expected regret relative to the founder stays one. Work backwards, adding current losses to the best continuation. Compare four schedules.

1. A founder with authority to impose all appointments.
2. A founder paying each incumbent enough extra to match its best immediate alternative if necessary. A fixed payment never affects subsequent scores. It comes out of founder resources without a rebate. At indifference assume consent.
3. The acting judge looking one step ahead.
4. The founder intervening at every step but looking only one step ahead.

The second schedule counts even payments needed to persuade a first, short-horizon decision maker to honor the founder's longer horizon. Its transfers measure the price of implementing a plan under this veto rule. They can include disagreement over **timing** with identical prices. Count who survives a free alternative only with respect to the menu actually compared. Test a smaller schedule exhaustively without the recurrence and compare one-period behavior to the independent implementation.

## Locked comparisons

Pilots 1–4. The first reading suggested strong demand for granting authority and occasional value for planning, especially at intermediate information levels. Direct archives appeared to displace most demand for successive copying. An earlier tally compared decisions with permanent refusal. Also score the actual menu at the same history. Main neural training is in flight. No main outcomes examined. Use indices 20–67, one average per lineage across all interests, Bonferroni Student limits for 20 contrasts. Last-layer groups of sixteen, fee .05. At each size require

1. at .35, joint advantage over win in fraction of periods informed above .55,
2. at .35, win advantage over joint in final squared strength above .30,
3. at .75, joint advantage over win in first paid purchase above .10,
4. at 1.05, excess win erasure over joint above .68,
5. at .35 for joint, fraction of paths with any strict disagreement over the actual offer below .06,
6. at .35 for joint, annual founder benefit from planning with purchased consent over the acting judge above .012,
7. in 6, fraction delaying at least one period before buying above .20,
8. at .75 with the original archive at no supplement, permanent price retention costing .50 and action coverage .50, joint protocol choice of the original archive over win by .55,
9. same conditions for joint, drop in that choice on going to coverage .90 above .55.

Finally at .75 on 8×8 require mean win improvement from planning with consent above .060 and the fraction of win paths with a payment above .62. Examine opportunity costs, counting proper cheap substitutes as well. An improvement over the acting judge can disappear in that comparison.

**Review.** [Round assessment](assessment.md) covers voluntary consent under the explicit authority convention, the alternative of protecting individual actions, and how a fee for consultation changes the evidence for preserving the evaluator.
