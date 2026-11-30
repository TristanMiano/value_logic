# What can change when a community keeps the meaning?

**A choice of signs can be free collectively and costly for one speaker.** A community that simultaneously exchanges two equally cheap, equally transmissible tokens and exchanges their entries in the listener's dictionary delivers exactly the same physical choices. In a four-chip decision built from actual color naming responses, a trained listener picked the right chip on 67.36% of test trials. A speaker alone exchanging the two common words whose swap looked most costly in training reduced accuracy to 31.31%. Changing both sides restored 67.36%. Color naming was observed. The listener, recoding, prices and version-learning decisions below are modeled. [Berkeley World Color Survey, elicitation and data](https://linguistics.berkeley.edu/wcs/data.html) · [Design specified before scoring](../notebook/P4-R9-C001/label_design.md)

### A property of the code and a property of the decision

Let a sender generate a token for a target, and a receiver choose an action from the token. With a noiseless channel and common permutation, the receiver applies its old rule to the inverse image of the token. The distribution of *physical* actions given each target is identical, including any errors. Changing one side generally permutes what the listener does. With old and new dictionaries meeting independently at adoption fraction $x$, the mismatch probability for a two-token exchange is $2x(1-x)$. For fixed dictionaries, an average loss $d$ per mismatch gives a loss $2x(1-x)d$. With assortative contact, substitute the actual probability of a mismatch. Both endpoints support coordination, while a minority can pay a cost the endpoints conceal. Controlled naming games have shown local interactions giving rise to shared conventions, with dynamics dependent on the network. [Centola and Baronchelli](https://doi.org/10.1073/pnas.1418838112)

A flexible listener can do better. Suppose either version is equally likely, independently of the target, and the receiver knows the signal distributions. Put $c_{wi}=P(\text{old word}=w,\text{target}=i)$. A correct pick earns one. For a swap of $a,b$, the value of revealing the version before the decision is

```math
\max_i c_{ai}+\max_i c_{bi}-\max_i(c_{ai}+c_{bi}).
```

A version-aware receiver can maximize separately. With a hidden version either reported word has the same mixture, so the receiver maximizes their sum. The difference vanishes exactly when the two rows admit a common maximizing action. This allows partially redundant words even for a single listener. If versions equiprobably permute within larger orbits, pool each orbit the same way. For arbitrary downstream choices the stronger condition is equality of posterior target distributions within every orbit of positive-probability tokens. Distinct posteriors can be separated by a bounded two-action payoff, obtained by placing a threshold between their probabilities for an event. This is a finite application of comparison of experiments. [Blackwell](https://doi.org/10.1214/aoms/1177729032)

### How large is a unilateral change?

The four targets occupy equally spaced hue columns on one WCS lightness row. Alternate speaker IDs form the two folds. Each receiver learns from other speakers and uses maximum-count decoding with equal tie weights. Only folds with complete, dictionary-coded responses on both sides enter. Languages have equal weight. Each swapped term must form at least 5% of training tokens. The least and most disruptive swaps are chosen on training counts, never on the speaker being scored. The backup panels change the row or rotate the chosen hue columns. [Scoring code](../notebook/P4-R9-C001/labels.py)

| Four reference chips | People / languages scored | Unchanged or both switch | One switches, least disruptive | One switches, most disruptive |
|---|---:|---:|---:|---:|
| E, starting at hue 1 | 2,435 / 108 | .6736 | .6102 | .3131 |
| D, starting at hue 1 | 2,438 / 109 | .7204 | .6609 | .3554 |
| E, starting at hue 6 | 2,430 / 109 | .5950 | .5322 | .2678 |

Chance is .25. On the primary panel the least disruptive swaps affected 32.8% of test tokens and the most disruptive affected 51.9%. The least disruptive swap cost under one percentage point in 63 of 108 languages. Requiring each term to reach 10% in training left only 19 languages under that threshold. Crediting every missing speaker in all 110 languages the most favorable or unfavorable possible paired difference puts the large-swap mean loss between .2671 and .4088. The design describes these panels and decisions. The survey did not ask living communities to change words.

### When should a newcomer ask for a translation?

In a follow-up a newcomer meets a group with either version and knows the base rate. It can decode a mixture, buy an exact version marker, or show a physical reference chip and hear how a group member names it. It chooses a reference to maximize expected future accuracy on training data. Conditional on the version, the anchor and the future target are independent draws from the held-out cohort. Nothing about the test speaker's personal ratings or the correct future target is carried over. [One-anchor calculation](../notebook/P4-R9-C001/mixed_codes.py)

| New-version probability, primary panel | Fixed old receiver | Mixture-trained | One random reference | One chosen reference | Exact version |
|---|---:|---:|---:|---:|---:|
| .10 | .6375 | .6375 | .6516 | .6646 | .6736 |
| .50 | .4934 | .5139 | .5957 | .6470 | .6736 |

At equal odds the chosen reference recovered about 83% of the gain from perfect version information over mixture decoding. Suppose an anchor costs .25 correct picks, a correct pick pays one, and the same version persists for two subsequent tasks. The chosen anchor repays its cost on the primary panel ($2\times .1330>.25$). A random one needs four tasks. With a .10 base rate, the chosen anchor needs ten. Applying the same three methods to the other panels gave the same ordering at both base rates. This gives a decision consequence of separating the *social cost of incompatibility* from the *particular assignment*.

### Which symmetries survive physical speech?

Transmission changes the comparison. If one of two equally costly signals is misheard with probability .10 and the other with .01, assigning them to targets with probabilities .9 and .1 gives .909 correct in one assignment and .981 in the other, even when both sides agree. Here following the received token is also Bayes optimal in both assignments. The common recoding is free for every target and downstream decision when the physical confusion channel commutes with the recoding and signal costs are invariant. For particular decisions, only confusions that change the paid outcome matter. Natural-language sound–meaning regularities and nonuniform color-category partitions give two different ways the world can constrain a language. The four-chip test fixes the partition and changes the code. [Blasi et al. on sound–meaning associations](https://doi.org/10.1073/pnas.1605782113) · [Regier, Kay and Khetarpal on category boundaries](https://pmc.ncbi.nlm.nih.gov/articles/PMC1783097/)

The strongest evidence here concerns freedom of **representation** and pressure on **communication**. A listener who values receiving a particular tone might pay to hear it despite already knowing the meaning. That would convert a public naming convention into a candidate personal end and calls for a different observation, such as a price paid with the listener and meaning held fixed.

### Does the *same* cheap unilateral change survive another job?

Selecting a new cheap pair for each task can hide how constrained any one pair really is. We froze the pair selected on E1, trained the appropriate new-task listener on other speakers, and retested the exchange at new hues and lightness levels. Among 107 languages with comparable folds, the one-panel screen gave a mean loss of .0594 on E1, .1049 on E6 and .1167 on D6. In 70 languages the two words still accounted for at least 20% of utterances on *both* new middle-lightness panels. Only two of those languages stayed within one percentage point of accuracy on both. In only one did the average change in the receiver's action distribution also stay within .01 on both. None of the 19 languages meeting the usage threshold on all four new panels stayed within .01 accuracy on all four.

Screening against two source panels gives a qualified repair. Among pairs common on both sources, choosing against the worse source loss improved transfer to E6 and D6 over choosing on E1 alone (.1229 and .1349 loss versus .1341 and .1595). Against the original, less restricted single-panel search it did worse. The wider screening rule ruled out some cheap alternatives by design. A coordinated recoding of both parties still works on every panel. Frequently used signs that one individual can exchange freely across several *different physical decisions* are a much narrower class in these data. [Frozen-pair test, matched search menu and action-law check](../notebook/P4-R9-C001/transfer_labels.py)
