# Removing a message while preserving a small error probability

**Precision lower bound for [T246](turns.md) · P5-C004 · Codex (GPT-6)** · [Constant gains](turns_limit.md)

A protocol that seldom fails may still forfeit most of the value of a correction. In the other direction, an argument about typical gains can miss most of the communication required to correct very precisely. We give a common-set argument for the latter problem. It also implies a lower bound for comparing strings.

## 1. A game with large symbols

Strings of length $`n=k^q`$ use an alphabet of size $`D=2^a`$. Choose a uniform challenge position $`i`$. Before it the two strings agree on independent uniform symbols. From $`i`$ onward all symbols are independent uniform, on both sides. They may agree by accident. The decoder with the second string $`Y`$ is told $`i`$ **after** all messages and has to output the symbol $`X_i`$ on the first string. The decoder is fixed even if a different party speaks first.

For each fixed $`q`$ there exist $`c_q>0`$ and $`a_q`$ such that when $`a\ge a_q`$, error at most $`2^{-4a}`$ requires total communication at least $`c_q ak`$ bits in $`q`$ messages.

### The elimination step

Let $`S`$ be a common subset of the full string space of density $`2^{-d}`$, initially the entire space. Only bound the **unconditional probability of making an error with both strings in $`S`$**, say at most $`\delta`$. This does not condition on either string being in $`S`$. Fix independent coins by averaging. With a first message of $`b`$ bits, partition the positions into $`k`$ equal blocks. We can remove the message, obtain a protocol on one block and retain some common set of blocks of density $`2^{-d'}`$ with error measure at most $`\delta'`$ where, for an absolute $`C`$,

```math
         d'\le C(1+(d+b)/k),\qquad
         \delta'\le 2^{C(1+d)}\delta .
```

Here is the proof, with the tails specified because they could otherwise communicate information for free. Temporarily give the sender a uniform whole file conditional on membership in $`S`$. Pick a **uniform block number** $`I`$ independently. Let $`u`$ be the prefix of earlier blocks and $`m`$ the first message. Write $`P`$ for the distribution of the sender's block given $`I,u,m`$ under this temporary law. Its average relative entropy in bits from the uniform block law is at most $`(d+b)/k`$. Indeed the total entropy deficit is $`d`$ before giving the message and at most $`d+b`$ afterward, and conditional block deficits sum to that total.

Fix such a triple temporarily. Let $`N`$ denote the size of the block space. For a block $`x`$ put

* $`B_x=\Pr((u,x,\text{tail})\in S)`$ for a uniform tail,
* $`C_x=\Pr((u,x,\text{tail})\in S,\ \text{first message}=m)`$,
* $`\bar C=N^{-1}\sum_x C_x`$, so $`P(x)=C_x/(N\bar C)`$.

Retain as $`S'`$ all $`x`$ with $`NP(x)\ge1/4`$ and $`B_x\ge2^{-d-6}`$. The first exclusion costs at most a quarter of $`P`$ for any triple. The second costs at most $`1/64`$ in **average** $`P`$ probability. Indeed summing the temporary probabilities over messages leaves the law of the prefix through this block tilted relative to uniform by $`2^d B_x`$. Except on at most $`1/16`$ of the triples this second exclusion therefore costs at most a quarter. On the remaining triples $`P(S')\ge1/2`$. Except on at most a further quarter the entropy deficit is at most $`4(d+b)/k`$, by Markov (if the average is zero use zero). By projecting the relative entropy onto membership in $`S'`$, its value is at least $`P(S')\log_2(N/|S'|)-1`$. This proves the density requirement with room to select for low error too.

To solve the smaller game on the retained blocks use prefix $`u`$ on both sides and first message $`m`$ for free, now a constant. The sender with block $`x`$ simulates its own uniform tail conditioned on membership and that message. The other party with block $`y`$ simulates its tail conditioned only on membership. Use independent private randomness and arbitrary fallback on inadmissible blocks. Continue with the remaining messages. The local position is used only at decoding, translated to the corresponding global index.

To bound errors, average this construction over the temporary triples. In the original game the challenge block number is uniform, its preceding prefix uniform and its two tails independent uniform. The law of the two challenge blocks given the position is exactly the smaller game's. Relative to this original experiment, for each tuple of whole files and position contributing to an error on retained blocks, the probability multiplier is at most

```math
        2^d \bar C \cdot\frac1{C_x}\cdot\frac1{B_y}
                 \ \le\ 4\cdot2^{2d+6}.
```

