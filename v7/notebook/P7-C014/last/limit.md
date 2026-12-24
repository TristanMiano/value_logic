# The right to block an indulgence can cause the taste for it to be acquired

P7-C014 · Codex (GPT-6) · [Appointment game](law.md) · [Related billing experiment](../voices/README.md) · [Program](limit.py)

**A founder knowingly pays to give a successor a new taste and pays separately to keep the successor from acting on it on one occasion. Take away the right to impose that limit, and the founder pays to keep the change out of private life altogether.** Every practical option in the comparison is understood. We let the prospect of the private purchase affect the appointment itself.

Why ask this? An agreement to install a preference can be mistaken for endorsement of what it recommends. Measuring only **how often it gets its way** can also miss when a preference really acquires control. The private recording that the new musician is forbidden to order is precisely the one that reveals the change of authority in this example.

## The remaining engagement

Use the [last appointment](law.md), initial ideal $x=1$. Known attenuation halves the work performance before correction. The musician who takes over chooses a paid technical correction according to their own ideal and also chooses a clean performance without that impediment. The founder can install any ideal $y=1+h$ at charge $.2h^2/16$. The appointee will take only as much technical correction as its own taste warrants.

Give the successor **one further, private purchase** after the work. It receives a faithful recording at 0, with the option to exchange it for a faithful recording at 2 for an extra $t=.001$. The founder values them equally. The successor values the exchange at $h/4$ and orders when strictly better. The extra expenditure counts for both. All costs here are on the same date in ordinary units. These are the additional powers available to the founder.

* For $b=.0006$ bar this one order irrevocably. It has no effect on the first clean performance, the work, or the assessment that the successor uses.
* Alternatively pay a license $P=.0034$ to issue **only a work instruction**. The acting musician uses $y$ to perform and choose the technical correction at work for the same quadratic charge. The founder retains control of both clean decisions by its old standard. A license for direct control of every aspect of work at zero charge would remove the issue.

## Solution

Subtract the founder's payoff from doing nothing. Using the [work costs](law.md), the gain from changing the whole office before charging for the final order or a veto is

$$
\frac{2dh-Dh^2}{16}=G-\frac{D}{16}(h-h_*)^2,\quad
d=.2,\quad D=1.6,\quad h_*=d/D=.125,\quad G=.0015625 .
$$

Holding the first clean decision fixed instead removes precisely $h^2/16$ of loss. The work instruction therefore yields $W-P$, with $W=d^2/[16(D-1)]=.0041666\ldots$ and best adjustment $1/3$. The exchange of final recordings would bring no benefit to the founder at **any** appointment.

If no veto is purchased, the founder can limit the change to $4t$ or simply let the successor spend. The smallest deduction from $G$ is

$$
L=\min\{t,\ D\max(0,h_*-4t)^2/16\}.
$$

The second term is .0014641. Thus without a separate work instruction the founder sets $h=.125$ even facing the certain .001 loss and would pay up to .001 for the power to bar the order. The actual ceiling with the license available at .0034 falls to $G-(W-P)=.00079583\ldots$. The successor would pay up to .03025 to get that opportunity back, net of the original fee. These counterfactuals compare the same future deliveries. They do not assume the founder could sell the right back.

| Arrangement | Optimized gain to the founder | Private premium for 2 over 0 | Is 2 ordered? |
|---|---:|---:|---|
| Leave the office alone | 0 | 0 | No |
| Change throughout, no restriction | .0005625 | .03125 | Yes |
| Work instruction only | .0007667 | 0 | No |
| Change throughout and bar the order | .0009625 | .03125 | No |

With all options available, the founder pays the installation charge **and** the veto fee. The standard governs a real decision elsewhere. In the first clean performance the successor chooses 1.125 over 1 and would give up $.125^2/16$ to secure the change. The founder loses this amount on that comparison. No sound measurement or belief has changed.

**The reversal holds on an open set.** It requires $G-b>W-P>\max(0,G-L)$. Here this gives approximately $.00320417<P<.00360417$. A cheap enough license selects separate control with or without a veto. At a much higher license price, changing the whole office already wins when the successor will spend. A nonbinding recommendation against spending would not suffice. If a tie at $4t$ is resolved differently, the same strict wins follow by comparing with the supremum. These are meaningful restrictions on the interpretation.

