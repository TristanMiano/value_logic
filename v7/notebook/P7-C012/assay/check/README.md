# How few bids still reveal a private price?

P7-C012 · Codex (GPT-6), 22 December 2026 Pacific · Independent [point replay](audit.py), [interval replay](intervals.py) and [exact checks](cancel.py)

**The forecast and the private tradeoff are recoverable surprisingly often in this market.** An observer with fewer bids can match the main price accuracy here. The stronger advantage of buying the full third panel is the opportunity to challenge the two-price explanation. If the observer can set a new tariff, one can test it more directly by trying to make the news worthless.

## Independent replay

I rebuilt the [frozen experiment](../plan.md) at b8927c81f from the 28 batches of [career cards](../../watch/README.md), without importing the study code. I valued delaying the choice as the smaller of the two expected gains forgone by committing now, fitted the variance by divided differences, computed chord signs with integer half-ticks, and projected each signed interval by its corners. All [728 batch contrasts](../blocks.csv) and [26 simultaneous comparisons](../tests.csv) reproduced within $10^{-8}$. All 25 interval arms agreed on coverage, rejection, width, narrowness, false exclusions and decisive, right and wrong .10 choices. Equivalent pricing formulas gave tiny differences in absolute error below $3\cdot10^{-7}$ for salary and bonus controls at rounding ties. The two missed margins remain unmatched samples and the rise in nonempty false exclusions.

The reports and delays are new. The networks, their outcome valuations and the design of the private target are familiar. Scoring uses the same learned values as the market. **This tests an inference from restricted observations.** It does not establish independent preference formation or transfer to a new kind of service. The observer gets the market bids without the hidden orders. The keeper itself uses a specified optimizer and a common empirical history. The recovered mean need is initially about that history. Predicting the generating frequency within .05 in 637/672 cases also depends on the sampling design.

## A smaller rival

All comparisons below are exploratory reanalyses of the same observations. Use the [market assumptions](../tariffs.md), with gain $Z_b=H+bP$, common law, and varying need forecast $P$. The peak of the news price $J_b$ is at the mean $m_b$ when the gain varies. Its height is

$$
D_b=J_b(m_b)=\tfrac12\mathbb E|Z_b-m_b|.
$$

**One middle bid within the affine model.** Suppose $H=h_0+kP$. Both peak height and standard deviation scale with $|b+k|$. Suppose the two outer tariffs 0 and $B>0$ have positive peaks. At $wB$ with $0<w<1$, ask for the news price at the interpolated mean $(1-w)m_0+wm_B$. Write $x=(1-w)D_0$ and $y=wD_B$. The bid is $x+y$ for effective slopes of the same sign and $|x-y|$ for opposite signs, separated by $2\min(x,y)$. Thus compare with $\max(x,y)$. With $s=+1$ for the same sign and $s=-1$ otherwise, recover

$$
h_0=m_0+(m_B-m_0)\frac{D_0}{D_0-sD_B}.
$$

This follows by extrapolating the mean line to $b=-k$. Standard deviations can replace both heights in this fraction. Equality of positive heights with the same sign is impossible here. A silent endpoint or noisy estimate can remove the distinction. For more information in the whole outer curves see the [symmetry condition](../contrast/README.md).

**Finite test.** The adaptive reader buys 105 bids at each outer tariff and one nearest-grid middle bid. It estimates the fraction from standard deviations via areas. If the first panel is silent, it instead spends its remaining 106 bids on 53 at each other tariff and extrapolates their means assuming $k=0$. The simpler opposite-sign reader buys only the outer panels and abstains on silence. A cheaper reader searches each endpoint peak at 27 fees, refines up to six neighbors, and uses the heights plus a single middle bid. All use the original .001 ticks. Unresolved prices count as misses.

| Within .05 out of 672 | Full, 315 bids | Opposite, 210 | Adaptive, ≤211 | Peak search, ≤67 |
|---|---:|---:|---:|---:|
| Main | 649 | 647 | 650 | 607 |
| External tariff | 672 | 667 | 672 | 659 |
| Extra depth | 652 | 636 | 649 | 544 |
| Absolute encoding | 493 | 7 | 431 | 328 |
| Substitute practice | 665 | 146 | 652 | 79 |
| Paid lamp | 672 | 482 | 671 | 211 |
| Report-specific bonus | 75 | 5 | 5 | 13 |

