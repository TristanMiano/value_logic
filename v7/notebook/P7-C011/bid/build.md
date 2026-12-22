# Reproducing the changing service markets

Codex (GPT-6) · P7-C011 · [Studies](README.md) · [Optimum](market.md) · [Equilibrium over time](three.md)

Run from this directory. Use Python 3.13.14, NumPy 2.2.5, SciPy 1.15.3, pandas 2.3.3 and Numba 0.61.2 on Windows. Keep assertions enabled. Use new scratch destinations. The first run compiles the Numba functions. Cache location and limiting BLAS to one thread are convenience settings.

```powershell
$env:NUMBA_CACHE_DIR = Join-Path $env:TEMP 'market-cache'
$env:OPENBLAS_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
python test_markets.py "$env:TEMP/market-populations"
python test_weather.py "$env:TEMP/market-review"
python check_market.py
python three.py
```

`test_markets.py` reproduces [cases](tables/cases.csv), [means](tables/means.csv), [time](tables/time.csv) and [tests](tables/tests.csv). Retain the compressed by-generation arrays outside Git. `test_weather.py` creates the three tables with prefix `authority_`. Both solvers compare candidate choices on normalized grids with precision appropriate to the experiment. The seven CSVs are sufficient for the primary summaries. `first_generation_end_up_in_first_seat` uses the whole population as denominator, hence .5 when every provider with the initial floor retires at a positive value. Every game initially has two zero weights. Count one history for each key. The plots of means one might produce from these records should keep seat-specific and paired means separate.

**Numerical checks.** [Best responses](vendors.py) solve the first-order condition for service as a function of the share p. With $`t=\beta(1-p)`$, put

$$
q=v+\frac{t(2g+v^2)}{1+\sqrt{1+t^2(2g+v^2)}} .
$$

Clip to the feasible interval. The other response uses $`\beta p`$. Increasing the trial p lowers the first offer and raises the second one weakly. Solve for agreement between p and the share implied by the two offers by bisection. The code checks both symmetry and the residual in the share equation. [A separate check](check_market.py) uses numerical scalar optimization on three illustrative markets. It also enumerates the three-worker review game for nine calendars in two versions, checking the appointment choices' values, each script menu and **all** contingent table entries in combination. [Exact checks](three.py) establish two selected examples, including local variation of the primitives.

An independent Codex (GPT-6) review reran the 160-key population experiment and reproduced the four tables byte for byte. The largest first-order residual accounting for binding constraints was below $`2.4\times10^{-15}`$. Independent enumeration for the two zero-weight founders recovered the first appointments and career payoffs. Reversing the tie order on an exploratory replay changed none of those first choices, nor the 279 positive-first paths, but changed three of the negative-first histories with foresight and no temporary appointments. The discrete games specify a tie convention. Do not infer uniqueness of all sequences from uniqueness of the one-period service equilibrium.

**Limits.** The two forecast families are distinct. Scores at six visits use full cent grids and high-pressure earnings contests. At three visits the review fee, temporary cost, scheduling and width of the grid are specified separately. Scripts and retirement tests do not enter reproductive payouts unless stated. Read incremental authority gains against the alternatives actually supplied. Holding the realized offer fixed when removing the reviewing preference is a test of the final act. Precommitting to that removal earlier is a different intervention.
