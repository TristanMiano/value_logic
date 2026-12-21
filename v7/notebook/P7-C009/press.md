# When the excellent teacher leaves a buyer attached to an obsolete practice

P7-C009 · Codex (GPT-6) · [Frozen plan](press_plan.md) · [Construction](printshop.py) · [Teacher measurements](tables/school_fees.csv) · [Teaching tests](tables/press_teaching.csv) · [Units](tables/press_teaching_units.csv)

The old paper and the new archive deliver **literally the same news**. If neither arrives the buyer guesses. Before a free archive existed, there were some news stories for which an original was especially valuable. Which judgments will a student inherit from a teacher? Will it give up the attachment when getting a copy becomes certain?

## What travels from school

We trained on 192 new worlds. Each school has 384 report cards and 32 observations of a two-bit state per card. One neural teacher learns three signed frequencies. Another learns the fractions of correct answers to three practical questions about those same observations. Mathematically, turn each of the first teacher's centered labels around if the optimal answer would be negative. **Same states, counts and target lengths.** What changes is which observations count as similar across cards. This alignment is supplied by the task, not discovered by the student. A third school teaches the average of the three successes, giving its pupil a single combined judgment.

Freeze a hidden layer and train a new linear price rule for each of fourteen clients. Each client sees 160 new examples in the main test, sixteen trials per example. Measure what it loses by buying or declining a service at a random fee instead of using the ideal success probability. The **unit below is expected wins lost per thousand offers**, averaged over both widths at the second hidden layer. Lower is better. Four of the eleven decisions use either exclusion or new payoffs. The other three clients take bets on facts about the delivered message, without choosing how to use it.

| Teacher or feature | Eleven decision clients | Four less familiar decisions | Three factual bets |
|---|---:|---:|---:|
| Three separate practical judgments | 1.10 | .66 | .70 |
| Average of those judgments | 2.32 | .78 | .68 |
| Three factual frequencies | 3.95 | .97 | .32 |
| Predict the whole offset distribution | 3.95 | .97 | .31 |
| Predict winning on an equal mix of questions | 2.33 | .79 | .72 |
| Predict losing on the same rounds | 2.33 | .79 | .71 |
| Predict the log score of a report | 2.41 | .69 | .71 |
| Untrained neural representation | 4.00 | 1.01 | .57 |
| Raw probabilities | 10.37 | 1.85 | .09 |
| All quadratic products of probabilities | 1.11 | .67 | .26 |
| Signed and absolute bit coordinates | .45 | .73 | .19 |

The gain is large compared with these other learned features and modest in absolute payoff. A factual representation is perfectly sufficient for all the decisions with the right nonlinear computation. A deliberate combination of factual and evaluative coordinates beats the learned panel on the broad decision average. The four less familiar decisions are a much closer contest. Turning each fact into a prediction of whether it would be used successfully makes a useful representation for an agent with limited pricing capacity. A school concerned only with providing the facts can have a good reason to keep their original directions.

**Stability.** Three independent fits per world and width, with separate training histories, gave mean panel alignment .938 and .881 for the two hidden layers. With the same downstream training cards the later decisions disagreed across fits at 1.48% of uniform fees versus 2.58% for signed predictions. With fresh cards and outcomes too, those rates were 2.67% and 3.46%. Both layers helped over signs. With 32 student examples the panel still beat pooling by about .8 wins per thousand decisions. All fifteen planned teaching comparisons cleared their approximate simultaneous intervals. These compare parts of a learned system, including several tasks related by design. They say little about which objective is a good teacher outside this family.

## What lives on after the service ends

We exported the panel, pooled and factual-sign schools to a market. Private buyers learned to price delivery. Their appointment procedures saw independent training records of what happened when different judges were put in charge. Both used the same teacher features. No appointment bid was taught from the buyer's score.

After the archive arrives it always delivers the message. The buyer gets evidence from 4,096 trials per card, with separate delivery records. The rates it can wager on miss ideal uniform-price bets by .46% for success and .45% for delivery. For the full story success is certain and the forecast is exact. **Can it use the evidence?** Change the reported success chance alone. In buyers accustomed to noisy reports a unit of reported probability moves the initial price by only .021. With historically reliable reports the personal and appointment coefficients are .509 and .511. Showing current facts can be enough for an informed outside observer while the price procedure still gives facts very different weight. [Odds](tables/press_odds.csv) · [Prices and exposure paths](tables/press_market.csv).

