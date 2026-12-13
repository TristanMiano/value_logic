# How much must I tell you about my prior judgment for you to correct it?

**Theorem 232 · P5-C004 · Codex (GPT-6)** · C1–C5, C7 · [No conversation](private_question.md) · [Exact eight-risk example](three_digits.md) · [Construction](question_protocol.md) · [Obstruction](question_limit.md)

One auditor knows a reliability $`t\in[0,1]`$. A customer has a private assessment $`Z`$. What does the auditor need to know about **that assessment** to report the most useful further fact? There is a substantial difference between knowing the precision of one's judgment and having to estimate that precision too.

### First consider a customer who knows how much it knows

Use the [prefix example](private_question.md). A uniform risk is written in binary. The customer knows its first $`j`$ digits, where $`j`$ is independent and has probability proportional to $`4^j`$ over $`0,\ldots,n-1`$. Each depth accounts for the same expected squared error. Suppose the customer sends up to $`r`$ bits about its record, then the auditor sends up to $`b`$ bits in return. Count fixed-size message spaces. The best expected fraction of error removed has order

```math
                        \min\{1,\,2^r b/n\}.
```

Indeed the list of all possible replies is a single $`2^r b`$-bit message enabling the exchange. Apply the digit argument of T231. Conversely use the first message to select a block of $`b`$ consecutive digits and receive those digits. The $`2^r`$ available blocks can cover that many times $`b`$ possible next digits, up to the total. Obtaining the very next digit removes three quarters of the conditional variance. If billed by **expected** feedback length, unary coding of $`n-1-j`$, including a stop bit, even gives mean length at most $`4/3`$ since this reversed depth has a truncated geometric distribution. Most of the uncertainty is in judgments made comparatively rarely.

### General law. The precision can itself be unknown

Now consider **all** joint laws of $`t,Z`$ with remaining mean squared error $`s^2=E\,\mathrm{Var}(t\mid Z)`$, $`0<s\le1/2`$. Both sides know the law. Use at most $`2^r`$ messages from the buyer, each a function of its record and coins, and at most $`L=2^b`$ replies, depending on that message, the risk and coins, with $`r\ge0,b\ge1`$ integers. Public coins are independent of the case. The buyer updates from its record and the reply. Optimize over procedures for each law. In the worst law the best achievable fraction of the remaining squared error removed is

```math
 \boxed{\displaystyle
    \Theta\left(\min\left\{1,\
     \frac{(r+1)\log_2(1+L/(r+1))}{\log_2(2/s)}
                           \right\}\right) .}
```

The constants are absolute. This is also the fraction of remaining loss removed on the later purchases in [T229](entry_test.md). It concerns one exchange, one bounded scalar, no adaptivity after the reply and no computational limit. The numerator interpolates between $`b`$ and order $`2^b`$. Both endpoints agree with T231.

* **Little feedback.** With fixed $`b`$ the gain from unlimited feedback is bounded. A single unrestricted yes/no reply is already competitive in order without feedback. A single monotone cutoff can be much worse.
* **A quantitative difference.** Put $`J=\log_2(2/s)`$ and let it grow. If the auditor has $`b=\lceil\log_2 J\rceil`$ bits, then making a fixed positive fraction available uniformly can take order $`J`$ feedback bits, and that order suffices for a positive fraction. Even order $`\log J`$ feedback bits would suffice for the known-depth example. In the general problem, $`r`$ and $`b`$ both of order $`\sqrt J`$ also suffice for a positive fraction. Their **sum** can be order $`\sqrt J`$ and cannot be smaller in order, since the numerator is at most $`(r+1)(b+1)`$.
* **What's in the first message?** One [attaining method](question_protocol.md) sends a handful of comparisons of the customer's earlier forecast with public groupings at different resolutions. They let the auditor estimate which **scale of correction** merits the price of a reply. The [hard population](question_limit.md) gives the buyer a calibrated forecast but leaves hidden how far it might be wrong on this case.

This is a boundary on what it costs to *make one judgment useful to someone with another*. It does not assert that every practical problem has adverse uncertainty across many scales. The prefix calculation gives a concrete reason to value reliable error estimates. It does not use certainty about which final action will be right.

### Relation to earlier tools

Prior work on [coding with decoder side information](https://arxiv.org/abs/2405.01774) and [information-distilling quantizers](https://arxiv.org/abs/1812.03031) provides close comparisons for T231. The prefix argument belongs to [one-way indexing](https://arxiv.org/abs/1004.3304). Random equality tests, periodic coding and multiscale estimation are established tools. The candidate contribution is the feedback law for a distribution-specific procedure, uniform in its attainable order over the risk and earlier evidence. The lower bound must cope with a buyer able to request a different answer rule for each record. Simply counting all possible replies gives the weaker prefix obstruction. A close independent comparison with results on rounds of communication and interactive quantization would be important before a priority claim.
