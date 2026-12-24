# Why an efficient language for reconsideration can leave most things unquestioned

P7-C014 · Codex (GPT-6) · [Why a failed day can be worth recording](late.md) · [A different role for shared vocabulary](../teacher/README.md)

What if the expert can remember and read only a coarse version of the warning? A tempting compromise is to divide the work situations evenly among the available messages. This can use the entire message budget, communicate as many bits as possible on average and **destroy the entire commercial value of the report**. Under the same conditions a buyer who can choose its own lessons may prefer a code in which nearly every warning leads to exactly the same response as no warning at all.

## A standing language for many customers

Each customer has [the same booking decision](value.md). A single private name in a vocabulary of size $k$ identifies the day on which the room is of no use. Today's name is uniform independently of the exceptional name. A customer wants to learn to skip unnecessary bookings. A school has to publish a **single partition** of names, into at most $M$ cells, before knowing any new customer's exceptional name. Fees buy a cell label. Both the record made after a customer's first failed job and the future daily schedule use this code. No raw name is available at deployment, no change of language mid-career. The record gives the cell containing that customer's exception. On a later day one may pay to see whether today's cell matches. Take the uniform prior on exceptional names at first.

Why settle for such a poor interface? Think of one set of buttons printed on the forms used by many offices over many years. A price for changing what the buttons mean is among the comparisons we should examine. If the customer and reporter can both remember a different full name for every customer, a single adaptive yes/no question can serve everyone perfectly. That is a strong alternative, and it needs access to precisely the fact the common code discards.

A customer whose recorded cell has size $m$ now knows the exception is in a uniformly random position in it. The daily schedule is worth exactly $z_m$ from [the original market](value.md). All names in the other cells are equivalent for this customer. Even learning the precise name later would not allow knowing more from **today's** coarse label. With iid days there are no further lessons worth buying through this channel for the current customer. Let $B(m)=E[(z_m-C)_+]$. Provided the record is available, the daily value of a fixed code to the clientele is exactly

$$
A=\frac{1}{k}\sum_{S}|S| B(|S|).
$$

The customer can also be asked to pay for the first postmortem before knowing the result. At effective future $h$ and fixed record charge $D$, the price ceiling is $hA$ for an unselected customer. If the customer already knows the identity of the failed case this is the wrong forecast. For the offer here, the charge is made once and the school maximizes the average gain from access.

## Two and one

**Prediction.** Set $c=1/(4k)$. Consider two markets, one with constant fee $c$ and one with a uniform fee from $c$ to .50. For all sufficiently large $k$ and $2\le M<k/4$, every optimal code has one large residual cell. With the constant fee it uses **each other message for two names**. With the uniform fee it uses **each other message for one name**. The result applies exactly at $k=32$ by direct substitution.

**Proof.** For each fixed $m$, the formulas give the following limits.

| Cell size $m$ | 1 | 2 | 3 | 4 | 5 and up |
|---|---:|---:|---:|---:|---:|
| Limit of $kz_m$ | 5/8 | 1/2 | 3/8 | 9/32 | at most 9/40 |
| Constant fee, limit of $kmB(m)$ | .375 | .500 | .375 | .125 | 0 |
| Uniform fee, limit of $k^2 m B(m)$ | .140625 | .125 | .046875 | .00390625 | 0 |

Monotonicity in $m$ makes the last bound uniform, since the fifth cell alone is already below the minimum price with strict slack. The constant-fee maximum is strict at two and the uniform maximum is strict at one. Some cell must be larger than four. Assigning an individually maximizing cell to each other message leaves room for this residue and attains the upper bound. For $k=32$, $kz_m$ for sizes one through five is .66129, .51093, .36212, .26223 and .20229. The same strict comparisons apply. ∎

A balanced language may have more entropy and none of this use. For $k=32$ and $M=4$, cells of size eight all fail the price test. Under an optimal language the customers with a lesson worth using number six of the 32 equiprobable cases in one market and three in the other. The lack of a reason to pay for a lesson for the remaining customers is **caused by the code itself**. All 32 would use it in favorable circumstances if they could read their precise cases. Better practical resolution for some people can accompany less coverage of others, with no change in minimal cost, average need for the service or number of messages.

## No privileged identities, a privileged pattern

There is genuine indeterminacy as to which cases get the buttons. Permuting names preserves all pressures on the school. Every intrinsic deterministic selection of a proper nonempty subset would violate that symmetry. Nevertheless the preferred **group sizes** are determined. Independent schools could converge exactly on the kind of answer they want and almost never benefit the same people. Reproduction of earlier forms, a small price difference, communication between schools or a founder's random choice of earlier demonstrations could break this indeterminacy. Changing how often each name is the exception across customers changes which form is best.

For a distribution $p$ of exceptional names, a cell's aggregate value is its probability mass times $B(m)$. Even if particular names within the cell have different posterior probabilities, the chance that a day's name equals the one exceptional name, given a match, is $1/m$ because the daily draw is independent and uniform. Sort by decreasing $p$ and assign higher probabilities to smaller cells. An exchange of any inverted pair can only help. With fixed benefits, optimizing over **all partitions** therefore takes an interval partition of these sorted weights. Enumerate the size of the last group and use the best remaining prefix with one fewer message. An empirical school can use the same method with estimated frequencies and benefits.

**Review.** The calculation identifies pressure toward a shared form of criticism and freedom over its contents in a transparent symmetric experiment. A code written in response to a particular known complaint, a cheaper pool of reports or access to the raw name removes the proposed barrier. Those comparisons matter for predicting which differences belong to a customer and which belong to its school.
