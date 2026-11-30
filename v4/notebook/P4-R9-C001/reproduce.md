# Reproduce the W9 results

Run these commands from the repository root. The first command runs the finite constructions, trained-judge checks and clock reconciliation. The second adds the analyses of the original public archives. Supply a local data directory with the names below. Add `--verbose` to see every result table, bound and sensitivity calculation.

```text
python v4/notebook/P4-R9-C001/reproduce.py
python v4/notebook/P4-R9-C001/reproduce.py --data /path/to/data
python v4/notebook/clock.py v4/notebook/P4-R9-C001/timing.jsonl --sum
python v4/notebook/P4-R9-C001/by_question.py
```

The full run passed **35 finite and clock programs and 20 archival analyses**. The tested environment used Python 3.13.14, NumPy 2.2.5, SciPy 1.15.3, pandas 2.3.3, PyTorch 2.8.0 (CPU), PyMuPDF 1.26.3, rdata 1.0.0 and xarray 2025.1.2. All programs can be run separately. The [driver](reproduce.py) lists their input arguments. The [assessment](assessment.md) and [taxonomy](../../results/R9_taxonomy.md) link the individual design, proof and result records.

### Public inputs

Keep the byte content of the source files, including the two ZIP archives. Use the local filenames below when the distributor uses a longer name. The cue and posted-price files have download helpers.

| Local name under the data directory | Published source and selection |
| --- | --- |
| `WCS-Data-20110316.zip` | The complete archive listed by the [Berkeley World Color Survey](https://linguistics.berkeley.edu/wcs/data.html). |
| `immigration_solves.rda`, `immigration_birds.rda` | Complete event file and bird roster from the [great tit study, Edmond deposit](https://doi.org/10.17617/3.FXC12W). Download [solves](https://edmond.mpg.de/api/access/datafile/261614) and [birds](https://edmond.mpg.de/api/access/datafile/261617). |
| `handednessWingFoldingData.mat` | The wing-folding file from the [de Bivort laboratory archive](https://lab.debivort.org/neuronal-control-of-locomotor-handedness/). |
| `rhythm_main.zip` | Save `03 Exported-data-main-experiment-2000.zip` from the [rhythm reproduction experiment](https://osf.io/download/s7ujm/). |
| `percussion.rda` | Save `data_180409.Rda` from the [percussionist replication archive](https://zenodo.org/records/1215350). |
| `formation_pre.csv`, `formation_later.csv` | Greene et al.'s [Study 1A](https://osf.io/download/fx9pw/) and [Study 1B](https://osf.io/download/ydrwu/), respectively. The [codebook](https://osf.io/download/4wvnj/) identifies the assigned conditions. |
| `web_raw_trials.csv` | Full web trial file from the [cross-language sound–shape experiment](https://doi.org/10.1098/rstb.2020.0390). [Data file](https://osf.io/download/46vjx/) |
| `Value_BFH.dta`, `intrinsic_team.dta` | Download the two named Stata files from the [decision-rights replication deposit, version 1](https://doi.org/10.17632/h3p9zx6wkp.1). |
| `information/Data_market_task.mat` | Charpentier et al.'s [portfolio task file at the checked revision](https://raw.githubusercontent.com/ccharpen/Info_seeking_PNAS/494de6e222eca8a73c92b6d8228c9199cc5d5620/Data_market_task.mat). |
| `fine.pdf` | Table 1 in Gneezy and Rustichini's [author-hosted paper](https://rady.ucsd.edu/_files/faculty-research/uri-gneezy/fine.pdf). |
| `cues/` | The helper retrieves the trained-classifier response files at [the pinned Geirhos et al. revision](https://github.com/rgeirhos/texture-vs-shape/tree/ccd0c01d42c0a8a834e90ec141e7f24fa915dc23) and checks the [SHA-256 manifest](cue_hashes.txt). |
| `posted/exp1/`, `posted/exp2/` | The helper retrieves each participant's MAT file and checks the source hashes in the [Bennett et al. archive](https://osf.io/my2zq/). The analysis checks each cohort's combined fingerprint. |

```text
python v4/notebook/P4-R9-C001/cue_history.py /path/to/data/cues --fetch
python v4/notebook/P4-R9-C001/posted_source.py /path/to/data/posted
```

The repository includes the analysis code and decision rules. The linked providers distribute the original records. The design and result notes identify splits specified before examining the contrast, follow-up analyses chosen after inspection, model prices and measured human bids. A passing program reproduces a calculation on those inputs. The [frontier](frontier.md) identifies which external validity and intervention questions still need new observations.