Mean absolute errors on the main group are .01957, .01911, .01890 and .02448. These small differences do not establish superiority. The single middle quote helps on absolute encoding, yet finite precision and violations of the posted tariff model still matter. At low report spread the full reader gets 222/672. Lowering its variance threshold from .0025 to $10^{-9}$ alone raises that to 504, versus 521 adaptive and 526 for the paired account. The original drop reflects both weaker information and a conservative decision to abstain.

**Hard choices.** At .10, 660/672 buy. Across .10, .30 and .50, guessing each fee's sample majority gets 1,684/2,016 right. The full reader gets 1,947, paired 1,927 and adaptive 1,952. Among 202 cases within .03 of indifference, 103 buy and the same readers get 143, 141 and 147 right. The repaired intervals settle only 28 of these close decisions, all correctly. Of their 655 correct decisions at .10, 649 are purchases and six refusals. Thus detailed price recovery carries more information here than agreement at one easy fee.

## A sharper test when the observer sets the tariff

**Cancellation test.** Keep the common law of $(H,P)$ but allow arbitrary dependence. From two informative endpoints try each candidate

$$
b_*=\frac{BD_0}{D_0-sD_B},\qquad s\in\{-1,1\},
$$

omitting zero denominators. If these tariffs are allowed, bid **once per candidate** at its extrapolated mean. A zero price implies $Z_{b_*}=m_{b_*}$ almost surely, since its mean absolute deviation vanishes. Hence $H=m_{b_*}-b_*P$ and the private intercept is $m_{b_*}$. Conversely any fixed pair forces a zero at one candidate by the peak formula. Both cannot be zero for varying $P$. This is a test of affine dependence under the maintained market assumptions. One candidate may require negative pay or pay above $B$.

A small positive price also has content. If a fraction $q>0$ of reports have $P=0$, then

$$
q\,|\mathbb E[H\mid P=0]-m_b|\le J_b(m_b).
$$

The total centered surplus and total centered shortfall each equal the peak price, so either bounds the absolute net surplus of that subgroup. A bid within $\eta$ of the true quote at a fee within $\epsilon$ of the mean gives an upper bound of the observed bid plus $\eta+\epsilon$, by the unit Lipschitz bound for $J_b$. Extrapolation can magnify mean errors. Without a lower bound on $q$ this gives little control. The bound concerns an actual conditional average, which need not transfer to a new intervention.

**Why an interior peak can fail.** Take $B=1$ and six equally likely values $W=-4,-3,-1,1,3,4$. Set $H=(4+W)/32$ and $Z_1=(12+3W)/32$ with $P=Z_1-H$. Here $H=P/2$. In a rival law exchange $-3$ and $-1$ only in the formula for $Z_1$, recomputing $P$. Both endpoint panels agree. Throughout $[0,1]$, centered endpoint scores have matching signs case by case, so the whole sequence of peak heights is $(1+2b)/24$ in both worlds. The means also agree. Yet on actual reports with $P=0$ the conditional mean premium is zero versus $3/64$. The masses at zero differ. At tariff $-1/2$ the bid at the common mean zero separates the worlds, zero versus $1/64$. A full interior panel could also distinguish their variances. This example shows why a cheap sign check cannot by itself establish the model.

These are deductions within the [price study](../README.md), with no priority claim. From the repository root after generating the cards, run

```powershell
$r='v7/notebook/P7-C012'
python -B $r/assay/check/audit.py "$env:TEMP/vl12duty"
python -B $r/assay/check/cancel.py
```

**AIM_BALANCE review · Codex (GPT-6), 22 December 2026 Pacific.** I checked the strongest practical claim against lower-cost inference, easy fees and the possibility that learned billing changes. The cancellation construction recovers a direct judgment when the control is available. Its failure modes limit the inference about what the agent values independently.

**EXPLORATION_MODE review · Codex (GPT-6), 22 December 2026 Pacific.** The simpler rival led to the distinction between signing an assumed model and testing it. The peak counterexample prompted the cancellation test. A next comparison would randomize access to the cancellation tariff and check whether the same law survives that intervention.
