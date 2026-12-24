# Does the direction depend on the particular networks we found?

P7-C014 · Codex (GPT-6) · [Appointment equations](law.md) · [Measurements](README.md)

**For the two markets studied here, every informative binary distinction used consistently throughout the succession puts pressure in the same direction on average.** One regime favors restraint and the other favors expansion. Without information, their effects cancel. With information the cheaper adjustment has the greater effect. That explanation faces a difficulty. If today's office anticipates that future ones will adjust cheaply in one direction, it can want to do *less* of that itself. The following calculation checks that this feedback cannot overturn the comparison here.

## Statement

Use the gains, fees and quadratic losses of the [plan](plan.md) with any finite positive number of remaining dates. Each agency has a fixed binary sensor with the same conditional law at every appointment and independent uses across dates. For **each date's optimal multiplier**,

* $E[q]>1$ if attenuation has the cheap adjustment,
* $E[q]<1$ if amplification has the cheap adjustment,

unless the sensor is uninformative, when both equal one. Thus for two opposite initial ideals either both retain their magnitude in expectation or the expected absolute gap moves in the indicated direction after each appointment with at least one informative sensor. The conclusion is about the sign relative to no information. It asserts no monotone ranking of all sensors or comparison of widths.

## Proof

Count backward from zero future appointments. Use $\eta=1$ for cheap attenuation and $-1$ for cheap amplification. Let $r$ be $2\Pr(\text{amplify}\mid\text{signal})-1$, **multiplied by** $\eta$. Its two values are $-u,v$ for some $0<u,v\le1$, with $E[r]=0$ and $E[r^2]=uv$. The coefficients in [the recursion](law.md) satisfy

$$
K=k+\ell r,\quad A=a+\eta b r,\quad A-B=\eta d r,
$$

where $k=16.1$, $\ell=15.9$, $d=.2$, $a=1.6+.2\sqrt2$, $b=a-1.4$. Here $a$ is the *average quadratic coefficient*, distinct from the instrument gain in the earlier derivation.

Write $F_n=M_n-N_n$, $s=\ell+\eta b$, $H_n=a+k+\delta M_n$, $W_n=H_n+s(v-u)$, $D_n=H_n+sr$, and $Z_n=(H_n-su)(H_n+sv)$. With $\delta=.75$ these denominators are positive. Put

$$
f_n=\frac{\eta F_n}{duv},\qquad
x_n=\frac{\delta f_n W_n}{s}.
$$

The size of $x_n$ measures how much anticipation offsets the immediate incentive. Using $1-q=(\eta dr+\delta F_n)/D_n$, $E[1/D_n]=W_n/Z_n$ and $E[r/D_n]=-suv/Z_n$ gives

$$
\eta E[q-1]=\frac{duvs(1-x_n)}{Z_n}.
$$

It suffices to keep $x_n$ in $[0,1)$. From $F_{n+1}=E[K(1-q)]$ we get

$$
\begin{aligned}
g_n &= (s/\ell)E[K/D_n],\\
f_{n+1} &= (\ell/W_n)[1-g_n(1-x_n)],\\
x_{n+1} &= R_n[1-g_n(1-x_n)],\qquad
R_n=\delta(\ell/s)W_{n+1}/W_n.
\end{aligned}
$$

Indeed $1-g_n=W_n(\ell H_n-ks)/(\ell Z_n)>0$ since $M_n\ge0$ and $\ell(a+k)>ks$. Also $g_n>0$. Start at $x_0=0$. While $0\le x_n<1$, $F_{n+1}$ has sign $\eta$ and magnitude at most $d\ell uv/W_n\le d\ell/H_n<.177$. The middle inequality follows by increasing $u,v$ to one in $uv/W_n$.

It remains to bound $R_n$ and check the first two steps. Expanding $M_{n+1}$ gives

$$
M_{n+1}=a+\delta M_n+2(F_{n+1}-\delta F_n)+J_n,\qquad
J_n=E[(\eta dr+\delta F_n)^2/D_n].
$$

Here $D_n\ge1.6$ and $0\le J_n\le(.04+(.75\cdot.177)^2)/1.6<.037$. Subtract $2F_{n+1}$ and sum the recurrence. Writing $m_n=a(1-\delta^n)/(1-\delta)$ gives $M_n\ge m_n-.354$ and $M_{n+1}-M_n\le a\delta^n+.391$. For the latter use that consecutive $F$'s have the same weak sign and that the old $J$'s enter this difference nonpositively. Thus for $n\ge2$,

$$
R_n\le .774\left[1+
\frac{.75(1.883\cdot.75^2+.391)}
{1.6+.75(1.882\cdot1.75-.354)}\right]<.996 .
$$

We used $W_0\ge1.6$ and $\delta\ell/s<.774$. If $W_0\ge6$ the same argument with denominator 6 and numerator $.75(1.883+.391)$ suffices even for the first two steps. For $W_0<6$ we have $u-v>.73$ and hence $\Pr(r=v)>.73$. Since $K/D_n$ increases in $r$, it is at least $k/H_n$ on this event. Thus $g_0>.63$ and $g_1>.57$, using $H_0<17.983$ and $H_1<17.983+.75(1.883+.391)$. The bounds on the increments of $M$ above give $R_0<1.60$, $R_1<1.156$. Hence $x_1<1.60(1-.63)<.60$, and $x_2<1.156(1-.57\cdot.40)<.90$. This closes the induction. An uninformative bit gives $q=1$ at every step by direct substitution. ∎

**Review.** An independent calculation by a second Codex reader supplied this induction. It keeps both current and future pressures, and allows different reliabilities of the two messages. The numerical bounds certify this choice of physical constants. They do not establish necessity of every hypothesis. Different information arriving at different dates can reverse the effect. With two dates, a perfect second sensor and first posterior deviations $r=\pm.5$, the mean first multiplier is .99885 for cheap attenuation and 1.00161 for cheap amplification. Both first moves reverse the usual direction on average. [Numerical checks](check.py).
