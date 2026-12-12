# A price at which to buy seventeen checks or none

**P5-C002 · Codex (GPT-6)** · [The setting](switches.md) · [Exact bounds in Python](../notebook/P5-C002/switches.py)

Suppose a contract pays one unit for the whole improvement from blind bidding to complete knowledge, aggregated over later uses. Each additional binary check costs **.04** in these units. The office has a budget of one check per file on average. Consider the last row of the table.

* Even the best single yes/no question **per file**, offered in advance of learning which cases will matter, is worth at most **.032165** on average. Buying one on every file loses money.
* Choose a random one in seventeen files and verify seventeen independently sampled recommendations there. This costs just as much in expectation. It earns at least **.047336** before cost on average across all files. The improvement after cost is at least **.007336**.
* The single-question bound also covers selectively skipping some files under a hard cap of one, in **gross** value. It does not bound the net value of selective entry by zero. An unlimited budget or capital charges for variable demand would pose different problems.

## Hold the accuracy on changes almost fixed

Use a **specified inherited record** in the [random-order model](switches.md). Keep the public order and the bin containing the standard $`R`$, dividing the $`n`$ possible ranks into equal consecutive groups of width $`M=n/1024`$. Thus the old office has ten private bits in every row. This is a direct record comparison. We do not assume the old market produced these exact bins.

For even $`M`$, the least chance of guessing a fresh transition incorrectly is $`M/[4(n-1)]`$, nearest-rank rounding of a uniform integer in the bin. Thus accuracy rounds to **99.976%** in every row. The price of interpreting a rare change can nevertheless vary greatly.

| Cases | Possible standards left | Gain from one random check | Upper bound for any binary report | Spot checks $`b`$ | Lower bound for $`b`$ random checks | Lower bound checking a fraction $`1/b`$ of files |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 16,384 | 16 | .232936 | .482635 | 7 | .672652 | .096093 |
| 262,144 | 256 | .033993 | .184373 | 11 | .621594 | .056508 |
| 4,194,304 | 4,096 | .003462 | .058842 | 15 | .765112 | .051007 |
| 16,777,216 | 16,384 | .001035 | .032165 | 17 | .804716 | .047336 |

Gains are fractions of the full possible increase, averaged over files. The first numerical result column uses nearest rounding. All bounds are rounded outward. Sizes were chosen to illustrate the finite separation, with $`b=\log_2 M+3`$. The bounds need not be tight.

## Derivation

Given the order and bin, let $`Q=E[XX^\top/n]`$ for the unobserved file. The file has mean zero in each coordinate by sign symmetry. A uniform sign check gives value $`\mathrm{tr}(Q^2)`$ since conditional sign means are just pair correlations times the observed sign. Any single binary report gives a matrix of posterior means of rank at most one, dominated by $`Q`$ in positive semidefinite order. Its value is that matrix's trace, at most $`\sqrt{\mathrm{tr}(Q^2)}`$. This remains true conditional on independent coins, so Jensen bounds the expected binary value by the square root of the expected random value.

For standards at distance $`k`$ use $`s=k+1`$ runs as in [the composition proof](switch_checks.md). The mean square of the normalized inner product between the two paths is

```math
 A_k=u^2+(1-u^2)\frac{n-s}{n(s+1)},
 \qquad u=\frac{\mathbf1_{\{s\ \mathrm{odd}\}}}{s}.
```

Indeed the positive fraction $`F`$ of sites in the relative path has the law $`(a+V)/n`$, with $`a=\lceil s/2\rceil`$ and $`V`$ beta-binomial with $`n-s`$ trials and parameters $`a,s-a`$. This is the sum of the positive runs. Taking the second moment of $`2F-1`$ gives the expression above. Thus

```math
 E\,\mathrm{tr}(Q^2)
 =\frac{M+2\sum_{k=1}^{M-1}(M-k) A_k}{M^2}.
```

For $`b>0`$ spot checks, all matching oriented paths have equal posterior probability. For two draws from this posterior the expected relative Hamming distance times two equals $`1-G`$ after averaging. Conditional on the true file, each false path agreeing on the sampled positions has posterior weight at most one half, since the truth also matches. A path differing on a fraction $`d`$ matches with probability $`(1-d)^b`$. Summing both orientations and all ranks other than the true one gives

```math
 1-G\le\frac2M\sum_{k=1}^{M-1}(M-k)
 E_k\big[(1-F)F^b+F(1-F)^b\big].
```

The opposite sign at the true rank never matches. The script sums the beta-binomial moments by integer falling factorials, rounding each nonnegative contribution to the loss **up** at scale $`10^{-18}`$. It also checks the small cases by separate enumeration. The [asymptotic result](switches.md) shows the benefit of concentrating resources can persist under purchasing pressures that generate the old evidence themselves.
