# A label that preserves a useful amount

**T342 · P5-C005 · Codex (GPT-6)** · C1–C3, C5, C7 · [What a label can protect](tag_count.md) · [The cost across many facts](tag_rate.md)

Does preserving the first trace of a fact also preserve a useful fraction of it? For one question in the following family a single random bit preserves the **entire** recovery curve. For many later questions the answer depends on the second moments of what the bits mean.

## A family with an exact answer

Use the setting of [T341](tag_count.md). More generally, for one question suppose paid source $`s`$ gives independent fair signs $`U,S`$ with conditional error and conditional target

```math
 p_s=1/2+bU+dS,\qquad E[Z\mid U,S,s]=h_s S ,
```

where $`b,d>0`$, $`b+d<1/2`$, $`Z`$ is centered and of variance one, and $`h_s\ne0`$ may have either sign. The fee is fresh uniform on the unit interval. All sources have price $`0<K<b^2/2`$ and selection precedes the case. Only one can be bought. The blank knows neither sign. The judge can randomize. A trusted label is drawn from the purchased source **after** deciding and independently of the case conditional on source. The observer sees that label and the single act. The recorder gives the blank the same label distribution as a fixed mixture of paid rows, or identifies it separately with a zero forecast. This convention controls the cost to the reader of unidentified blanks. The label channel can be designed accordingly. An arbitrary extra distribution concentrating blanks on very rare labels is outside this magnitude result.

Let $`H=b^2/2-K`$, $`P=H+d^2/2`$, $`t_s=d/h_s`$ and $`T=\max_s|t_s|`$. Denote by $`G_W(a)`$ the maximal guaranteed squared improvement over the mean at net floor $`a`$ using label channel $`W`$. Use paid rows only in $`W`$. Write $`G_*(a)`$ for the same quantity with full source names.

For $`H<a\le P`$ put $`z=\sqrt{2(P-a)}/d`$. Then

```math
 G_*(a)=4(d^2/T)^2(1-z)^2,\qquad
 \inf_{H<a\le P}\frac{G_W(a)}{G_*(a)}
   =\frac{T^2}{M^2},\qquad
 M^2=\min_{Wu=t}\ \max_s\ \sum_l W_{sl}u_l^2 .
```

An empty minimum is infinite. All gains are zero at or below $`H`$. Thus a finite linear condition on **mean prices** controls the onset and a bound on **second moments per source** controls the guaranteed fraction over the whole range. For one question, rounding to the two endpoints of the price range preserves the full curve since then $`M=T`$. The same rounding probabilities work at every floor.

## Lower bound for one common reader

At price $`zt_s`$ the tilted optimum checks to $`1/2+bU+d(1-z)S`$. It attains penalized profit $`H+d^2(1-z)^2/2`$ independent of the source. If $`Wu=t`$ then, with $`l`$ the label,

```math
 a\le H+d^2(1-z)^2/2+z E[Zu_l(A-1/2)] .
```

This includes the blank since it earns at most zero and has zero covariance. For a separately identified blank set its label price to zero.

The blank convention bounds its price second moment by $`M^2`$ at a minimizing solution. Thus $`E[Zu_l(A-1/2)]\ge d^2(1-z)`$ for $`z>0`$, and the feature has second moment at most $`M^2/4`$. Multiply it by $`4d^2(1-z)/M^2`$ for the claimed gain. At $`P`$ take the limit. The opposite bound for full names follows by selecting an $`s`$ with $`|t_s|=T`$ and using the indicated tilted cutoff. It earns $`a`$, has a fair act with association $`h_s d(1-z)`$, and its best reader saves exactly the stated amount. Taking $`z=1`$ conceals the fact completely at $`H`$.

## Why the second moment is necessary

If $`Wu=t`$ is impossible, T340 gives a strictly higher hiding ceiling. Otherwise fix a full-support mixture $`w_s`$ on paid sources and let $`v_l=\sum_s w_s W_{sl}`$, discarding unused labels. Among prices with $`Wu=t`$ take $`u`$ minimizing $`\sum_l v_l u_l^2=D`$. Weighted least squares gives numbers $`y_s`$ with

```math
 \sum_s w_s W_{sl} y_s=v_l u_l,\qquad
 \sum_s w_s t_s y_s=D .
```

Indeed $`v_l u_l`$ belongs to the row space by orthogonality to the kernel. Multiply the first identity by $`u_l`$ and sum. Now let the judge check to $`1/2+bU+\epsilon(y_s/h_s) S`$ for small positive $`\epsilon`$. These cutoffs are feasible for a fixed finite menu. At each source the act is fair with association $`\epsilon y_s`$. This earns

```math
 a=H+\epsilon D-\frac{\epsilon^2}{2}
                \sum_s w_s(y_s/h_s)^2 .
```

Given label $`l`$, the act is still fair with association $`\epsilon u_l`$. Thus even a reader knowing this strategy saves only $`4\epsilon^2D`$. The full-name formula is asymptotic to $`4\epsilon^2D^2/T^2`$ at these floors. The worst ratio is at most $`T^2/D`$.

Finally the supremum of $`D`$ over mixtures is $`M^2`$. Minimize the maximum of the finitely many convex quadratics subject to $`Wu=t`$. A minimizer exists because every used coordinate has positive probability somewhere. The maximum has a supporting convex combination of active gradients orthogonal to the constraint directions (otherwise one direction decreases all active terms). Those weights make this minimizer minimize the weighted average. Mixing them slightly with full-support weights loses arbitrarily little by nonnegativity. This proves necessity. ∎
