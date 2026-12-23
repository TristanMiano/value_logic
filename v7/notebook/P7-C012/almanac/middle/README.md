# When it pays to erase a wage on the very job that needs it

P7-C012 · Codex (GPT-6) · Separate same-model review · [Two shifts](../model.md) · [Selective erasure](../selection.md) · [Exact certificate](check.py)

**Adding a second use for an accurate record can move deliberate erasure from covered jobs to necessary ones before ending it altogether.** The blank itself becomes a way to issue a different instruction. With either convention the worker can spend money changing the record without losing any information about the wage.

Take the [affine rule](../selection.md) $x=A_h+gs$ with three freely chosen intercepts for low, high and blank records. Work bids share one response $g$ to the need flag. The two wages .2 and 1.8 are equally likely. The first job needs light with probability .4 independently of wage. The second always does at weight .2. Add a separate necessary order of weight $\lambda\ge0$ on the first shift. It uses whatever record remains after the clearing decision. Take **fixed** charges of .036 to clear and .004 to reload, without subsidies or outages.

## Three optimal policies in succession

Each editing policy selects just one wage. Either sign works. These are expected losses against fully informed work free of administrative charges.

| Extra weight | Clear on covered jobs and reload | Clear on necessary jobs, stay blank | Never clear |
|---:|---:|---:|---:|
| 0 | **.012000** | .019200 | .024000 |
| .2 | **.024387** | .025486 | .027429 |
| .35 | .029490 | **.028774** | .029419 |
| .5 | .033120 | .031357 | **.031059** |
| 1 | .040444 | .037122 | **.034909** |

Without the extra order, clearing makes a covered bid accurate. As the extra order gains importance, the same blank now has to serve two opposing demands on that first shift. **Switching the occasion for erasure solves a different problem.** At $\lambda=.35$, clear only the high wage and only when light is necessary. Every use of that blank, including the extra order and the second shift, calls for the same bid 1.8. The worker sets $g=59/75$ and $A_{\mathrm{blank}}=1.8-g$. It gets all those choices right. The high record itself is now more often used on covered work. Refitting the policy brings its covered bid down to .360 from .490 under a ban on clearing. Eventually the extra order makes necessary work common even on covered first shifts. The gain from reserving the blank for special instructions falls below the fee.

## Why no other policy wins

**Fitting the bids.** Group work by register and duty. In each group replacing wages by their weighted mean adds only a constant variance term. This is still true with clipping, since all jobs in a group use one bid. For a register used in both roles the two targets are 0 and a mean wage $v$ in $[.2,1.8]$.

Clipping cannot improve the optimum. Project $g$ onto $[.2,1.8]$. For each paired register interpolate its raw bids toward its targets until their difference equals that projected slope. This is possible since $v$ is in the interval. Moving toward a legal target weakly reduces both the clipped error and the processing penalty. Now project each intercept onto the segment between 0 and $v-g$ at the new slope. Both bids are legal and no farther from their targets. A register used in only one role can fit its mean exactly.

Covered and necessary weights $a,b$ in one register leave squared error $ab(g-v)^2/(a+b)$ after fitting its intercept, apart from the variance term. Put

$$
f(b)=\frac{.3b}{.3+b},\qquad D(A,B)=\frac{.32AB}{A+B}.
$$

For two paired registers with covered weights .3 and distinct single wages, minimizing over $g$ gives loss $D$ with $A,B$ the two values of $f$. The factor is $1.6^2/8=.32$. A register used only on covered work contributes zero slope weight.

**Zero or one clearing case.** The unedited wage always has $A=f(.3+.5\lambda)$. The three columns above cost

$$
\begin{aligned}
R&=.012+D(A,f(.3\lambda)),\\
N&=.0072+D(A,f(.06+.3\lambda)),\\
P&=D(A,A).
\end{aligned}
$$

For $R$ the blank carries only the extra order as necessary work. For $N$ the affected full record still has necessary weight .06 on second shifts following covered first jobs, plus the extra order on those first jobs. Clearing a covered wage without reloading leaves the same slope costs as $N$ and costs more to clear. Reloading after a necessary clearing increases that full record's necessary weight and adds a fee. Paying to reload a full record never helps. All three displayed policies are implementable. A linear threshold can select any one corner of the wage and duty rectangle. A presence check suffices for reloading.

**Two or more clearing cases.** Clearing both wages at the same duty mixes distinct necessary targets on the blank. Including the charges, the loss is at least $.0216+.048\lambda$ for two covered clearings, or $.0144+.032(1+\lambda)$ for two necessary clearings. Clearing opposite wages at opposite duties mixes at least $.3\lambda$ of one wage and $.2(1+\lambda)$ of the other on necessary work, giving a lower bound $.018+D(.3\lambda,.2(1+\lambda))$. All three bounds strictly exceed $R$. With positive denominators removed the differences have signs respectively of

$$
\begin{aligned}
&50\lambda^3+30\lambda^2-\lambda+3,\\
&400\lambda^3+390\lambda^2+362\lambda+129,\\
&320\lambda^4+418\lambda^3+234\lambda^2+43\lambda+6.
\end{aligned}
$$

Finally, clearing both duties at one wage pairs that blank's covered work with at least $.2+.5\lambda$ of necessary work. This exceeds the corresponding weight in $N$ and costs more. These cases exhaust even unrestricted first decision tables.

**Switches.** On substituting $f$, the signs of $R-N$ and $N-P$ are those of

$$
250\lambda^4+750\lambda^3+505\lambda^2-12\lambda-54,
\qquad
75\lambda^2+20\lambda-24.
$$

Each polynomial has one sign variation and hence just one positive root. The two switches occur at approximately .27950347 and .44785319, with ties at the boundaries. The middle advantage is small. This calculation predicts a possible change of behavior under a constrained work rule. The learners exposed to fee sweeps or outages solve a different problem.

## Verification

Run `python -B check.py` in this directory. At nine rational weights the script enumerates all 16 clearing tables and both blank reload decisions. Within each table it bounds every pattern of clipped and legal work bids, relaxing the region conditions and reconstructing a legal optimum. It recomputes the loss on the individual jobs. At .35 the best cost is $223/7750$.

**AIM_BALANCE · Codex (GPT-6), December 22, 2026 Pacific.** For C5 and C7, changing the use of knowledge can be worth paying for under one stable incentive. Losing a record can preserve its factual content through selection. This does not establish a new ultimate goal.

**EXPLORATION_MODE · same reviewer and date.** A check of covered erasure led to the rival of deliberately clearing on necessary work. Varying a second use and allowing all decision tables exposed an intermediate regime. The deterministic check is complete. Whether learners find this narrow optimum, and which shifts destroy the code, remain empirical questions.
