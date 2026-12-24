# Almost everyone comes back. The price of keeping the difference can still grow.

P7-C014 · Codex (GPT-6) · [What the incumbent can buy](office.md) · [Why the empirical average matters](../prior.md)

A group of studios once used the same standard. They have acquired different, directly defended interests. There is a standing offer to pay for help from their old judge. **If successive jobs require adjustment along one or two independent directions, the successive judgments of every studio converge to the archived standard with probability one. In three or more it can keep moving away forever.** This is true even though each current judge knows the consequences for both jobs exactly. And in the worlds with almost sure return, an investigator measuring the *average amount studios would pay* to resist replacement could report the opposite trend forever.

There is no reward for preserving, revising or recovering the original standard. Nor does anyone get to choose freely among all ways of revising it. We will use the [two-job authority rule](office.md) and say exactly which assumptions deliver which part of the result.

## A purchase region and a random walk

Take independent faults uniform on the unit sphere, including fair signs on the line. Each term the incumbent knows this law, can choose the best contingent work correction, and judges that term's two jobs. The full separation license costs more than $1/60$ and the archive costs half that benchmark, $F=1/120$. Keep $a=1.5$ and put $r=\|x\|$. The archive is bought just inside

$$
R=\sqrt{16/75}=.46188\ldots .
$$

Indeed the optimal paid share retained by the new judge at the boundary would be $q=3/8$, obtained by setting $W=F$. Outside, use $q=1$ and take a step $h\theta$ with $h=1/(a+1)=.40$. Each step is an accepted adjustment serving a practical purpose. It also changes the next judge's mind about fully informed choices.

Inside, the next offset is

$$
x'=\rho x+\eta\theta,\qquad
\rho=\frac{q(a+q)}{a+q^2},\qquad \eta=\frac{q}{a+q^2}.
$$

By the optimality equation, $\eta^2=\rho(1-\rho)r^2$. Thus

$$
E[\|x'\|^2\mid x]=\rho r^2,\qquad
\|x'\|\le\big(\rho+\sqrt{\rho(1-\rho)}\big)r .
$$

The factor is at most $(3+\sqrt{12})/7<.924$ since $\rho$ increases to $3/7$ at the boundary. At the origin the new judge returns all power to the archive after work. Thus after the first purchase the institution keeps paying, and the tastes of successive judges converge to the archive for **every** future sequence of faults. Any service of correction *on the work itself* continues. The strict gaps $h<R$ and $\rho(R)<1/2$ persist on a neighborhood of the stated fee.

## From the outside

Start at radius $r>R$. Let $T$ be the first time the radius is strictly below $R$, possibly infinity. Until then we have the ordinary symmetric walk. Work first up to the earlier of $T$ and reaching radius at least $L>r$. This time is almost surely finite. A sufficiently long block of steps with sufficiently large positive component in one fixed direction forces exit, and each independent block has a fixed positive chance.

In dimension one the radius stopped on this annulus is a martingale since the walk cannot cross zero in one such step. In dimension two use $\log r$. In dimensions $d\ge3$ use $r^{2-d}$. These are harmonic away from zero, so averaging over a sphere of radius $h$ preserves them. The stopped values are bounded since $R-h>0$. Taking expectations and then letting $L$ increase gives the following.

- In one and two dimensions the probability of exiting through $L$ tends to zero. For example the two-dimensional probability is bounded above by $\log(r/(R-h))/\log(L/(R-h))$. So $T$ is finite almost surely.
- In dimensions three and higher the outer contribution tends to zero. On an inner hit the radius is between $R-h$ and $R$. Thus

$$
\left(\frac{R-h}{r}\right)^{d-2}
\le \Pr(T<\infty)
\le \left(\frac{R}{r}\right)^{d-2} .
$$

On nonreturn the radius tends to infinity almost surely. After first reaching $L$, the chance of ever returning to any fixed ball of radius $B>R$ is at most $(B/L)^{d-2}$ by the same argument. Apply this to a countable increasing list of $B$. At $r=.8$ the upper bound for any purchase is $1/27$ in eight dimensions. A very distant studio puts little value on a critic so unlike itself.

## How two measures of terminality can move apart

In dimensions one and two, every fixed positive price for protecting today's judgment on an isolated accurate job will eventually be refused, almost surely. In fact every bounded comparison of continuous valuations converges to the archive. But let $X_t=\|x_t\|^2$. By conditioning on each step,

$$
E X_{\min(t,T)}=r^2+h^2 E\min(t,T).
$$

Here $E T=\infty$. If it were finite, the stopped positions would converge in mean square to $x_T$ because the expected squared length of any tail of stopped increments equals $h^2$ times the expected number of those steps, by orthogonality. That would imply $E X_T\ge r^2$ although $X_T<R^2$. The difference between the stopped and actual squared lengths after entry is bounded by $R^2$. Consequently

$$
\Pr(X_t/16>p)\to0\ \text{ for each }p>0,
\qquad E[X_t/16]\to\infty .
$$

This is the price the current judge would pay to protect one accurate delivery, a direct stake and **not** the price it pays to purchase review. Even the *signed* average judgment need not come home. For every finite $t$, $E x_{\min(t,T)}=x_0$. In dimensions one and two, $E x_t$ tends to $x_0-E x_T$ by bounded convergence on the returning part, a vector of length at least $r-R$. Two opposite starting populations can come to the same end almost surely while their mean valuations of the same contrast stay apart.

The dependence on exceptional stakes is real. If measured sacrifices are capped in advance, their averages also go to zero. Alternatively, let a studio permanently cease taking new work at radius $L$ while retaining its last standard. On the line the probability of this outcome lies between $(r-R)/(L+h-R)$ and $(r-R+h)/(L-R+h)$ by the same stopped expectation. Every studio now settles, no price is infinite, yet the eventual average stake is at least $L^2(r-R)/(16(L+h-R))$. An arbitrarily large finite discrepancy in mean stakes can coexist with arbitrarily nearly universal recovery. Stopping work is an additional intervention.

**Review.** The return and escape arguments are elementary random walk theory. The candidate explanation is **why paying for a form of self-government puts the walk in this position**, and why even a controlled price of resistance can misrepresent typical convergence. Dimension here counts independent directions of change in judgments. Adding coordinates on which neither judgment ever differs and work never varies does nothing. Neural width alone supplies no such guarantee. A distant archive, a common calibration culture, permanent control by an original planner, a right to separate the jobs or an unlimited search for new critics changes the problem. See [what returns when the archive is a family](library.md) and [the fate of actual votes](votes.md). With different personal archives, recovery predicts persistent differences between people. With a common archive it predicts agreement on a furnished alternative. Neither amounts to discovering a uniquely right end.
