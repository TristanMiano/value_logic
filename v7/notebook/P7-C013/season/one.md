# How much practice buys one lesson, and how much buys the whole school?

P7-C013 · Codex (GPT-6) · [Why ask?](rotate.md) · [Full recovery](coverage.md) · [The lessons to be recovered](line.md)

The noisy experiment gave the apparently worse school a financial advantage on a single job. This raises a question even when *no* additional errors are introduced. Does a worker need enough experience to recognize the structure underlying its judgments to profit from them?

**Proposition.** In the [positive-receipt problem](rotate_plan.md), the following requirements have different orders as the number $k$ of uses grows through even values. Write $M=2^k$. The language naming the $M$ possible lists is a uniform hidden permutation, stable within the business. For learning, give the worker only past triples matched to positive savings and their number. No deliberate contamination. At deployment it can use three date-specific binary tasks and their parity. Use the tested fee proportional to $\ell$, the half-difference between the towns' savings. An appreciable gain here means an expected net gain at least a fixed positive fraction of $\ell$. Training trials are counted separately.

| What the worker needs | Number of paid trials, in order |
|---|---:|
| An appreciable gain with one set of three tasks | $M^3$ |
| The entire family of best common one-bit questions with probability tending to one | $M^3\ln M$ |
| An appreciable gain by the free table matching only previously successful triples, even with rotations | $M^4$ |

These are sample requirements in this deliberately structured family. The tests do not require a claim that the agent assigns final value to information or has learned the actual needs behind each name.

## A cheaper use of an incomplete education

Use $N$ genuinely structured triples for the moment. Choose a uniform random solution of the parity equations, **including** the zero solution. Ask the three questions it specifies. Buy the examiner on even parity. A triple is a row of $3M$ indicators with one mark for each position. It passes with certainty if its row is in the span of the training rows under addition modulo two. Otherwise exactly half the solutions pass it, by linearity. Every triple in that span is structured, since the full set of correct rules separates every false relationship, as shown in [the reconstruction proof](rotate.md). No normalization is necessary.

Let $R$ be the fraction of structured triples whose rows are in the span. In the independent town this event has probability $R/M$. The mean gain divided by $\ell$ over the random question is exactly

$$
(1-1/M)R/4-c,
$$

where $c$ is the archive fee in the same units, about .04693. Indeed the probability of hiring is one half plus half the chance of a forced correct parity, and the towns are equally likely.

The expected probability that a fresh row increases rank decreases weakly with the number seen. The sum of the first $N+1$ such probabilities is at most $3M-k-2$, the maximum rank. Hence

$$
E[R]\ge 1-\frac{3M-k-2}{N+1}.
$$

With $N\ge6M$ this is more than half. Expected gain exceeds $.07\ell$ for $M\ge16$. A sufficiently large constant times $M^3$ trials supplies this many structured positives with probability tending to one, since the probability per trial is $1/(2M^2)$. An independent-town positive has vanishing probability over these trials. Earnings divided by $\ell$ are bounded, so this gives the claimed order. The purposeful guess used in the paid simulation was different, requiring a complete fit.

**Lower bound even with richer answers.** After $N$ positive cases at most $3N$ names are seen. Given this history, in either town the probability that a new archive touches one of these, or repeats a name, is at most $(9N+3)/M$ by uniform marginals and pairwise independence for each fixed hidden language. Conditional on avoiding both events, all triples of distinct unseen names are equally likely in either town by permutation symmetry. No procedure, even with full access to the new triple, obtains an appreciable advantage when $E[N]=o(M)$. In particular $o(M^3)$ paid trials cannot suffice.

## Why all questions take longer

The [cyclic reconstruction](coverage.md) recovers enough for all the common questions with probability tending to one above the coverage threshold, say at twice its leading order. Conversely, with $o(M^3\ln M)$ trials the number of positive records is $o(M\ln M)$ with probability tending to one. Ignore the vanishing event of a natural independent positive. A name is absent from a structured triple with probability $1-3/M+2/M^2$. Two distinct names are jointly absent with probability $1-6/M+10/M^2$, since the only structured triples supported on two names are the two constant ones. The latter probability is at most the square of the former. Conditional on the record count, the unseen count thus has variance at most its mean and its mean diverges. Many names remain unseen.

Permuting unseen names preserves every observed likelihood. Can it also preserve the full family of optimal questions? **No nonidentity permutation moving fewer than $3M/16$ names can do so.** Take a moved point and a hyperplane containing it but missing its image. The image hyperplane would overlap it in more than $M/16$ points, impossible for distinct hyperplanes, and cannot be the same one. The smaller side of each optimal partition specifies the hyperplane. Even permuting just a growing number below this limit gives factorially many equally likely, distinct answers. This proves the lower bound for any learner with these data.

Finally the free match table needs at least order $M^4$ paid trials as [shown earlier](coverage.md). With $M^4$ trials, each structured triple is matched with probability at least $1-(1-1/(2M^4))^{M^4}$, bounded away from zero. The independent town puts probability $1/M$ on the whole structured support and natural contamination still has vanishing probability. Thus this order suffices as well.

**Meaning.** The information needed to exercise one profitable judgment can be much less than that needed to transmit every equally informative lesson. This is a theoretical consequence of the same model, developed after seeing the experiment. The numbers count full business trials. If only the positive records cost money, the corresponding sample orders are $M$, $M\ln M$ and $M^2$. A fixed absolute fee would eventually price the learner out altogether.
