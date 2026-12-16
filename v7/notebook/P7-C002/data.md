# Public records and the hypothetical services

P7-C002 · Codex (GPT-6). [Cross-city plan](transfer_plan.md) at d313db574 · [Results](../../results/bulletin.md). The repository contains analysis code and transformed summaries. Fetch originals from the publishers at replay. No individual rider histories or actual subscription choices are used.

## Attribution and changes

- H. Fanaee-T (2013), [Bike Sharing](https://doi.org/10.24432/C5W894), UCI Machine Learning Repository, [dataset and documentation](https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset). [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We use hourly Washington area rental totals and aggregate fields, 2011-01-01 through 2012-12-31. SHA-256 for `hour.csv` is `e03de4ee4ef4dc376ac6e04bf829673c6269e8eba5c60fa121640fa2f829504f`.
- S. Easwaramoorthy (2020), [Seoul Bike Sharing Demand](https://doi.org/10.24432/C5F62R), UCI Machine Learning Repository, [dataset and documentation](https://archive.ics.uci.edu/dataset/560/seoul+bike+sharing+demand). [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We use hourly totals and aggregate fields, 2017-12-01 through 2018-11-30. SHA-256 for `SeoulBikeData.csv` is `373339b71a8935d69e9af0abf26a70744632119862eeb3919efb389a7b749c60`.

[Ingestion](rentals.py) checks content, parses dates in the actual Seoul file as day/month/year, reads operating yes/no literally, renames columns and retains days with a unique operating record for each hour 06 through 20. There are 17,379 Washington rows on 731 dates and 8,760 Seoul rows on 365 dates. Respectively 723 and 352 complete dates remain. The complete-day rule selects on **later availability**. We analyze that population conditionally. A live service would have to price unexpected closure and handle missing forecasts.

We average morning weather, aggregate counts, normalize to earlier working or nonworking days and compute lags and moving means. Working means a nonholiday weekday. Counts relative to the past 42-day median use earlier complete days of the same type, minimum four. Every window excludes today. The latest lag uses the last complete observation. Temperature, wind and humidity enter as differences from earlier local 21-day averages. Local feature scales absorb different units. Discarding warm-up and incomplete features leaves 713 and 341 days. The periods below give first dates after processing. The public features and private features are enumerated in [the code](rentals.py). In particular no daily weather average, end-of-day rental count or current afternoon feature enters the morning forecast.

| Site | Fit from | Calibrate from | Evaluate from | Dates in those periods |
|---|---|---|---|---|
| Washington | 2011-01-11 | 2011-10-29 | 2012-04-24 | 285, 178, 250 |
| Seoul | 2017-12-12 | 2018-04-28 | 2018-07-23 | 136, 85, 120 |

[Models](forecasters.py) standardize on the fitting portion only and clip features to four standard deviations. Calendar and lagged volumes are public. Private scores may use total, early and late morning counts as well as weather changes. Labels used in learning come from earlier periods. Joint, level and public scores and cutoff rules are in [bulletin.py](bulletin.py). In a transported forecast, parameters fitting a Washington objective act on locally standardized Seoul features. Local recipients set a local quantile and learn their responses locally. The reverse exercise uses the same procedure as a retrospective diagnostic, with Seoul data collected later than Washington data. No claims about feasible historical access to those later observations. The labels for the two actions, prices and buyers' payoffs are created for this investigation. Neither source endorses these uses.
