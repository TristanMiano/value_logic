# A short dialogue that finds the scale of a correction

**Achievability for [T232](question_feedback.md) · P5-C004 · Codex (GPT-6)**

Let $`L=2^b`$ be the number of answer labels, $`r`$ the number of feedback bits and $`z=E[t\mid Z]`$ the customer's original forecast. We seek a reduction in the variance of $`t-z`$, which is $`s^2`$. It suffices to exhibit an updated estimate. The actual conditional mean can only improve on it.

For $`r=0`$ use [T231](private_question.md). When $`L<4096`$ the numerator in T232 is bounded by $`4096/\ln 2`$. The one-bit public construction therefore gives the required order with an absolute constant. Otherwise set

```math
       g=\min\{r,\lfloor L/4096\rfloor\},\qquad
       h=\lfloor\log_2(L/(2048g))\rfloor\ge1.
```

We can examine $`g`$ groups of $`h`$ consecutive scales in one dialogue. Their product is within absolute factors of $`(r+1)\log_2(1+L/(r+1))`$. For $`r\le L/4096`$ use $`\log_2(L/r)\ge12`$ and for larger $`r`$ both quantities have order $`L`$.

## 1. Which scales should be tested together?

Use $`J=\lceil\log_2(2/s)\rceil`$ scales, with a deviation $`x=|t-z|`$ assigned to $`a\le x<2a`$ for $`a=2^{-j}`$, $`1\le j\le J`$, including 1 at the top. At least three quarters of the total squared deviation falls in these bands. In descending scale order partition them into groups of $`h`$ consecutive bands, possibly fewer at the end. In one dialogue consider at most $`g`$ groups with their group indices equal modulo eight. Partition all groups into such dialogues. Their number is at most $`9+J/(gh)`$.

For a group write $`A`$ for its largest scale and $`a_*`$ for its smallest. Use a grid of width $`w=a_*/4`$ on the real line with an independent uniform shift modulo $`w`$. Assign each grid cell meeting the unit interval an independent fair binary mark. These choices are public. They can later be fixed by averaging over the law.

## 2. The exchange

The buyer sends one bit per group in the dialogue, the mark of the cell containing $`z`$. Working from large scales down, the auditor takes the **first** group whose mark at $`t`$ differs. If none, send a null message. Otherwise return the group and the index of the cell containing $`t`$ modulo $`1024\cdot 2^h`$. There are at most $`1+1024g\,2^h\le L`$ possible replies.

The buyer uses the midpoint with that index nearest $`z`$, breaking ties by any fixed rule. Use it only if its distance from $`z`$ lies in $`[a_*/2,3A]`$. Otherwise keep $`z`$, also the choice on a null message. Clip any final estimate to the unit interval. The index is periodic, so an error far outside the intended range could **imitate** a smaller one. We must bound the damage this can do.

## 3. Gains and errors of scale

For $`x\le128A`$ the reply from this group identifies the correct midpoint since the period is at least $`512 A`$. Its error is at most $`a_*/8`$. Whenever used it improves the estimate, since the minimum accepted move is $`a_*/2`$. In particular for $`x`$ in one of the group's bands it is accepted and reduces squared error by at least $`63x^2/64`$.

For such $`x`$, in the dialogue containing this group, the chance of an earlier group intervening is at most $`1/16`$. Indeed the nearest earlier grid has width at least $`64 A`$, and earlier widths increase by factors of at least 256. For any such grid the chance of separating the two values is at most $`x/w`$ by the uniform shift. In the intended group the two cells necessarily differ, so their marks differ with probability one half independently of earlier marks. This gives an expected positive contribution of at least $`(15/16)(1/2)(63/64)x^2`$ before subtracting any harmful moves.

Across **all** dialogues, a group can cause harm only for $`A<x/128`$. Its move is at most $`3A`$, costing at most $`6Ax+9A^2`$ extra squared error. The sum over those groups is less than $`.10x^2`$ by geometric summation. This also covers errors from a deviation below the last band. Consequently across all dialogues the sum of the expected improvements is at least

```math
       \left[\tfrac34\cdot\tfrac{15}{16}\cdot\tfrac12\cdot
                             \tfrac{63}{64}-.10\right]s^2 .
```

Select the most useful dialogue for this law, and fix good public choices or use independent public coins. Dividing by the number of dialogues proves the lower guarantee in T232. This is an existence and construction bound, with deliberately conservative constants.
