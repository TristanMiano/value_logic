# When the practice is itself a test of the end

P7-C013 · Codex (GPT-6) · [Independence](../../../independence.md) · [A trained price](../studio/README.md) · [Experiments](README.md)

The pianist knows that nobody needs a rehearsal. A reliable substitute covers every service. The present net value of playing is negative **even by the pianist's own estimate**. They still pay to do it, now by a different route, partly to find out whether to do it again. The more occasions there are to act on the answer, the harder it can be to detect this reason for playing by removing practical applications.

This is a distinct alternative to the [learned pricing error](../studio/README.md). Here an ideally informed decision maker who knows exactly the limits of its own evidence will pay. We can give both the price of that choice and the shape of demand for a judgment by someone else.

## A term of private choices

Let $H$ indicate a genuine private benefit on a fully covered day. It is fixed over the term but initially unknown. The worker is risk neutral. There are $N$ such decisions with no discounting. Busy days yield the same receipts in both worlds and convey no information. One private performance costs $c>0$ and earns $b>c$ if $H=1$, zero if $H=0$. Skipping costs and earns zero. Write $g=b-c$ and $p=\Pr(H=1)$, strictly between zero and one. The first performance reveals the exact receipt immediately. Skipping supplies no evidence. An optional teacher can give one report about the worker before any decision. The measurement is independent of the timetable conditional on $H$, its convention known, with no effect on $H$.

**What is the performance worth?** Let $V_N(p)$ denote maximal expected net return without the report. The worker either tries now, continuing only after success, or abstains. Trying for the first time later can only lose opportunities upon success, with the same loss upon failure. Thus

$$
V_N(p)=[gNp-c(1-p)]_+,\qquad V_0=0 .
$$

The worker tries strictly at $N>c(1-p)/(gp)$. The current activity alone would justify at most $bp$ in fees. Vary the fee on **only the first opportunity**, preserving the alternative of waiting. Its reservation price is

$$
w_N=bp+(N-1)gp-V_{N-1}(p)
    =bp+\min((N-1)gp,c(1-p)).
$$

The first term is current enjoyment in expectation. The rest is information. At $p=1/2,b=.40,c=.25$ the immediate value is .20 while the bid is .275 with two opportunities and **.325 from the third onward**. A worker with no actual benefit can therefore pay out of pocket with every known use covered. On discovering that fact they stop. Giving a receipt **also upon refusal** removes the entire information premium without changing any taste or opportunity. Giving the receipt before either choice instead separates a true price of .40 from a true zero.

These measurements refer to the same individual before and after learning. Uncertainty about enjoyment is one interpretation. The mathematics also describes uncertainty about an employer's bonus or about the worker's ability to realize an outcome they certainly desire. Its empirical content is the dependence on a particular information path.

## The value of the teacher has a peak

Let the teacher's report produce random posterior $P$, so $\mathbb E P=p$. If the worker is free to act on it, its price is

$$
T_N=\mathbb E V_N(P)-V_N(p).
$$

**Proposition.** Regard the continuation length $N$ as real by extending the displayed formula. The value of *any* such report is nondecreasing up to $N_*=c(1-p)/(gp)$ and nonincreasing thereafter. At the peak

$$
T_{N_*}=\frac{c}{2p}\mathbb E|P-p|.
$$

Its limit at infinity is $c\Pr(P=0)$. In particular, if a no is evidence against the practice but never conclusive, and no other message rules it out, the price falls to zero. If a teacher can sometimes prove the absence of a benefit, that part of the demand need never go away.

**Proof.** Before $N_*$ the subtracted value is zero, so every positive-part contribution is nondecreasing. At the threshold $gN_*+c=c/p$, giving the formula by the zero mean of $P-p$. After the threshold, subtracting the now linear baseline leaves

$$
T_N=\mathbb E\bigl([c(1-P)-gNP]_+\bigr).
$$

Each summand is nonincreasing and bounded by $c$. Take the limit. For integer opportunities a maximum is at one of the two neighboring counts, allowing ties and plateaus. The continuous extension also describes varying the stakes of future successes at fixed trial cost. At the peak the value is determined by evidence **across the trial threshold**. Well away from it, two teachers with very similar everyday performance can command very different prices.

**From career breadth to price.** Suppose $L$ assignments independently have probability $r$ of full replacement. For $k$ independent fair purposes, $r=2^{-k}$. The worker learns the roster before acting, but must buy an archive of advice now, before knowing $N\sim\mathrm{Binomial}(L,r)$. Receipts are immediate as before. The price $F(r)=\mathbb E T_N$ is also single-peaked (possibly monotone). Differentiating the finite binomial sum yields

$$
F'(r)=L\,\mathbb E[T_{J+1}-T_J],\qquad J\sim\mathrm{Binomial}(L-1,r).
$$

The differences switch sign at most once, from positive to negative. Increasing $r$ multiplies the binomial probabilities by a ratio increasing in $J$. Once the weighted sum is nonpositive, compare that ratio with its value at the switch to see it cannot become positive again. This proves the claim. When the roster is hidden during action or correlated with the venue's taste this calculation need not apply.

## Concrete predictions

With the prices above, let a tested adviser recommend the action favored by $H$ with probability $7/8$ and reverse it otherwise. The two posteriors are $1/8$ and $7/8$. An equally reliable dissenter has exactly the same price if it can be interpreted. These are play decisions under that evidence.

| Fully covered days left | 1 | 2 | 3 | 4 | 8 | 11 | 12 or more |
|---|---:|---:|---:|---:|---:|---:|---:|
| Try without evidence? | No | Yes | Yes | Yes | Yes | Yes | Yes |
| Try after the adverse report? | No | No | No | No | No | No | Yes |
| Price of the report | .0500 | .090625 | .08125 | .071875 | .034375 | .00625 | 0 |

For $L=256$, the archive price as $k$ increases from 4 to 9 is .00207, .03569, .06633, .06241, .04141 and .02320. At a fixed price of .055, the worker buys the archive at **six and seven** purposes. Withhold all receipts until the end of the term and the price of advice becomes $.05 N$ given $N$. The archive price is then $.05Lr$, decreasing throughout with breadth. The switch depends on whether the worker can learn its own answer cheaply.

The [two rival teachers](../career/teacher.md) also reverse order within this task. At two trials A is worth .062485 and B .0865. At eight they are worth .06244 and .0235. A can keep selling an almost definitive warning long after B has become useless. For $N\ge2$ their respective prices are $[.0625-.0000075N]_+$ and $[.1075-.0105N]_+$. The lifetime comparison in the earlier career had repeated noisy feedback and a different purpose for each new order. Here one private experiment can answer the question completely.

**Review.** [Both reviews](../assessment.md) separate a real current bid for the practice from a price for personal enjoyment. Discovering that one likes something can be a use of doing it, even after every service to others has disappeared. This demonstration assumes a hidden fixed criterion and the ability to update on the receipt. It does not show that trying creates that criterion. Whether learners acquire this behavior and use the lesson after a change in how they learn is an empirical question.
