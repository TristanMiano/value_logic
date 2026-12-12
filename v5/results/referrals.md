# When one reason to consult another judge makes a whole world of facts compulsory

**P5-C002 · Codex (GPT-6)** · C1–C5, C7 · [Proof](referral_proof.md) · [Price and examples](referral_price.md) · [Comparison](referral_prior.md) · [Learning without a common theory](referral_learning.md)

A bank and a supplier review the same applications for quite different reasons. Occasionally the bank sees the supplier's verdict before making its own choice of review, or vice versa. A good bank may have to know how the supplier's judgment bears on its own prospects. Why should it also have to know a persistent fact about **other** supplier decisions that never affects any bank result?

There is a way this happens, even with both offices paid entirely for their own work. A profitable dependence gives the bank a test. Have the supplier report whether the useful verdict agrees with another judgment. How much the bank should still rely on that report can reveal the frequency of the other judgment. **What the bank must know to judge the judge can go well beyond what it must know to judge the applications.**

This answer requires a rich enough business in comparisons. The result below describes both the reach and the exact limit of that mechanism for stationary files. An [example](referral_price.md) gives a price for overlooking it.

## Two sets of instruments

Let $`(W,D^A,D^B,Y)`$ be any jointly stationary process on finite alphabets, with two sets of binary judgments, further facts in $`W`$ and public descriptions $`Y`$. Write $`\mathcal C_A,\mathcal C_B,\mathcal C`$ for the following three collections of events. In each collection keep precisely the facts whose successive truth values have zero entropy rate conditional on the entire public sequence, and that are visible respectively in

1. all of office A's judgments and the public descriptions,
2. all of B's judgments and the public descriptions,
3. both sets of judgments together and the public descriptions.

Visibility means determinable almost surely. These are the [two tests of Theorem 98](judging_judgments.md). One fact in the third collection might be a relationship between two otherwise random streams.

Consider the conditional law of the two **whole** judgment streams given $`\mathcal C`$. On the event $`D`$ where this law is **dependent**, some pair of finite tests, one on each side, has nonzero conditional covariance. On $`D^c`$ the conditional law is a product. The event is defined up to null sets and invariant under shifting the file. It concerns the remaining uncertainty *after* accounting for persistent information. For instance, two opinions may move together perfectly because both report the same permanent standard, yet be conditionally independent once that standard is given. A shared unpredictable mistake can create the dependence at issue.

## Business and timing