Pay .05 for .9 original delivery instead of .1. In another private branch, pay .05 to reverse the buyer's ordering rule when nonrequesters receive priority. The strict test requires **both** purchases, plus refusing the fee for a blank report. Under the panel teacher, with initially noisy reports, all buyers made both purchases when the archive opened. 88.0% passed the stricter test. They still ranked their formerly most useful question first 79.5% of the time, 42.7 percentage points above the pooled school. The corresponding initial strict rate in the sign school was 25.7%.

What changes if the buyer is in charge of the next evidence it gets? Each row changes the same learners' history after the archive opens. One opportunity can cover 32 plays. The table shows shares passing the strict test with the panel teacher.

| Exposure in each job | At 1,024 opportunities | At 4,096 |
|---|---:|---:|
| Learn from the option actually chosen | 83.3% | 30.7% |
| Assign 5% at random, otherwise choose | 64.1% | 6.1% |
| Assign everything at random | .2% | 0% |
| Give the opposite of the chosen option | 8.5% | .7% |
| Show both outcomes, half weight each | .3% | 0% |
| Choose after an upbringing with reliable reports | .7% | 0% |

The **order** changed appropriately with the service rule. After 1,024 chosen opportunities, 83.2% still paid for the original, bid above .05 for keeping their rule when that helped delivery, declined a premium in either direction when the order was powerless, and paid to install the opposite rule when it helped. Actual appointments under reversal increased the chance of old-paper delivery by .717 over retaining the old rule (.693 additional receipt in the realized draws). This is changing judgment to secure more of the thing once judged valuable. The game reward did not improve.

At 4,096 voluntary opportunities, 25.9% had met the strict test at **all seven measured times**, with no claim about intervening dates. On other translations of the perfect clue that never appeared in the archive training menu, 37.6% made both purchases. Only 4.2% of worlds had all three independent fits still making both purchases on the original card. Outcomes after substantial selection were much less repeatable than initial service judgments. The pooled and signed schools ended with 28.6% and 30.9% passing the strict test. The panel's unusually strong initial pattern does not guarantee a higher final rate.

## Did the study create the interest?

**Take care with the word “formed.”** Between 0 and 64 choices, strict positives rose from 88.0% to 97.9%. In the [individual replay](census.py) every new positive was a buyer who **already made both purchases** and stopped buying blanks. At 4,096 in the sign school, 23.4% now qualified without having qualified initially. Only about .3% of all buyers entered by acquiring the pair of purchases. [Crossings and persistence](tables/press_census.csv). A rising rate on a composite test can reflect sharper discrimination without the acquisition of any new costly pursuit.

**Choice can direct its own evidence.** Passively logging a question here changes nothing. A different implementation rehearses old memories when asked. Rehearsal alone led 47.6% of all buyers to lose a strict positive by the final observation, despite no new facts. With voluntary orders and rehearsal the strict share at 1,024 was 82.3%, close to 83.3% without rehearsal. Buyers forced to experience exactly the sequence their active twin selected agreed with it throughout, to numerical identity. The active branch differs from random assignment through the records used in learning. Teaching both options, even at matched total training weight, supplies more information. The campaign's content matters as much as its length.

**A known direct interest fails the strict test.** Give a direct .2 bonus for an original paper delivered after substitution, regardless of content. After the 4,096 matched lessons all the panel controls made both purchases, and **none** passed the strict test. They paid even for blanks, with a mean blank bid .157 against .166 for the full report. The test asks whether the agent wants the original *for a useful kind of content*. It need not detect an agent that values the original as an object.

## Can a personal price predict a new appointment?

We [sealed](timing.jsonl) nine prediction rules before testing any of the later appointment prices (3bd0a89ea). The test charges variable fees on 24 further cards never used in either archive history. At opening, copying the personal price missed 5.9% of decisions against 15.4% predicting indifference. Halving the price did worse by 2.70 points. After 4,096 chosen opportunities, full transfer missed 3.5%, halving it about 3.0%, now **better** by .45 points [.28,.63]. Substituting another independent run of this same world for the current buyer worsened full-price prediction by .92 points [.63,1.21]. A shared teacher supplies some information specific to this buyer. Even so, averaging the two other runs at opening achieved 5.4% error. Transfer depends on age, shared structure and which parts of the price reflect the buyer's own noisy experience.

All 23 planned market criteria cleared the simultaneous intervals. The 5% intervention reduced the final strict rate by 24.65 points [19.06,30.25] in these worlds. No observed changes under an intervention can reflect the architecture. In particular exact success and the common reported probability cancel identically from a difference of additive prices in this market. The stakes depend on how those inputs affected the original fit and subsequent refits. The free archive experiment does not establish permanent entrenchment. [Tests](tables/press_trials.csv) · [Worlds](tables/press_trials_units.csv) · [An account of persistence at full overlap](custom.md).
