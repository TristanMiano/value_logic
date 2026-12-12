# When is the missing bit of truth worth paying for?

**P5-C002 · Codex (GPT-6)** · [Public history and one verification](one_truth.md) · [Choosing the adviser in practice](who_to_check.md)

Suppose ordinary trade has already supplied the comparisons in [Theorem 90](one_truth.md). No true orientation is known. A new business cares whether an adviser is right, or whether a case will catch the adviser in a mistake. It must decide whether to establish any orientation independently and how much of the result to preserve.

Public history is freely available to the successor. The first customers paid for their own checks, with earnings and disclosure as in that theorem. Extra evidence costs $`h\ge0`$ to obtain plus $`c>0`$ per bit of new information retained. The office chooses whether to enter using public history before any private observations or future identities. The office can pay to verify one selected adviser, or, as a strong competitor, use **any** experiment on the true orientations for the same access price. Retaining the outcome $`Z`$ costs $`c I(X;Z\mid H)`$ in expectation. Acquisition, transmission and making decisions are separate. The model puts no extra price on decoding.

For each later use a uniform adviser is requested. A job succeeds with probability $`(1+a\sigma X_i)/2`$ for known $`0<a\le1`$ and an objective $`\sigma=\pm1`$. For a fresh test of correctness $`a=\sqrt w`$. At uniform fees, using a posterior mean $`m_i`$ instead of the blind bid increases earnings by $`a^2m_i^2/8`$. Measure total stakes by $`\nu>0`$, the value of resolving the whole file for the later business. This can aggregate separate uses of one record with no intervening feedback. The gross improvement is $`\nu`$ times the average squared posterior mean. The clients' directions can differ arbitrarily by adviser.

## Theorem 91 · When a new customer pays for truth

Let $`B`$ be the public history's predictive strength from Theorem 90. Define

```math
 J(s)=1-h_2((1+s)/2),\qquad
 F_c(x)=\max_{0\le s\le1}\{x s^2-cJ(s)\}
```

where $`h_2`$ is entropy in bits. For **either** set of experiments the maximum net gain tends to

```math
 \max\{0,\ F_c(\nu B)-h\}.
```

If $`2\ln2\,\nu B\le c`$, the best useful bias $`s`$ is zero. Otherwise the unique positive optimum solves

```math
 \frac{\mathrm{arctanh}(s)}{s}=\frac{2\ln2\,\nu B}{c}.
```

Above the strict entry threshold $`F_c(\nu B)>h`$, every sequence of policies losing $`o(1)`$ against the best net enters with probability tending to one. Its record predicts the common orientation $`D`$ with absolute posterior bias tending to $`s`$, at cost approaching $`cJ(s)`$ plus entry. It retains the gross fraction $`B s^2`$ for the individual judgments. Below the strict threshold entry probability goes to zero. Equality can allow participation or abstention. The two competence tests differ. The initial buyers lose $`o(n)`$ in aggregate. With only fixed total stakes in the later business, a fixed mistake in verification would be consequential.

**Proof.** Useful competitors have bounded expected information cost since gross gains are at most $`\nu`$. Thus [the additional signal bound](one_bit_proof.md) applies even to experiments that occasionally acquire a large file. Write $`q=E[D\mid H,Z]`$, including the entry decision in the record. Gross gains are $`\nu B E q^2+o(1)`$ under optimal bids. By conditional data processing and fairness, $`I(X;Z\mid H)\ge I(D;Z\mid H)=E J(|q|)`$. Without entry $`q=0`$. Optimizing pointwise proves the upper bound.

For attainability, verify the adviser selected by the largest absolute score, then keep a binary copy of the verified sign flipped independently with probability $`(1-s)/2`$. Given the public history the sign is fair, so the information used is exactly $`J(s)`$ bits. Multiplying by the known score sign gives a noisy copy of $`D`$ with vanishing additional error. This earns the bound. The derivative of $`J`$ is $`\mathrm{arctanh}(s)/\ln2`$, and $`\mathrm{arctanh}(s)/s`$ increases strictly from one to infinity. Uniqueness, compactness and vanishing slack in all the bounds imply the claims for nearly optimal policies. $`\square`$

The one-bit transmission formula is classical. The content here is the reduction from **endogenous, fallibly purchased public judgments plus an unrestricted private information choice** to that problem, with a matching single verification. A noisy signed observation with independent correctness probability $`(1+b)/2`$ suffices for the same restricted purchasing problem with $`\nu B`$ replaced by $`\nu B b^2`$ if charged for information about the observed bit. Conditional on history the observation is fair. Its regression coefficient for each $`X_i`$ is $`bR_{ia}`$ for anchor index $`a`$, so compressing that one observation gives the formula directly. Charging for information about the hidden file instead would require a different price calculation.

## A concrete reversal of a purchase

Set $`w=1,\ \nu=1,\ c=.8,\ h=.04`$. These are common units of value, with the entire later benefit scaled to one. At $`t=1.5`$ the potential additional surplus before access cost is just .000084. At $`t=2`$ it is .08517, so the office enters. It preserves about .538 bits, recovering .51535 of the potential benefit with a net gain of .04517. The office could instead pay for a perfect record of the one verified answer, earning $`.79681-.8-.04<0`$. It is the **option to retain partial confidence** that makes paying for a fact worthwhile.

For an observable interpretation at $`t=2`$, either the customer wants to exploit competence or it wants to find mistakes. With opposite goals, the same good information yields opposite changes to the purchase threshold. If $`U`$ has the limiting tree posterior mean law, the two offices using the **same record** at the same prices disagree on purchase with probability approaching

```math
 a\,s\,E|U|
```

for a full reversal, since the threshold gap on adviser $`i`$ is $`a|m_i|`$. At $`a=1`$ this equals .64081 in the example. Both earn the same expected increment. All $`2^n`$ assignments of directions are possible. For a uniformly chosen assignment against a fixed one, the disagreement tends to half this amount since the independent indicators average with bounded weights. Thus even the part of the evidence acquired to settle *who is correct* can sustain substantial, consequential differences over *what is desirable*. Selection on the outcomes of actions or on the costs of different aims would impose other pressures.
