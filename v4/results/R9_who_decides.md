# Wanting the decision right

A person may care about **being the one who decides** even when they can forecast the delegate's decision well. This gives W9 a family distinct from wanting a particular good, wanting to see the answer early, or wanting some extra options in case circumstances change. The public may have a reason to offer everyone a choice of whom to trust while the best assignment differs among people.

### Evidence from real decisions

In Bartling, Fehr and Herz's project game a principal specifies what effort by a delegate would justify ceding control. At that boundary the participant has generated two comparable lotteries over *both people's payouts*. Later, outside the delegation setting, they price those lotteries as externally given prospects. Under the authors' comparison, the delegation lottery's certainty equivalent minus the control lottery's certainty equivalent is the estimated premium for holding the right. Normalize by the latter equivalent to compare stakes. Choices had real payment consequences. This is an inferred compensating premium. The subject did not simply pay the reported percentage as a posted fee for a right. The original authors tested rival interpretations. In a separate control 91% of their principals would pay nothing just to roll the dice themselves. Owens, Grossman and Fackler separately found excess self-betting in a quiz after eliciting beliefs about both players' performance. [Project experiment](https://doi.org/10.3982/ECTA11573) · [Quiz experiment](https://doi.org/10.1257/mic.6.4.138)

Buffat, Praxmarer and Sutter repeated the ten project games with individuals and added teams. We used their replication archive, which also distributes the original principal records. Recompute the premium from its two certainty equivalents, count one decision per team and keep the original main treatment. [Replication and team extension](https://doi.org/10.1016/j.jebo.2023.03.019) · [Versioned data](https://doi.org/10.17632/h3p9zx6wkp.1) · [Scoring design](../notebook/P4-R9-C001/rights_design.md) · [Checker](../notebook/P4-R9-C001/decision_rights.py)

| Ten projects per decision maker | Original individuals | Replication individuals | Replication teams |
| --- | ---: | ---: | ---: |
| People or teams | 69 | 60 | 30 |
| Average premium, fraction of the control certainty equivalent | .167 | .170 | .176 |
| Median of the ten-project averages | .136 | .145 | .107 |
| Positive average premium at **both** stake levels | 53 | 42 | 20 |
| At least one positive and one negative single-game estimate | 54 | 46 | 22 |
| Mean premium in the two games with aligned project interests | .225 | .193 | .237 |

Many participants valued the right across both low stakes and their doubled counterparts. Most also had estimated premiums of opposite signs across single projects. Measurement error and context sensitivity can both contribute. Aligned interests over project identity still leave questions about effort, responsibility and the act of deciding. Both parties received real payoffs.

**A successor's decision.** Fit a person's mean premium using eight projects in which the parties' interests conflict. On the other two projects, ask whether reserving the right for that person would cover a hypothetical fee. Compare the induced decision with its measured premium minus fee on each held-out project. Score the amount lost from granting when below the threshold or declining when above. A stringent common comparator chooses the best single response **in hindsight separately for each of the two games**. A second common rule can be deployed: use the means from the original individuals for the replication cohorts and vice versa. This is transfer across project types, independent of the order in which they appeared.

| At a fee of .25 control equivalents, mean forgone measured value | Common rule from other cohort | Best common rule in hindsight | Own eight-project history |
| --- | ---: | ---: | ---: |
| Original individuals | .147 | .141 | .108 |
| Replication individuals | .139 | .136 | .121 |
| Replication teams | .164 | .156 | .058 |

The own-history advantage over the best common rule survives dropping any one participant or team in each cohort. Capping each normalized premium at magnitude one leaves gains of .012, .015 and .048 control equivalents per decision. At **zero fee**, the other-cohort common rule scores .065, .075 and .059, against the own-history rule's .089, .075 and .069. For a low-cost decision, using broad agreement to grant the right often sufficed. A costly decision gave the successor a concrete reason to ask whose right it was. These new fees are evaluation thresholds on the archived measures; project participants did not face these counterfactual offers.

### Separating the right from its ordinary uses

A procedural stake $\gamma_s$ can be measured in an explicit model. A holder facing private circumstance $s$ can decide or delegate. Their subjective distributions for future material outcomes are $K_s$ and $D_s$. Other values, including responsibility to a beneficiary or later sanctions, must be included among those consequences if they matter. For outcome utility $u_s$ in common money units and extra effort cost $h_s$, the gross premium for personally deciding is

```math
w_s=\gamma_s+E_{K_s}u_s-E_{D_s}u_s-h_s.
```

If the two laws coincide **conditional on the holder's information**, the material term cancels. For a bounded range $L_s$ of outcome utility and total variation distance $d_s$ between the two laws, $\gamma_s$ lies between $w_s+h_s-L_sd_s$ and $w_s+h_s+L_sd_s$. This follows by summing utility differences under a coupling with mismatch probability $d_s$. For a .12 premium, .02 effort cost, outcome range one and distance at most .04, at least .10 is attributable to the procedural term under these assumptions. This model gives an identification condition. We did not fit these particular numbers or this utility model to the experimental participants.

Equal *population* distributions of outcomes can be insufficient. Two equally numerous types need opposite items. A person selecting for herself always gets the matched one; a random delegate chooses the same overall item frequencies and matches only half the people. A one-unit prize for a match alone explains a .50 premium for control. Conversely, give each person a credible delegate who implements the same type-contingent choice and equalize effort, public credit and future opportunities. A remaining willingness to pay to decide identifies something valued about the procedure in the stated model. The direction can also favor genuine delegation. In an allocation experiment, delegating could shift subsequent blame and its monetary consequences. Keeping a private right, exercising it, having others acknowledge it and escaping responsibility are different outcomes. [Bartling and Fischbacher](https://doi.org/10.1093/restud/rdr023)

**Place in the taxonomy.** Assigning a right can be an instrumental way to use private information, a personally valued experience, or an externally grounded protection against being overruled. The strongest evidence here is a willingness to give up some lottery value across consequential projects, with substantial variation in how much. Whether people would still pay after verified displacement of their underlying preference, or under completely matched subjective histories and social consequences, remains open.