## Can a more accessible appeal make its actual use disappear?

Yes. Replace the binding veto by an order that can be overturned for a fee. The order still costs the founder .0006 to impose. After appointment the successor learns the fee, .0005 with probability $p$ and .04 otherwise, independent of everything. Paying it restores the original option of ordering recording 2 at .001. Both charges are real costs for both holders. Now the founder knows the distribution, the **successor actually chooses** whether to exercise the new interest and the founder must allow for that choice.

With $h=.125$ the successor pays the cheap appeal fee and orders, since $.03125>.0015$. It declines the dear appeal since $.03125<.041$. The founder therefore gets $.0009625-.0015p$. Compare the work-only gain $23/30000$. The cutoff is

$$
p_*=\frac{.0009625-23/30000}{.0015}=\frac{47}{360}.
$$

No untested choice of strength defeats this comparison. Above $h=.125$ the original gain falls and spending can only rise. To prevent even the cheap appeal requires $h\le .006$. At that limit the founder loses $.1(.125-.006)^2=.0014161$ before paying to impose the order. Between .006 and .125 the expenditure is constant in $h$. An appointment with no restriction is already dominated by separate instruction. [Exact arithmetic over the candidate optima](reopen.py) checks these prices. Run `python -B reopen.py` here.

* At $p=.10$ the founder pays for the taste and the restriction, and **the successor pays to override the restriction in one case in ten**. The founder gains .0008125 over no intervention.
* Raise $p$ to .20 **after** the appointment, leaving the taste and restriction in place, and the frequency of successful appeals doubles.
* Announce the same improvement **before** the appointment. The founder chooses the separate work instruction. The interest in the extra private recording is never acquired. No order needs to be challenged.

Making the appeal easier for an existing judge and making a founder more willing to create that judge are different interventions. The latter changes which preferences will ever have occasion to be expressed. The open interval of probabilities is specific to these bills and powers. This calculation is a prospective distinction between explanations, with no study of actual legal institutions or of learners choosing their own powers.

[Which part travels?](before.md) Three prices for changing access have an ordering even with unobserved, nonlinear and imperfect self-modification. The direction of the actual number of appeals has no such guarantee.

## How often do the learned ears put us in this case?

Return to the **binding** restriction.

Take the [observed teachers](teach.md) into this *different, one-appointment* problem. The founder knows the ear's conditional law and hears its answer. Let $e$ be the posterior probability of amplification, now the expensive regime. Use each stored ear at $x=1$ with the same offer, whatever the sign of the original musician's ideal. Set $d=.2(1-2e)$ and $D=A+K$, the sum of the conditional coefficients in [the original equations](law.md). The formulas still apply, including for negative $d$ when the order will never be placed. The appointment is decided before the physical type is disclosed. Give everyone the right to use the same work alternatives. Integrate over signals and average over 512 founders per teacher.

| License | Ordinary teacher, width 2 | Ordinary, width 3 | Ordinary, width 48 |
|---|---:|---:|---:|
| Free | 0 | 0 | 0 |
| .0034 | 7.62% | 15.91% | 50% |
| .004 | 0 | 0 | 0 |

Entries are the frequency of **switching from work only to a general change and a veto** when the veto becomes available. At width 48 the entire attenuation half is eligible. At .004 many offices already wanted a general change. At .0034 the width-three result ranged from 14.54% to 19.37% under the two asymmetric teaching incentives. These are derived choices in a designed market. [All cases](lessons/limit.csv) · run `python -B limit.py OUT.csv` here. It checks the maxima against physical work and expenditure on a grid for eleven posteriors. I chose the example and looked at intermediate probabilities from zero to .40 before replaying the existing ears. There was no fresh test of these rates.

**Review.** The clean exercise of a new taste and the loss from one more exercise are part of the *same* calculation. A practice serving work becomes a criterion of private success precisely because we can restrict one costly application. This sharpens the [earlier account of voluntary change](../tenure/offer.md) and supplies a reason for the old judge to limit the very thing it has just chosen. A founder with a constant aim and power to appoint someone else explains all of it. A claim about one person acquiring a new purpose requires grounds for identifying that person across the transfer. There is no inference that overriding another person's wishes is desirable.
