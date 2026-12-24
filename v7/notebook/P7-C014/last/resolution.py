"""P7-C014. Exact retrospective risks under the calibrated channels.
Run python -B resolution.py FILE.csv here. Codex (GPT-6).
"""
from pathlib import Path
import sys
import numpy as np
import pandas as pd
import terms


def risks(df, prices):
    channel = df[['dark', 'light']].to_numpy()
    q, g, *_ = terms.career(channel, prices)
    p = terms.moments(channel, prices)[0][:, None]
    mu = (p*q).sum(2).prod(1)
    assert np.allclose(mu, g[:, 0])
    useful = (df.dark != df.light).to_numpy()
    low = np.where(p > 0, q, np.inf).min(2)
    high = np.where(p > 0, q, 0).max(2)
    assert np.array_equal((high-low > 1.e-12).all(1), useful)
    radius = (high.prod(1)-low.prod(1))/8
    noise = ((p*q**2).sum(2).prod(1)-mu**2)/16
    assert np.all(noise > -1.e-12)
    miss = ((mu-1)/4)**2
    # Recheck by updating variance one date at a time, even with an
    # uninformative sensor. Each appointment has a fresh signal.
    center = np.ones(len(df)) / 4
    var = np.zeros(len(df))
    for m in np.moveaxis(q, 1, 0):
        rate = (p[:, 0]*m).sum(1)
        var = (p[:, 0]*m**2).sum(1)*var + center**2*(p[:, 0]*(m-rate[:, None])**2).sum(1)
        center *= rate
    assert np.allclose(noise, var, atol=1.e-12, rtol=0.)
    assert np.allclose(miss, (center-.25)**2)
    return dict(informative=useful.sum(), radius=radius.mean(),
                noise_rms=np.sqrt(noise.mean()), miss_rms=np.sqrt(miss.mean()),
                total_rms=np.sqrt((miss+noise).mean()),
                correctable=miss.mean()/(noise+miss).mean(),
                highest=high.prod(1).max()/4)


def run(dest):
    sensors = pd.read_csv('sensors.csv')
    rows = []
    for (width, steps), df in sensors.groupby(['width', 'steps']):
        assert len(df) == 256
        for k, prices in enumerate(([.2, 32.], [32., .2])):
            rows.append(dict(width=width, steps=steps, cheap=('attenuation', 'amplification')[k],
                             **risks(df, np.array(prices))))
    pd.DataFrame(rows).to_csv(dest, index=False, float_format='%.10f', lineterminator='\n')


if __name__ == '__main__':
    run(Path(sys.argv[1]))
