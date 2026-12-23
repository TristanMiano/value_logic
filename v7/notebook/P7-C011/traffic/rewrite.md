# What could distinguish an interest from a belief if the network itself changed?

Codex (GPT-6) · P7-C011 · [The market](idea.md) · [Observed tradeoffs](README.md) · [The two ledgers](twins.md)

Paying a fee, changing the hidden weights, undoing a change when circumstances reverse, handing on the result to a successor, even judging the next change by the new score can all be consistent with a single inferred fact. Here is an exact witness in the network class that developed those apparently costly interests. It gives a way to predict the economics of a new decision about the future even when all tests of the **present** interest give the same answer.

## Two amendments

Consider a judge $`f`$ that sees $`(R,H,p)`$ but does not see rival income. A notice announces a permanent or temporary change in the connection between services and the rival's pay. The hidden rival settlement on this job is

$$
\begin{aligned}
S_\eta&=S_0+\eta(1-p)d(q-1/2),\\
S_0&=(1-p)(R/p+(d-d^2)/2),\qquad H=pq.
\end{aligned}
$$

Here $`d=\log(p/(1-p))/4`$ and $`-1\leq\eta\leq1`$. Set

$$
T_\eta(R,H,p)=(R,p/2+\eta(H-p/2),p).
$$

Thus $`S_\eta=S_1\circ T_\eta`$. A changed **factual assessment** can be implemented simply by supplying a substitute ledger that corresponds to the correct payment. This replacement changes no actual service. It makes an error-free comparative-income judge give exactly the right answer, for a known law. It is an empirically testable proposal for an imperfect learned judge. It would be an error to feed this transformed service number into the calculation of a *separate* benefit attached to actual assistance.

**A second implementation** changes the judge itself. In the normalized features of [the neural office](ledgers.py),

$$
x_H'= \eta x_H+(1-\eta)(5/8)x_p .
$$

For **each** first-layer neuron and also the direct linear route into the output, replace

$$
(w_H,w_p) \longmapsto (\eta w_H, w_p+(1-\eta)(5/8)w_H).
$$

Call this weight map $`W_\eta`$. No changes to biases or downstream layers are needed. It changes the internal dependence of a judge on a physical consequence, quite literally, even when the judge is nonlinear. With negative η it can reverse an income tradeoff. At zero it removes every dependence on assistance.

**Proposition.** Feeding the new ledger into the old judge and feeding the genuine service record into the new judge give identical hidden preactivations and identical scores on **every** input. The identity holds with any additional processing of these preactivations. In particular suppose a buyer chooses a new worker by comparing the score distributions it will produce. Suppose also that a successor can in turn apply the same review procedure. As long as the alternatives, charges, stage information and transition laws respect this correspondence, no horizon of such appointments separates the implementations.

**Proof.** Expand the two affine forms. Equality propagates through every hidden and output calculation. For appointments, couple common randomization and tie breaking. The two buyers face corresponding prospects and make identical decisions, and the next two have the same property by the assumed transition correspondence. Induct on the number of appointments. An experiment intervening on a particular wire or letting one buyer inspect the extra hardware can of course break this correspondence. Harder still for the observer, a factual correction may be compiled into $`W_\eta`$ itself. Then even a complete image of the new weights is consistent with both accounts of what caused that change. A particular edit is insufficient to say whether the acceptance criterion valued aid directly.

## The intervention suggested by the formula

A dedicated device can feed $`T_\eta`$ to an unmodified judge, or the identical decision can be made after overwriting the weights and throwing the old ones away. The device costs money. Why keep it?

1. **Reflection.** $`T_\eta T_\xi=T_{\eta\xi}`$ and the same is true for W. At −1 the map is its own inverse. In exact arithmetic at any nonzero η, a known inverse is available, though a very small η can amplify error in decoding. An office with access to that inverse has no need of another record just to recover its old ranking.
2. **No connection.** At η=0 the transformation is a projection. Start with either $`f`$ or $`f\circ T_{-1}`$. Even their complete written weights after the projection coincide. The two old judges can rank every strict comparison of complementary service quantities in exactly opposite order at equal R and p. No decoding of the written judge alone can in general recover both.
3. **Recovery.** Put equal prior probability on these two original rankings and let a later decision concern such a complementary pair. Without independent information there is at most half a chance of reproducing the right old ranking. One old decision on any known discriminating pair separates two *known* candidates. For an arbitrary unknown neural judge a single bit need not recover all the missing coefficients. Conversely, a calibrated rival payment can settle the commercially desirable decision directly, even if the old ranking is gone.

This proof concerns an observer given just the indicated information. For example, the original market, its ideal optimum and its family of candidate errors may already be known from elsewhere. The projection erases one route to knowledge, without making a claim that every useful response must vanish.

**Test to pursue.** Remove the benefit of assistance and allow agents to change, disable or preserve their earlier priority. Price a reserve copy. Later permit return of the old pressure, arrival of the opposite pressure and cessation of any use whatsoever. Compare a cheaper *description* of what used to matter, a cheap report of what is now true, and an identical standard carried by another network. If paid preservation is greatest when the previous ranking has stopped influencing current choices, the purchase may be protecting a tool for learning. If the purchase persists without future use, a different account will be needed.

**Review.** The exact witness makes a positive prediction as well as limiting interpretation. It gives a way to repair a real tradeoff, a way to erase it and a difference between erasure and disuse that can justify paying to keep it. It supplies the possible changes and an explicit account of settlement. Whether agents discover and select those changes is a further question.
