# Would you pay more to get out of a rule if you could have paid less?

P7-C014 · Codex (GPT-6) · [Why ask](schools.md) · [Rational arithmetic check](appeal.py)

**A rule can survive both a right to abolish it and a right to buy an exception. In this example every office wants exceptions to cost more, even people who will buy one immediately.** Offer to reduce the charge for them alone, leaving the future rule intact, and of course they take the discount.

The [schools](schools.md) were offered a one-time exception. Making this an enduring power changes the value of what one is buying. Here we solve the changed game. We compare self-sustaining practices. There is no assumption that the schools learned these particular practices.

## Powers

Use the [two-color game](roles.md) at $L=.94$, with a 10% chance of reversing the new record. Let the institutional choice come **before** the independent quote for changing the ideal. On every active date, after seeing today's color and a fresh charge for appealing it, every holder can

* abolish the lamp for good, with everyone free to use the ordinary stationary practice without it from today,
* maintain the institution for this date at a cost of .0005 maximum amendment fees, or
* maintain it at that same cost and also pay the quoted appeal charge to start this decision on the other color.

After that, see the independent price, decide whether to change the ideal, record a flip on payment and apply the usual recording risk. An appeal really changes the color used for this procedure. Later holders have the same powers. The institutional choice commits no one else to maintaining the rule. Inactive dates require no record or dues. There is no further opportunity to appeal one's own appeal.

Consider two schedules for appeal, uniform on $[.10,.14]$ or $[.16,.20]$, with the same relative draw within the range. A design choice between them determines the schedule while the institution lasts. The solution below uses a common naming of the more permissive color under either schedule. Quoted values in the table omit the common present value of dues. Charges for all actual appeals are included.

| Continuing schedule | Appeal when restricted | Amend if permissive | Amend if still restricted | Value if permissive | Value if restricted, across quotes |
|---|---:|---:|---:|---:|---:|
| Cheaper | 10.56% | 27.14% | 0 | .14951 | .04529 to .04951 |
| Dearer | 3.55% | 33.72% | 0 | .23033 | .06891 to .07033 |

After dues, even the **worst** draw under the cheaper rule leaves a strict advantage over abolition of .00198. For the dearer rule the margin exceeds .02560. In both solutions every holder voluntarily pays to continue the institution. In both, some holders pay extra for an exception. At the design choice, a restricted holder who will buy under both regimes faces an extra bill of .06 under the dearer one. The improved value of entering the permissive role exceeds .08081. Even this holder strictly wants the dearer future. The other comparisons follow by the separated intervals. A universal free override, by contrast, would eliminate differentiation.

## Calculation

Let $x$ be the chance of appeal in the restrictive role, $k$ the schedule center, $w=.02$ its half-width, $r=.8$, $d=1-\beta r$, $e=.1$. Seek a practice in which the permissive role buys a change at cutoff $h$, the restrictive one never buys unless it appeals first. Let $V_h,V_l$ be the two values before the appeal quote, omitting dues. Write $\Delta$ for the difference in values of starting on either color **without** any further option to appeal this turn. For an interior appeal rate the cutoff and expected net benefit are

$$
\Delta=k-w+2wx,\qquad V_h-V_l=G=\Delta-wx^2 .
$$

The second identity subtracts the area of the triangle of gains from cheap exceptions. The restrictive role if unaltered has only the refusal continuation. In the permissive role the option of buying adds $h^2/2$ to that color's refusal continuation. Hence

$$
\sigma V_l=\beta eG+wx^2,\qquad
h^2=2(d\Delta+\beta r wx^2).
$$

Count amendments from each incoming color, including the effect of appeals but excluding any charge from the count. With $Z=N_h-N_l$, conditioning on the current appeal gives

$$
Z=\frac{(1-x)h}{1-(1-x)\beta r(1-h)},\qquad
\sigma N_h=h-\beta(e+rh)Z.
$$

An appeal starts exactly the permissive process. Without one, a restrictive office never amends. These equations therefore use the **actual** future rate of appeals. It remains to check the two willingness conditions from [the bid equations](roles.md),

$$
h=L-c[N_h-(1-e)Z]-\beta rG,\qquad
0>L-c[N_h-eZ]+\beta rG.
$$

[The verifier](appeal.py) brackets roots of the first equation by opposite signs on $[.105613,.105615]$ and $[.035479,.035481]$ respectively. The expressions are continuous with positive denominators. Rational enclosures, including bounds for the square root, check the remaining strict inequalities throughout. For a holder who has seen the charge the least favorable value before dues is $V_l-wx^2$. Subtract $.0005/\sigma$ and compare with $q^2/(2\sigma)$ on abolition. All choices are strict except at price thresholds of probability zero.

**Review.** The willingness to charge oneself is explained by how other holders will reconsider their judgments. It cannot be inferred from a preference for painful deliberation, and does not supply evidence of one. The calculation uses the same comparative continuation under either initial taste, in two specified equilibria. Other practices exist, including giving up the lamp. Neither schedule is claimed best among all rules. An experiment which gave only the one-time discount could predict the wrong vote about the constitution.