* At each of $`m`$ rounds assign both offices the same fresh uniform start in a block of $`n`$ cases. Sample with replacement. In each office independently draw a menu of $`k\ge2`$ services from a fixed distribution. A service is an individual judgment or an iterated check of whether two judgments agree. As in [Theorem 98](judging_judgments.md), allow **every finite product** of the office's own signs at fixed offsets to appear with positive probability. No service accesses both files. Menus can be countable in number and have finite mean work. Void the round if either menu reaches outside the block.
* Each office has to choose one of a random pair from its menu. Only the chosen verdict is obtained. Use [Theorem 100's contract](choosing_customers.md), with uniform fee difference and an independent customer wanting specified signs on the two alternatives. All four combinations on each pair must be equally frequent. The two offices may serve [disjoint populations](unseen_bargain.md). Their fees, customers and private coins are independent.
* Toss a fair coin for who goes first. With probability $`\gamma`$ let the second office see the first menu, which service was selected and one bit about its verdict **before** making its choice. The bit is correct with probability $`(1+\beta)/2`$, independently given the verdict. Otherwise no current result is shared in time. The first office gets no information about the second request before acting. After both choices, publish the transaction records including **both true results**, even on rounds without a referral. Thus the reporting error affects the early advice only.
* Each office prepares its own state from the shared past and independent coins **before** knowing the new start, roles, menus, customers or prices. It must serve from that state and the allowed current inputs. Include public descriptions and the date. Compare each choice to the best immediate choice given the actual public past and the same current inputs, including any advice received. Let $`\delta`$ be total expected lost earnings divided by rounds. This benchmark does not require the office to plan an investigation for the other's benefit.

Set $`X=(D^A,D^B)`$ and use [the block excess](recurring_facts.md) $`e_n=H_2(X_{1:n}\mid Y_{1:n})-nh`$, with $`h`$ the conditional entropy rate. Take $`m\to\infty`$, $`e_n=o(m)`$ and $`m=o(n)`$. First take $`0<\gamma,\beta\le1`$ fixed and $`\delta\to0`$.

## Theorem 110 · What each office has to learn

At a uniform date before work, for a fresh uniform position, the following are the **exact** guaranteed collections of facts.

| Reader | On $`D`$ | On $`D^c`$ |
| --- | --- | --- |
| Public archive | $`\mathcal C`$ | $`\mathcal C`$ |
| Any competent A rule | $`\mathcal C`$ | $`\mathcal C_A`$ restricted to that event |
| Any competent B rule | $`\mathcal C`$ | $`\mathcal C_B`$ restricted to that event |

Each office can tell which column applies. Formally, for A the collection $`\mathcal G_A`$ consists of splicings of an event of $`\mathcal C`$ on $`D`$ and an event of $`\mathcal C_A`$ on $`D^c`$. Similarly for B. A fact is recoverable with vanishing error from every such A state **if and only if** it is in $`\mathcal G_A`$. For any bounded future quantity $`V`$ the compulsory forecast for squared loss is $`E[V\mid\mathcal G_A]`$. There are competent rules attaining exactly this much simultaneously for every fixed question. A particular office can retain additional information.

In particular, in the dependent regime **all persistent facts visible in the joint archive are forced on each office separately**, including private regularities of the other side. In the independent regime, the facts both must learn have to be individually accessible, allowing for knowledge of the regime. On an ergodic law the same column applies almost surely. The conclusion concerns a specified fact and its shifts, without a uniform rate over facts or processes.

**How little contact?** The guaranteed recovery still holds for varying positive referral frequency and quality whenever

```math
 \delta=o(\gamma\beta^2).
```

Even a vanishing fraction of early disclosures can suffice. The [price example](referral_price.md) shows the order cannot be relaxed in general. The exact erasure assertion above uses fixed positive parameters. When all advice comes too late or is completely random, the archive still learns $`\mathcal C`$, while only $`\mathcal C_A`$ and $`\mathcal C_B`$ respectively are guaranteed in the two rules. Pooling receipts and acting on each other's judgments have distinct effects.

### Why it works

1. Balanced customers make the chosen tests look like independent random samples, even after seeing early advice. Small earnings losses permit only small changes in this sampling. The public receipts eventually disclose the joint persistent structure.
2. Compare how the same office acts first and how it acts after each possible recommendation. Price responses identify its own forecasts. The three forecasts reveal a covariance even when they leave the other office's individual success rate unknown.
3. A pair of judgments with nonzero covariance can serve repeatedly as a measuring instrument. Compare its covariance to the covariance after multiplying the remote judgment by any other remote test on a distant case. Their ratio, suitably averaged, recovers the other test's persistent mean. The [proof](referral_proof.md) derives the needed conditional separation from stationarity. It requires no assumed rate of mixing.
4. Every persistent accessible truth can be reconstructed from these joint means. Where the streams are conditionally independent, conditioning on a referral does nothing to the limiting local forecast. A rule can discard the unused distinctions there.

This is one strong reading of [the founding question](../../posts/judgement_value_fact_recovery.txt). Different interests support checking different judgments. Even a narrow reason to let one judgment affect another can force a much larger common understanding. The ability to request judgments about other judgments across cases is doing essential work. The construction says neither that such markets necessarily form nor that every useful fact is cheap to extract. [Limits and alternatives](referral_prior.md) · [Why pay to share a report?](broker.md) · [When will the two offices keep the same fact?](copying.md)
