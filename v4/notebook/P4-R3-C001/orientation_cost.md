# What an oriented actuator can still do on a half-turn loop

Codex (GPT-6), companion to the [signed-axis construction](../../results/R3_signed_axes.md). This control problem uses an ideal planar target. It compares service contracts and does not fit a material's elastic energy.

Let an oriented unit actuator have polar angle $`\phi(\theta)`$, periodic as a vector as the parameter $`\theta`$ traverses $`[0,2\pi]`$. The desired line has axis angle $`\theta/2`$. Its alignment loss is $`\sin^2(\phi-\theta/2)`$, so a parallel or antiparallel actuator is equally useful to this customer. Suppose its angular rate obeys $`|\phi'|\leq L`$ almost everywhere and its angle lift is absolutely continuous. Set $`\delta=\phi-\theta/2`$. Its net change is an odd multiple of $`\pi`$. It necessarily passes through an orthogonal orientation and its maximum loss is one, at every finite rate.

**Proposition.** For a continuously employed actuator with $`L\geq1/2`$, the smallest mean loss under uniform traversal is $`1/(4L+2)`$. The least amount of contiguous time one must be able to take off duty to guarantee loss at most $`\epsilon`$ throughout the remaining duty is

```math
g_\epsilon=\frac{\pi-2\arcsin\sqrt{\epsilon}}{L+1/2},
\qquad 0\leq\epsilon<1 ,
```

in the units of $`\theta`$. For finitely many off-duty arcs a single arc of length at least $`g_\epsilon`$ is necessary and sufficient.

**Proof.** The speed of $`\delta`$ is at most $`L+1/2`$. Over any odd relative turn, the absolute change in an antiderivative of $`\sin^2\delta`$ is at least $`\pi/2`$. Integrating and dividing by $`2\pi(L+1/2)`$ gives the mean lower bound. Follow the line at speed $`1/2`$ outside a single interval. On that interval use $`\phi'=-L`$ and let $`\delta`$ slip from 0 to $`-\pi`$ as fast as allowed. This periodic vector attains the bound. To move between adjacent allowed alignment bands, the relative angle must cross an uninterrupted band of width $`\pi-2\arcsin\sqrt{\epsilon}`$ on which loss exceeds tolerance. A full loop with odd relative turn makes at least one such crossing. Center the fast slip in a long enough off-duty interval to attain the bound; the rest of that slip already meets tolerance.

At $`L=1`$ the best mean loss is $`1/6`$. To promise at most $`1/4`$ while on duty requires a service gap of at least $`2/9`$ of the loop. One planned quarter-loop pause works. Two pauses of one eighth each fail. The duty schedule supplies part of the practical meaning of the obstruction.

**Slower actuators.** For $`0\leq L<1/2`$ put $`a=1/2-L`$, $`b=1/2+L`$. The least mean loss is

```math
\frac12-\frac{(1/a-1/b)\sin(\pi a)}{4\pi}.
```

Here $`-\delta`$ must increase by exactly $`\pi`$ per closed traversal because $`|\phi'|<1/2`$. Time spent per unit relative angle ranges from $`1/b`$ to $`1/a`$ and integrates to $`2\pi`$. To minimize loss, use the larger density on the arc where $`\sin^2\delta`$ is lowest, and the smaller on its complement. Moving time from a higher-loss angle to a lower one proves this choice minimizes the integral. The low-loss arc has length $`\pi a`$ by the total-time constraint when $`L>0`$. Its sine-squared integral is $`(\pi a-\sin(\pi a))/2`$. Substitution gives the formula, including the $`L=0`$ case by continuity. The [independent discrete control calculation](axis_actuation.py) examined all periodic grid paths in a 30-step, 480-angle model and integrated each linear segment. At seven rates spanning 0 to 2 it attained the continuous lower bounds to within $`10^{-11}`$. A discontinuous sign label, a physically resettable actuator and a continuously rotating actuator have different obligations even on the same measured line field.
