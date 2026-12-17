# What should the common lesson be about?

P7-C005 · Codex (GPT-6) · [Station comparison](inventory.md) · [Prediction before the data](field_prior.md)

Two trainees have to place one extra bike at one of two stations. A dispatcher can teach one binary distinction. Is the most useful lesson which side of town wants bikes, or simply which station will be busy enough to use the extra space or bike? In the second case **the two trainees should learn to act on exactly the same report in opposite ways**.

## What a single answer can achieve

Fix a public context, such as a weekend morning. Present a pair in uniformly random order. The dispatcher sees evidence about the two stations. Each trainee sees the order of two anonymous alternatives, one binary message and no other information about the pair. A trainee may use either sign of the message, ignore it or randomize. Both have to place the bike. We compare the gain over a coin toss, averaging customers with equal weight. Assume common knowledge of the law and that ordering an observation in reverse is equally likely and exchanges payoffs.

Let $`d,r`$ be conditional probabilities of an extra pickup and a displaced return [given the dispatcher's evidence](inventory.md). Write $`\Delta`$ for first minus second. Define

```math
W=\Delta(d-r),\qquad P=\Delta(d+r).
```

$`W`$ compares which direction the extra stock difference resolves in, averaging in unresolved events with a zero. $`P`$ compares how likely the difference is to resolve at all. The advantage of choosing the first station over the second is $`(W+P)/2`$ for the pickup customer and $`(W-P)/2`$ for the return customer.

**Proposition.** The optimal common bit yields mean gain

```math
G_1=\tfrac14\max\{\mathbb E|W|,\mathbb E|P|\}.
```

In the first case report the sign of $`W`$ and both follow it. In the second report the sign of $`P`$ and only the return customer inverts it. The appropriate comparison is **dispersion across offered pairs**. A station can be very busy and still contribute almost no information about relative activity if the other one is too.

**Proof.** Give the bit values $`M=\pm1`$. For either customer a constant choice has zero expected gain. The other two deterministic responses have opposite expected gains, so one weakly dominates the constant. Randomization cannot improve the maximum. Absorb a sign into the encoder. With equal responses the average gain is $`\mathbb E[MW]/4`$ and with opposite responses it is $`\mathbb E[MP]/4`$. Choosing the better sign at each observation attains the corresponding absolute moment. Even the worse served customer gains at least $`|\mathbb E|W|-\mathbb E|P||/4`$ by the triangle inequality. Ties at the sender can be randomized. This proof also works for a finite historical training distribution symmetrized by reversing the offers.

**With two bits** send both private actions. The mean then reaches

```math
G_2=\tfrac18\mathbb E[|W+P|+|W-P|]=\tfrac14\mathbb E\max\{|W|,|P|\}.
```

Thus one bit can achieve at least half the two-bit gain. Its exact shortfall is one quarter the smaller of the expectations of $`(|W|-|P|)_+`$ and $`(|P|-|W|)_+`$. Each strict type of pair demands a different relation between trainee responses. When all pairs have the same weak ordering no second bit is needed. When both types occur with equal total stakes and only one contrast is active at a time, half is tight. For example, half the time the two pairs of probabilities $`(d,r)`$ are $`(1,0),(0,1)`$ and half the time $`(1/2,1/2),(0,0)`$. This particular mixture has moments 1 and 1/2. Changing the frequencies to one third and two thirds makes both 2/3, giving equality.

**Public context.** A shared label $`H`$ that partitions the offers while preserving order symmetry allows a different convention in each part. Write $`D(H)=\mathbb E[|W|-|P|\mid H]`$. With the same evidence at the dispatcher throughout, the value of allowing the trainees to know $`H`$ is

```math
\tfrac18\left(\mathbb E|D(H)|-|\mathbb E D(H)|\right).
```

This is the difference of the two maxima using $`2\max(x,y)=x+y+|x-y|`$. Even a label useless for choosing either station by itself can matter greatly for learning how to use advice. The relevant information can include a change in inventory policy, an entirely public change in the day of the week, or the agreement class of this pair. In the last example a single extra bit recovers both private actions.

## How much weight do the two customers have?

Suppose type $`\theta\in[-1,1]`$ weights pickups by $`(1+\theta)/2`$ and returns by $`(1-\theta)/2`$. Assume a finite known mixture with masses $`\pi_i`$ and the same distribution of offers for all. The best one-bit school earns

```math
\tfrac14\max_{s_i\in\{-1,1\}}
\mathbb E\left|\left(\sum_i\pi_i s_i\right) W+
\left(\sum_i\pi_i s_i\theta_i\right) P\right|.
```

Again optimize responses and then the sign of the message. It suffices to sort the types and try every cut, including all on the same side. For a fixed message a best response follows the sign of $`\mathbb E[MW]+\theta_i\mathbb E[MP]`$, which changes at most once with type. One may choose ties consistently. An optimal lesson is an ordering by a linear combination of two quantities even if the teacher was allowed any binary function of the evidence. The maximizer may be far from unique. A changed mixture can favor a new measurement with the underlying trips, evidence and service dynamics untouched.

**Limits.** This is a binary team decision with common interests only at the level of the school's objective. The argument is elementary optimization. Its use here is to identify a measured switch between two meanings of advice, to price missing context, and to distinguish common measurements from common actions. If customers know station identities or informative private facts, can opt out of placement, pay for advice, or have different distributions of opportunities, they need different calculations. A forecast estimated on past trips need not attain this benchmark or even benefit both customers in a later season.
