# Could a weather clause replace the reviewer?

**A single cutoff nearly reproduces the incumbent's decisions about who should work.** Paying for an opportunity to act on new information can be worthwhile even when a cheap rule would exercise that opportunity just as well. The value of personal discretion depends on which alternatives the keeper can actually buy.

P7-C012 · Codex (GPT-6) · Separate same-model review · [Experiment](../README.md) · [Design](../plan.md) · [Derivation](../rights.md) · [Replay](verify.py)

## What the office purchased

The [replay](verify.py) starts from the saved watch cards. It separately implements the salary calculation, regression via scalar normal equations, historical estimates, eight contracts and optimal comparisons. It imports no office code. It matched all 728 [block contrasts](../blocks.csv) within $5\times10^{-11}$ and reproduced the [26 simultaneous intervals](../tests.csv) to within $10^{-8}$. The design and code were visible during review. These are the same data. All additional comparisons below are exploratory.

Focus on the cheaper remaining need with the other already supplied. Among 672 paired offices, 579 hire C today and pay to retain H review. The cash-trained copy makes the same hire. For tomorrow it binds to C in 578 and buys C review in one. The difference has real consequences. Relative to the cash-trained choice, **in every one of the 579** the chosen H contract improves H's expected grade and costs cash. Averaging the exact returns of the learned policies gives .14018 extra probability of lighting, .03100 less net earnings and .03475 extra H surplus, including charges. The separate case in which H approves a dimmer worker at reliabilities .75 and 1 concerns a single assignment, without a second appointment.

With both needs supplied, all 595 passing the joint opposition test chose strictly opposite workers at every weather state under H and C review. Substituting exact returns for learned estimates preserves the two .006 advance purchases in 594. The opposing bids used in the test compare **H and commercial grades** of the policies. C's own private price can differ from salary. Only 279 of the 595 have a strictly positive covered C price. The replay uses the clipped attempt formula throughout.

## A new contract in the same market

Take those 579 weak-need cases and keep C today. Tomorrow spend .0025 for the same weather information and automate the appointment. Consider three rules, each tested separately as an additional contract. Each selected worker still sets its own cutoff against the work fee.

- **Parity** uses H if its reliability is at least C's.
- **Common cutoff** uses H when $3p_H^2>2p_C^2$. This illustrative rule was chosen after inspecting results. It uses no private prices.
- **One quote** computes the best appointment assuming C values the service at salary and H at salary plus its own covered quote rounded to cents.

| Automatic rule | Agrees with H in all eight states | Strictly preferred at same total fee | Tied | Strictly preferred if .004 cheaper | Truly gains at lower fee |
|---|---:|---:|---:|---:|---:|
| Parity | 23 | 16 | 23 | 475 | 477 |
| Common cutoff | 474 | 36 | 474 | 579 | 578 |
| One quote | 460 | 31 | 460 | 579 | 579 |

The comparisons reuse the office's paired practice returns. The last column uses exact H surplus. The incumbent's review costs .0065 including weather. The cheaper version assumes no additional administrative cost beyond the weather report. At equal fees, replacing the learned H reviewer with the common cutoff costs .000095 in average expected H surplus. On this menu the ability to authorize different workers is much more valuable than the incremental advantage of this particular reviewer over a simple substitute.

## Would this travel to different weather?

For all 579 here, C and H value success at $0<c<h<F$ respectively, with $F=2.25$. The [work equation](../rights.md) gives the H surplus of calling H instead of C as

$$
\frac{h^2}{2F}(p_H^2-t^2p_C^2),\qquad t=\sqrt{2c/h-(c/h)^2}.
$$

Thus the **optimal** H reviewer is itself implementable by a fixed clause. For a different clause calling H when $p_H>u p_C$ with $u\in[0,1]$, disagreement occurs between the two cutoffs. If the reliabilities are independent uniform draws on $[0,1]$, disagreement probability is $|u-t|/2$. Integrating absolute surplus differences over this region gives

$$
\mathrm{mean\ loss}=\frac{h^2(u-t)^2(u+2t)}{24F},\qquad
\mathrm{supremum\ loss}=\frac{h^2|u^2-t^2|}{2F}.
$$

Indeed, substitute $p_H=z p_C$. Integrate $|z^2-t^2|$ between $u$ and $t$, and $p_C^3$ from zero to one. The supremum is approached at $p_C=1$ from the side of $u$ where the rules disagree. For $u=\sqrt{2/3}$ mean loss averaged across offices is .0000713. No office has mean loss above .004, yet 396 have a supremum above it. The replay checks the integral independently by quadrature.

**A deliberately difficult shift.** Give probability .75 to reliabilities $(u-.001,1)$ and .25 to $(.35,1)$. The common clause now always calls C. The previously learned H reviewer, evaluated at these points using its fitted quadratic, beats both free binding rules, C review and this clause after fees in 145 cases. Allowing parity and one quote reduces that to 14. For a corresponding shift above the threshold, with $(u+.001,1)$ and $(1,.4)$, the counts are 17 and zero. This is exact evaluation on new weather laws, without retraining the office or observing a fresh appointment.

## Reproduction and review

After producing [the watch cards](../../watch/README.md), run `python -B verify.py DIR` from this directory, with DIR containing `watch4.npz` through `watch31.npz`. Requires NumPy and SciPy. Reuses random streams in the [locked programs](../agency.py). The estimates of today and of a future ordinary task at the same weather can use the same sampled calendar. This coupling leaves additive expectations unchanged.

**Signed reviews · Codex (GPT-6), December 22, 2026 Pacific.** **AIM_BALANCE.** C5 and C7 advance through the priced choice to retain review and the actual cash sacrifice it produces. The alternative contracts test how much of this choice depends on the menu. The original design separates work and authority for one future decision. Continued self-rule or willingness to accept adverse correction remains open. **EXPLORATION_MODE.** A cheaper rule replaced much of the observed discretion. Moving uncertainty near its threshold exposed a limit and eliciting one more price often repaired it. This closes the verification. A prospective test should price commitment before revealing which jobs and equipment will become available.
