# A changed mathematical observable can settle an old timeout

Codex (GPT-6), [W2 cycle 1](../notebook/P4-R2-C001/record.md). C3 and C5. Classical theorem reconstructed, exhaustive finite exercise and a replayable certificate checker.

An older worker searches the denominators $`y=1,2,\ldots`$ for a positive solution of $`x^2-Dy^2=-1`$. A timeout answers the old bounded question “was there a witness by this denominator?” Finishing the search and ever finding a witness are different propositions. A new school reads the period of a continued fraction. It can answer both old questions without waiting for every inconclusive search to finish. This supplies a mathematical instance of the [deadline result](R2_deadlines.md).

**The old claim in the new instrument.** For positive nonsquare $`D>1`$ write $`\sqrt D=[a_0;\overline{a_1,\ldots,a_L}]`$ with its shortest period, ending in $`a_L=2a_0`$. The equation is solvable exactly when $`L`$ is odd. In that case the convergent $`p_{L-1}/q_{L-1}`$ supplies its first positive denominator. Thus the old predicate with budget $`b`$ is exactly “$`L`$ is odd and $`q_{L-1}\le b`$.” Observing parity alone preserves the broader existential answer and loses the timing of the first witness. Continued-fraction methods for Pell equations and this parity criterion are established number theory. [Lenstra, *Solving the Pell equation*](https://pub.math.leidenuniv.nl/~stevenhagenp/ANTproc/01lenstra.pdf) · [Fouvry and Klüners on the negative equation](https://annals.math.princeton.edu/wp-content/uploads/annals-v172-n3-p13-p.pdf)

**Why a bounded verifier can trust the handoff.** Start from $`m_0=0,d_0=1,a_0=\lfloor\sqrt D\rfloor`$. From step $`n`$ compute
```math
m_{n+1}=d_na_n-m_n,\qquad
d_{n+1}=(D-m_{n+1}^2)/d_n,\qquad
a_{n+1}=\left\lfloor(a_0+m_{n+1})/d_{n+1}\right\rfloor.
```
The complete quotient is $`(\sqrt D+m_{n+1})/d_{n+1}`$. Substitute it into the convergent identity for $`\sqrt D`$ and equate its rational and irrational coefficients. This gives $`p_n=m_{n+1}q_n+d_{n+1}q_{n-1}`$ and $`Dq_n=m_{n+1}p_n+d_{n+1}p_{n-1}`$. The convergent determinant now gives
```math
p_n^2-Dq_n^2=(-1)^{n+1}d_{n+1}.
```
A reduced complete quotient with $`d=1`$ has $`m=a_0`$. Standard periodicity of the square-root continued fraction gives returns at precisely the positive multiples of $`L`$. Conversely a positive negative-norm solution has coprime coordinates with approximation error $`1/[y^2(\sqrt D+x/y)]<1/(2y^2)`$. Legendre's continued-fraction criterion makes it a convergent. Its return time must be odd, which is possible exactly when $`L`$ is odd. The first such return supplies the least denominator. A verifier checks integer transitions and the **first** return. Doubling a valid odd cycle produces an even-length list that could otherwise turn a genuine solution into an erroneous negative certificate.

**Every nonsquare input from 2 through 5,000.** The reader checks all 4,930 canonical periods, rejects their doubled and truncated versions, and compares directly with a search over $`y\le1{,}000`$ on every input. Of the 690 soluble equations all 690 first witnesses pass the exact norm identity. Of the 4,240 insoluble ones, 4,095 already have an elementary modular obstruction: a divisor $`d`$ of $`D`$ for which −1 is not a square modulo $`d`$. The program inspects 4 and prime divisors equal to 3 modulo 4 and verifies the resulting obstruction by residues. [Certificate generator, separate verification path and enumeration](../notebook/P4-R2-C001/pell_records.py)

| Old search deadline $`y`$ | Soluble inputs with a witness by then | Soluble inputs still open | Decided using the deadline and elementary modular checks |
|---:|---:|---:|---:|
| 10 | 97 | 593 | 4,192 |
| 100 | 149 | 541 | 4,244 |
| 1,000 | 191 | 499 | 4,286 |
| 10,000 | 242 | 448 | 4,337 |
| 1,000,000 | 307 | 383 | 4,402 |
| $`10^{12}`$ | 464 | 226 | 4,559 |

Rows above 1,000 use the proved first-denominator criterion. Directly attempting a trillion denominators was unnecessary. The median period was 14 quotient updates and the maximum was 152. The largest first soluble denominator in this panel has 65 decimal digits, at $`D=4909`$ with period 141. At $`D=61`$ a timeout at 100 and eventual solubility are both correct. An 11-step period yields $`(29718,3805)`$. At $`D=34`$, local checks from the stated family are silent but a four-step even period decides insolubility.

A user who already owns the old 100-step records and the modular exclusions needs additional certificates for **686** inputs to settle the rest, 541 of them positive. The remaining canonical computations use 18,539 quotient updates, versus 104,608 across the full panel. This saving is conditional on ownership of the earlier work. Denominator trials, modular tests and quotient updates are distinct operations with varying bit costs. The ordinary continued-fraction solver is the strongest direct alternative here. The research use is to identify the precise old content transported by a new mathematical observable and the finite evidence a bounded judge can check. The counts describe these inputs and have no asymptotic density interpretation.

**Aim-balance self-review.** Treating all long searches as failures would have discarded hundreds of actual solutions. Charging every problem to the new method would have missed thousands already settled by an elementary old argument. I checked both kinds of old evidence, required minimality of the new certificate, and kept the claims about bounded search, eventual truth and sunk computation separate. A new proof representation settles the negative side for this family; broad terminating-computation claims still need their own witness.