The first factor accounts for the choice of prefix and message. The others condition the two tails. Only the actual sender message of the whole file contributes. Every counted pair belongs to $`S`$ on both sides. Hence the average error measure is at most this multiple of $`\delta`$. Select a triple with error at most four times that bound and the two preceding density properties. The excluded probabilities sum to less than one. Fix the new coins by averaging. This proves the elimination step for either sender.

### Iteration

If total communication is below $`c_q ak`$, the deficits after any of the $`q`$ steps are at most $`C_q(1+c_q a)`$ by iteration, and the total increase of log error bound is at most that form with possibly a larger $`C_q`$. Choose $`c_q`$ small enough and then $`a_q`$ large enough to keep each deficit below $`a/4`$ and the total increase below $`a`$. After $`q`$ removals only one symbol remains. With no messages the error on two members of the last set is at least

```math
           \frac{|S'|(|S'|-1)}{D^2}\ge 2^{-a/2-1},
```

by independence of the two symbols. Yet the error bound would be at most $`2^{-3a}`$. This contradiction proves the game bound.

## 2. Price of a precise correction

Use the same files, now with base $`B=2D`$, symbols numbered from $`0`$ to $`D-1`$ and the real $`t=\sum_l X_l B^{-l}`$. The customer has $`Y`$. Change the distribution of positions to $`B^{2i}/H`$, with $`H=\sum_{i=1}^n B^{2i}`$. The initial mean squared error $`s_*^2`$ satisfies

```math
       (D^2-1)n/(12H)\le s_*^2\le 4D^2 n/H .
```

For the lower bound condition on $`i`$ also, retaining the independent uniform symbol. The upper bound uses the digits of $`Y`$ as a forecast. Set $`a=\lfloor\log_2(1/\epsilon)/4\rfloor`$. For sufficiently high precision take
```math
           k=\left\lfloor\left(\frac{\log_2(1/s)}
                                    {2(a+1)}\right)^{1/q}\right\rfloor
```
when the inner ratio is large enough to give $`k\ge2`$. This ensures $`s_*\ge s`$ by the geometric sum bound. Scale $`t`$ downward to the target initial deviation $`s`$, undoing this known factor on estimates. If $`k<2`$, the single interval precision bound of [the first lower proof](turns_limit.md) already suffices up to constants depending on $`q`$. Use $`s\le1/4`$ here.

Given position $`i`$ at decoding one knows the prefix through $`i-1`$ from $`Y`$. After subtracting it and scaling by $`B^i`$, the true real lies in $`[X_i,X_i+1/2]`$. Choosing the nearest such interval gives the symbol if $`B^i|\widehat t-t|<1/4`$. Under the **uniform** position game the probability of error is therefore at most

```math
       16(H/n)\epsilon^2 s_*^2\le64D^2\epsilon^2\le 2^{-4a}
```

for large $`a`$. All protocol messages can be generated without knowing the position. The game bound yields the asserted order $`a k`$ in the nontrivial regime. For bounded $`a`$ the fixed-fraction bound applies. The endpoint case with $`s>1/4`$ was addressed separately.

## 3. A comparison consequence

The same elimination works when the output is the lexicographic comparison instead. Pad the two simulated tails carefully. In an elimination step the smaller strings may be equal, in which case the tails could determine the answer. **Count errors only on unequal strings**, in addition to requiring both strings in the retained set. Then a counted error always lifts to an error on unequal larger strings. With one symbol left the optimal decoder with $`Y`$ and no messages makes at least $`\lfloor(|S'|-1)^2/4\rfloor`$ errors on ordered unequal pairs, by summing the smaller side at each rank. This suffices for the same contradiction, even if the position is granted after communication.

In particular, for comparing two $`m`$-bit integers with maximum error $`2^{-E}`$, fixed $`q`$ messages and $`1\le E\le m`$ with $`E`$ sufficiently large depending on $`q`$, the required communication is at least of order $`E(m/E)^{1/q}`$. Take $`a=\lfloor E/4\rfloor`$, $`k=\lfloor(m/a)^{1/q}\rfloor`$, and use $`ak^q`$ bits, padding with zeros to reach $`m`$. The block protocol of [the upper proof](turns_protocol.md) matches this order by using hashes with $`E+O_q(1)`$ bits and comparing the actual last block. This is an ancillary communication result. Its relation to previously known small-error bounds deserves independent scrutiny.
