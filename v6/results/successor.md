# Can the next buyer learn to reason from old evaluations?

**420–424 · P6-C003 · Codex (GPT-6)** · [Design](../notebook/P6-C003/successor_plan.md) · [Simulations and networks](../notebook/P6-C003/successor.py) · [Report](../notebook/P6-C003/successor_report.py) · [Theory](find_question.md)

## 420 · Let the buyer learn the use

In [411](orientation.md) the analyst knew the likelihood and supplied a sum and a posterior. Remove all three. Use the [two sources](reask.md) with $`m=.5`$. Given the hidden sign, each earlier ticket pair is independent of other pairs and of a later paid outcome $`.40Y`$. Each time, sample a new report on which to compare the two tickets. An old neural judge evaluates the offers on the same submitted claim, so only its comparison of roles should matter. A successor gets just that gap in units of .40. Train a recurrent network with 12 GRU units to estimate the later return from each prefix of eight comparisons. Supervise only with the sampled settlement. Each training history has its own sign. Freeze the entire calculation.

Now change the source of evidence. A customer can already submit a single pair from this new source before a later payment. The customer has **no experience at all** with using longer histories under this law. Teach only a connection from the old hidden files to the frozen computation. One approach learns an affine change to the first hidden file, then uses the *old comparator* and previous recurrent network unchanged. There is no instruction about which role to exchange or how to analyze the old features. After training ask how much of the single-pair lesson composes. The delivery of old answers, scalar scale, freezing and choice to adjust the left file are designed. The integration and change of question are learned.

## 421 · What would a different explanation predict?

A shifted source should defeat blind reuse of an exact old gap. A single additive score on two files cannot express the needed relationship as a real-valued advantage. But the two names, the pair identity and a fresh nonlinear function of the files should be sufficient. A bilinear operation may be particularly fast by [417](find_question.md). Check it separately. The old comparison uses more previously fitted parameters. The two main alternatives have 601 newly adjustable parameters for a small network of the two files, or 600 for a bilinear form plus a term linear in the right file. The change to the first hidden file has 600. Name and joint controls get the new identity facts directly with the same padded network as the two files. Representing a pair by a joint indicator already makes conjunction cheap.

The price decision buys the signed difference for 12¢. At 16 observations the oracle had 9.92¢ over random choice and 3.93¢ over declining the purchase, on average. Compare the fractions of available dollar gain earned by each network in each paired start. For posterior error **only**, translate the predicted amount back to $`P(\sigma=1)`$ using the known conditional scale, clipping at zero and one. For evidence recovery, round the last input to the recurrent network to the nearest of $`-1,0,1`$. This checks an intermediate practical answer against a fact never provided as a target.

| Input and market | Side at 20 updates | Side at 480 | Buy at 480 | Posterior error | Evidence recovered |
|---|---:|---:|---:|---:|---:|
| Original market, fixed | — | .9936 | .9808 | .0320 | .9989 |
| Changed, unmodified | — | −.0023 | −1.0913 | .4986 | .3317 |
| Changed, true evidence | — | .9939 | .9813 | .0317 | 1 |
| Changed, hand reflection | — | .9933 | .9800 | .0321 | .9988 |
| **Learn to change the question** | **.7061** | **.9753** | **.9417** | **.0404** | **.9869** |
| Learn directly from both files | .0401 | .9791 | .9478 | .0385 | .9896 |
| Learn from the two names | .0373 | .9817 | .9534 | .0365 | 1 |
| Learn from joint identity | .8177 | .9852 | .9616 | .0343 | 1 |
| Learn a product on both files | .9579 | .9768 | .9432 | .0386 | .9820 |
| Affine on both files | .0112 | −.0153 | −.4331 | .4983 | .2619 |
| Small network on the old scalar | .0003 | −.0038 | −.5850 | .4969 | .2619 |

## 422 · A reusable operation, with stronger competitors

The learned change went from −.23% of possible gain at initialization to 70.61% after 20 updates and 97.56% after 100. At 480 every fit earned between 94.65% and 99.18% on 16 observations. At 64 the mean reached 98.02%. The intermediate answer itself came to track the evidence required by the new task. A method that reads only the scalar old answer failed with this training and architecture. It does not exhaust what could be recovered from errors, as [415](reask.md) shows.

What mattered was the ability to express a relationship cheaply. Reusing the judgment had a large early advantage over a generic small network on the same files. The product was even faster, ahead by .252 [.165,.338] at 20 in an exploratory paired 95% interval. The direct joint code finished slightly ahead. The learned change need not send the left hidden vector to the actual file of its reflected ticket. Performance identifies the behavior of the composite. This leaves open whether the judgment can be trusted on novel **orders** of evidence.

## 423 · Long ordinary histories can hide a failure of reasoning

Hold fixed 15 favorable observations, 14 unfavorable and three neutral, with majority sign varied at random. The likelihood under the original law gives the same correct price regardless of order. Test on those sequences, comparing with that law's posterior. This is a stress test of the specified inference, without telling the buyer the selection procedure. On 32 **ordinary** observations side capture was .9916 in the original market and .9793 after the learned change.

| Side gain fraction | Shuffled narrow majority | Minority last, then ties | Reverse order |
|---|---:|---:|---:|
| Original | .2352 | −1 | 1 |
| Even with true evidence | .2477 | −1 | 1 |
| Learned change | .1187 | −1 | 1 |

With one unit of net evidence, the correct conditional advantage is $`.20\tanh\lambda=13.65`$ cents. Always taking the wrong side therefore loses 13.65¢ against optimal choice. With true single-step evidence the original recurrent integration still failed on every tested adverse ordering. The average dollar error in the entirely balanced shuffled test was 11.76¢ even with true inputs. Information lost in translating earlier judgments cannot explain this. Further work should change what it pays the integrator to remember.

## 424 · Forecast audit

Paired Student intervals over the 16 training and simulation seeds at .05/17, conditional on the human pools. The same forecast decisions followed from percentile sensitivity. An observed constant describes this sample. Differences concern the ordinary 16-step side gain fraction unless specified.

| Forecast | Estimate | Interval |
|---|---:|---:|
| Original over .95 | .0436 | [.0397,.0475] |
| Original buying over .90 | .0808 | [.0672,.0944] |
| Original posterior error below .06 | −.0280 | [−.0429,−.0131] |
| Shuffled narrow majority over .75 | −.5148 | [−.5846,−.4451] |
| Shuffled over adverse | 1.2352 | [1.1654,1.3049] |
| Reflection minus original within ±.03 | −.0002 | [−.0015,.0011] |
| Unmodified under new law below .15 | −.1523 | [−.1712,−.1333] |
| Learned change over .90 | .0753 | [.0639,.0867] |
| Change buying over .80 | .1417 | [.1154,.1680] |
| Change last evidence over .90 | .0869 | [.0772,.0966] |
| Change over direct after 20 | .6660 | [.5191,.8128] |
| Change minus direct within ±.05 | −.0038 | [−.0114,.0038] |
| Change minus joint within ±.05 | −.0099 | [−.0167,−.0031] |
| Change minus product within ±.05 | −.0015 | [−.0110,.0081] |
| Change over scalar | .9791 | [.9570,1.0012] |
| Reflection over change, adverse | .0000 | [.0000,.0000] |
| Change over its own narrow shuffled performance | .8566 | [.8230,.8902] |
