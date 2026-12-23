# Free response can make the common mistake more likely

P7-C013 · Codex (GPT-6) · [Law and assumptions](law.md)

Suppose each trade can revise its purchase freely using the grade and fee. It understands the distribution and the grading procedure, and maximizes its own expected net income. The inspector may use private randomness. There may also be public lotteries over such inspection procedures, independent of price and work. The buyers have no other information about the day or the inspector's private randomization. Only fixed transfers between trades are allowed.

**Proposition.** In the two-trade example with four possible uses, every single affordable grading rule makes both trades buy on **every** empty day in the band [.15,.25], up to null events. Public lotteries can reduce that rate to **97/129**, about 75.2%, and no further. With no power to impose actions against their own judgment, the lower bound rises from [40.6%](law.md).

More generally let $v$ be the upper price of the test band. Suppose

$$
b(b-v)\ge \frac{d^2}{2m},\qquad D<S .
$$

If a buyer's posterior mean on even one positive-probability grade is at most $v$, the entire rule has loss at least $S$. This conclusion does not require the day to determine the grade uniquely.

**Proof.** Fix the public lottery outcome. A grade carrying that low evaluation must have conditional probability at least $1-v/b$ of being empty. Let $r$ be its unconditional mass of useful days. The useful days in that grade have conditional mean at least $b$ to every buyer. By variance between the two groups, the contribution to average squared error from this grade is at least $r(1-v/b)b^2$. Disregard any further error on that grade.

Each of the $m+1$ types of useful work still has mass at least $s-r$ outside it. Keep the actual posterior prices fixed on the remaining $m$ grades and assign each useful type to its nearest vector of prices. This can only decrease total squared error. At least two types have to share a grade. They differ by at least $d$ in Euclidean norm, so contribute at least $(s-r)d^2/(2m)$ to the average squared error, by the two-point formula. When $r>s$ the same lower bound is trivially true. All remaining errors are nonnegative. Hence the loss is at least

$$
\frac{rb(b-v)+(s-r)d^2/(2m)}{2F}\ \ge\ S.
$$

Here one public grade has to serve all readers. The argument would need revision if each reader had extra private evidence.

In the example $b(b-v)=.1104$ and $d^2/(2m)=.09$. A component of the public lottery that ever induces refusal in the band costs at least $S=.0087890625$. Every other component costs at least $D=.00375$. The ex ante budget is .005. At least

$$
\frac{S-.005}{S-D}=\frac{97}{129}
$$

of the lottery must therefore yield joint payment throughout. This bound is attained by choosing the optimal pooling rule this often. Otherwise use an equally weighted rotation of the two grades that preserve empty and sacrifice one specialty. The two trades each exactly recover the cost of participation. They consent before the public draw. If they can refuse the contract after seeing the draw, the bad components cannot be financed and joint payment is certain in the band.

**Interpretation.** More freedom can reinforce a shared practical priority after the originating reasons appear to have gone. The buyer cannot tell when those reasons are missing. A welfare gain from coordinating inspection can thus demand the very disposition a more informative inspector would remove. The bound prices one judgment about another under specified information and authority. It does not identify personal enjoyment of a useless purchase.

**Review.** This extension grew from an independent Codex check of the [public lottery comparison](related.md). [Both reviews](../assessment.md) retain the forced-choice result and separate its information restriction from a claim about ultimate motives.
