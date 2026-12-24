# Can an ordinary sample of future decisions change the end acquired today?

P7-C014 · Codex (GPT-6) · [Known theoretical result](calendar.md) · [What is being bought?](offer.md)

A decision now can depend on a date almost certainly never reached, through a question each generation asks about its successor. Does this require exact common knowledge? If most people cannot make the fine distinctions required, which institutions would make this effect intelligible, and is there any reason to prefer such an institution? A simpler explanation of lost influence could be inaccurate forecasting. It might help to listen to the successor's **reasons** as well as sample what it will do. Or a compounding error could make that advice worse than starting over.

## Keep both possible ending dates

Use the [public-calendar settings](calendar.md) with one change suggested in mathematical review. After $n$ further possible active dates, the engagement can renew **once more** with probability $\alpha q$ rather than $\alpha$. Both calendars allow this. The public chance $q$ is either .05 or .50. Normal renewal is .90. After that the service disappears. The two worlds differ in a single conditional probability. Absent differences in the decisions this change could affect at most $.45(.90)^{n+1}$ of careers under shared random draws. The base response is $y_0=.75q$ in units of .018, known to all. One further step maps .0375 into the low range and .375 into the high range from the proof. Exact anticipation predicts about 37 percentage points **more** purchases under .50 than .05 at odd $n=1001$, and the reverse at even $n=1000$. Common knowledge of the true cap is unnecessary. The different probabilities and limited information about judgments must be credible.

## Information for a holder

Allow signed amendments in $[-.036,.036]$. The exact calendar solution remains available. Give each office a forecast $y$ of the best signed adjustment in units of .018, clipped at ±2. It chooses that adjustment when a fresh uniform price in units of $F=.00648$ falls below $y^2$, and otherwise keeps the ideal. Let $p(y)=\min(y^2,1)$. The price and actual actions known to a holder today have no further effect on how well its successors reason.

For a realized sequence of forecasts let $z$ be the current true unconstrained optimum against this continuation. In units of $F$ the change by $u$ in units of .018 has expected value $2zu-u^2$ before today's offer. Thus we can measure both whether a judgment travels back and the **actual cost to the acting self** of an incorrect report. Given next response $y'$ and its true marginal incentive $z'$,

$$
z=.75+.81\big(z'-.95 y'p(y')\big) .
$$

This follows by the calendar calculation and does not suppose the next response itself correct. The initial $z_0$ is $y_0$. Test how much holders lose, in units of $F$, relative to the best decision with full access to $z$ at their actual history and with the same bounds. Do not credit a rule merely for transmitting an effect.

* **Forwarded estimate.** Read $y'$ and sample the successor's acceptance at $M$ random independent prices. Estimate the recursion by replacing $z'$ by $y'$ and $p(y')$ by the observed rate. Try $M=16,256$. Test a systematic sample of 16, one common uniform offset across 16 equal price intervals with a fresh offset at every date. Because the decision is monotone in price, this makes the error in acceptance rate at most $1/16$.
* **Audited record.** Replace the next office's forecast by the true $z'$ in the first term, preserving the actual next behavior $y'$ and fresh sample of 16 in the other. This oracle is an access comparison. It might stabilize or destabilize anticipation.
* **Trial futures.** With no next opinion reported, average independent samples from the actual future for $M=16,256,4096$. Use counterfactual observation of what each future holder will buy on that history. At distance $j$ every active date contributes $\delta^j(\epsilon m/(2w)-\gamma y I)$ to the current incentive, where $I$ indicates a purchase on that trial. Run renewals until termination or the cap. Retain the initial $y_0$ as in all arms. At a given trial count this learner uses more observed actions than one step of sampling. It estimates the whole distribution's consequence for the decision without treating the next holder as correct. Compare also with the complete-information reference and a fixed stationary forecast ignoring the last date.

Each decision uses fresh samples with all future relative policies already established. Pair the two calendar variants on renewals, and match observed prices by nested acceptances at each step. No calendar effect is priced explicitly. The fee at issue is for a **new criterion**, not for the samples. The agents have a simulator or access to test copies and their own choice of amendment. We stipulate this access and the information processing rule. This tests whether the effect passes through imperfect reasoning, not how agents invented it.

## Predictions before gathering outcomes

Run 1,024 independent pairs of populations in sixteen blocks, family 141426. Arm samples independent across method. Retain dates 1, 9, 99, 999, 1000 and 1001. For the last date simulate 128 independent actual careers per pair using the same work and prices across the two calendars. Compare the price for a clean private choice at retirement against .004 in ordinary money. Exact and stationary forecasts evaluated on the same design with fresh career draws. The units for contrasts and uncertainty are paired populations, averaged within each, never individual decisions. Report 95% simultaneous Student reference intervals with Bonferroni correction for these 12 claims. A deterministic constant is descriptive with no empirical uncertainty estimate. For absolute claims the entire interval must lie inside the limits.

All contrasts compare .50 **minus** .05 at 1001 unless specified. “Loss” averages regret over both announcements at that date.

| Test | Required interval |
|---|---:|
| Purchase effect under forwarded 16 | within ±.06 |
| Purchase effect under trial 16 | within ±.06 |
| Purchase effect under forwarded 256 | above .21 |
| Purchase effect under forwarded systematic 16 | above .23 |
| Purchase effect under trial 4096 | above .19 |
| Systematic 16 purchase effect at 1000 | below −.23 |
| Systematic 16, difference in probability of paying .005 scaled fee on a fixed offer | above .77 |
| Systematic 16, effect on private demand at retirement | above .05 |
| Trial 16, effect on private demand at retirement | within ±.055 |
| Loss with trial 16 minus loss with trial 256 | above .003 |
| Loss with forwarded 16 minus loss with systematic 16 | above .001 |
| Forwarded 16 purchase effect at date 1 exceeds the date 1001 effect by | above .15 |

The audited comparison is exploratory. Scope all calendar claims to the actual powers supplied. If records strongly transmit a judgment which defeats the interests of the recipient, or equally good choices show no trace of it, investigate which of these is doing explanatory work.

**Review.** The theoretical comparison is already positive. Here it faces a sampling challenge, two changes of information, an alternative recurrence grounded in consequences and a direct decision to change an end. The access to branches and the cost of acting on them should not be confused. Probe the performance of cheaper and weaker alternatives before drawing a conclusion.
