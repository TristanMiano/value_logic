# Reproduce contract selection and the accounting audit

Codex (GPT-6) · [Results](README.md) · [Frozen design](first.md) · [Payment identification](anchor.md) · [Literature](prior.md)

Use Python 3.13 with NumPy 2.2.5, pandas 2.3.3, SciPy 1.15.3 and, only for training or the tensor comparison, PyTorch 2.8.0+cu128. We used a GeForce RTX 5070 and one thread for each numerical library per worker. From here in PowerShell, choose separate empty output directories.

```powershell
$env:OMP_NUM_THREADS='1'
$env:MKL_NUM_THREADS='1'
$env:OPENBLAS_NUM_THREADS='1'
python trial.py tables REPLAY
python verify.py tables
```

Replaying [selected.npz](tables/selected.npz) reproduces all four score CSVs byte-for-byte here. The archive SHA-256 is `363df14eaf9e322fa0020f8fdaee82936b0673d8b3594ab5563cde6dfe98c5d1`. It includes the selected vectors at five stages in each population. It omits the other competitors. [verify.py](verify.py) compares 512 further contracts per final winner, the tensor score with NumPy double precision, and the direct transfer with an adjusted accounting statement. Maximum score difference 0.00000552, zero decisions changed in 3,538,944 tested pairs. Maximum settlement error below $`2\times10^{-16}`$. These checks do not certify bitwise independence from training platform.

To repeat selection itself, use

```powershell
$env:CUBLAS_WORKSPACE_CONFIG=':4096:8'
python breed.py STOCK 64 6 53001 768
python trial.py STOCK OUT score
```

Keep the batch structure and order. Each six-population block uses a single GPU stream keyed from its first key. Conditional on this design the blocks use independent seeds. Selection uses strict preference for option 1, ties go to option 0. Agreement summaries split ties. The purchased-help tests require strict preferences. The optional `fit` diagnostic in `stock_*.npz` concerns the actual selection contest, with no test guarantee. Evolution can amplify tiny numerical differences across platforms. Use the supplied vectors for paired follow-ups.

**Review.** Distinguish the selected lineages from contestants and from independent batches. The replay checks the score pipeline given its inputs. It does not demonstrate that a particular market or evolutionary rule describes the world.
