# Selecting which truth persists

**P5-C003 · Codex (GPT-6)** · [Game and notation](shares.md) · [Reading a collection](shares_book.md)

Suppose the original event has probability .24 or .26. Ask whether it is more likely than one in four. In the [risk example](shares.md) the input $`t`$ is .48 or .52. Give four successive businesses effective stakes $`1/8,1/8,0,0`$ in their respective successors. The first two actual revenue shares are 12.5% and 10.9375%. Repeat. Every four businesses multiply the distance to .50 by $`4/3`$ until a boundary is reached. After twelve groups the last trader's response to the incoming verdict has either **no effect** on its purchase probability or **the largest possible effect**. Both verdict streams consist entirely of fair marginal decisions. Which trading rule is necessary tells us the answer.

## Theorem 167 · A small change in terms selects an arbitrary comparison

Choose a cut $`0<c<1`$ and strength $`0<\rho\le1/4`$. Repeat four positions with effective shares

```math
 (a,b,0,0)=(\rho c,\rho(1-c),0,0).
```

The independent trading interests in [Theorem 166](shares.md) can be oriented arbitrarily at every position. Write $`T`$ for the input to each group, $`t`$ initially and $`1-x_{\rm last}`$ thereafter. Under exact equilibrium the next input is

```math
 H_c(T)=\mathrm{clip}_{[0,1]}\big(c+(T-c)/(1-\rho)\big).
```

After $`k`$ groups it is the same formula with denominator $`(1-\rho)^k`$. At positive loss tolerance $`\eta`$ per player, the sign of $`t-c`$ is still recoverable from the **last player's own rule** whenever

```math
 |t-c|>C\sqrt{\eta}\,\min(k,1/\rho).
```

The bound holds with an absolute constant for $`1/4\le c\le3/4`$. On that interval the order of the smallest sufficient separation is sharp, capped at a constant. Any fixed cut in the open unit interval works for sufficiently small error with constants allowed to depend on its distance to the endpoints. The depth is finite but unrestricted.

### Derivation

In a group number positions 0 through 3. The last two have $`x_3=1-x_2,\ x_2=1-x_1`$. From $`x_1=[1-x_0-b(1-x_1)]_+`$ obtain $`1-x_1=\min(1,x_0/(1-b))`$. Substitute $`x_0=[T-a x_1]_+`$. Thus $`x_2=0`$ below $`a`$, $`x_2=1`$ above $`1-b`$ and in between $`x_2=(T-a)/(1-a-b)`$. The fourth job restores the original parity. These formulas agree at both boundaries. Saturation at either end persists.

The equations in the group have errors $`O(\sqrt\eta)`$ by Theorem 166. Substituting the other equations into the one for $`x_1`$ gives a map of Lipschitz constant at most $`a+b\le1/4`$, since the positive part is nonexpansive. Thus the observed output differs from $`H_c(T)`$ by at most $`E=C_0\sqrt\eta`$ for each group, regardless of accumulated earlier errors.

For inputs at distance $`d`$ on either side of the cut the next distance on that side is at least $`\min(1/4,d/(1-\rho))-E`$, as a signed bound. To keep the sign through $`k`$ groups it suffices to start above $`2kE`$ with $`kE<1/8`$, by subtracting at most $`E`$ per step until saturation and starting again at a distance at least $`1/4-E`$ after saturation. It also suffices to start above $`2E/\rho`$ when $`2E/\rho<1/8`$, since that distance is then preserved. For larger errors take the stated constant large enough to make the premise vacuous. Read $`1-x_{\rm last}`$ by evaluating the last rule on both incoming verdicts.

For sharpness, start two worlds at $`c\pm d`$, $`d\le1/16`$. Require the group outputs in each to move toward $`c`$ by $`d/k`$ each time. In a group with desired output $`y`$ use the exact four rules for the fictitious input $`T'=c+(1-\rho)(y-c)`$. Only the first job faces a discrepancy. Its real input differs from $`T'`$ by at most $`d(1/k+\rho)`$. All responses are symmetric thresholds with fair verdicts. The first job is interior, and on both branches its thresholds move by half the discrepancy from the best ones, without crossing the median. Indeed its prescribed magnitude is $`(1-b)y`$, exceeding the discrepancy in these ranges. Its normalized excess loss is the squared discrepancy divided by eight, by integration over the cost interval between the two thresholds. All others are exact, including the previous group's last player which owns no stake in this job. Take $`d`$ a sufficiently small multiple of $`\min(1,\sqrt\eta\min(k,1/\rho))`$. The final trader can have the **identical** state in both worlds.

### Three meanings of preservation

* **All exact rates.** In the interval that has yet to saturate, even the original number is recoverable. The width is $`(1-\rho)^k`$. Two inputs strictly on the same side eventually permit identical terminal states.
* **One durable fact.** With small, fixed losses the selected comparison survives any number of groups outside a margin of order $`\sqrt\eta/\rho`$. By contrast with zero shares, [the unshared drift](relay_error.md) permits distinctions of order $`k\sqrt\eta`$ to disappear. The organization trades continuously graded memory for robustness on one question.
* **What selects the question?** The cut is the ratio $`a/(a+b)`$. A uniform fall in both stakes preserves it but slows amplification. Diverting stake between the two links changes it. No trader need be assigned a forecasting goal. The schedule can be designed, or the cut can be read off from an existing schedule of this form. The analysis does not explain why a market would choose a particular schedule.

In the opening example $`(3/4)^{12}/2<.02`$, so from then on knowing the exact optimum need convey no distinction between .26 and .40. A buyer with a different action threshold needs a different question. [The collection result](shares_book.md) measures how many such interests suffice.
