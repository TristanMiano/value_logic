"""Frozen search-time forecasts and the immediate versus adaptive response."""
from pathlib import Path
import sys
import numpy as np
from measure import table, contrasts
from grants import P, WORLDS, score
from grant_tests import pair


def envelope(q, b):
    z = q*P
    V = .76*(.7*z+.3*z**3)-(2./3.)*P*q**1.5
    assert (V > -b).all() and (V < .4).all()
    # v can optimize the projection on p. The optimum thresholds are
    # interior here. Clipping a negative slope yields less on average.
    coeff = (P*V).sum(axis=-1,keepdims=True)/np.square(P).sum()
    B = P*coeff
    assert (coeff>=-1e-15).all() and (B<.4).all()
    def J(y):
        return ((V*(y+b)-.5*y*y)/(.4+b)).mean(axis=-1)
    return J(V), J(B)


def run(work):
    panels, rows = {}, []
    for idx in (3,4):
        panel = np.load(work/f'basin_{idx}.npz')
        path = panel['path']
        u = score(path,WORLDS[idx],'personal',True)
        other = score(path,WORLDS[7-idx],'personal',True)
        for j,t in enumerate(panel['generation']):
            panels[idx,t] = {k:a[j] for k,a in u.items()}
            rows.append(dict(index=idx, subsidy=WORLDS[idx][2], age=t,
                         **{k:a[j].mean() for k,a in u.items()},
                         strong=(u['q'][j]>.9).mean(),
                         crossed=other['donations'][j].mean(),
                         crossed_profit=other['profit'][j].mean()))
    def fetch(i,t=512,k='donations'):
        return panels[i,t][k]
    frozen = score(np.load(work/'basin_3.npz')['path'][-1], WORLDS[4],
                   'personal', True)['donations']
    q = np.linspace(0,1,200001)[:,None]
    opt = envelope(q,.20)[1].max()
    tests = [
        ('short',pair(fetch(4,16)-fetch(3,16)),'>',.012),
        ('long',pair(fetch(3)-fetch(4)),'>',.020),
        ('high',pair(1.*(fetch(3,512,'q')>.9)-(fetch(3,64,'q')>.9)),'>',.35),
        ('disposition',pair(fetch(3,k='q')-fetch(4,k='q')),'>',.40),
        ('direct',pair(frozen-fetch(3)),'>',.070),
        ('weak_pressure',pair(fetch(4,k='profit')-opt),'<',.0001)]
    results = contrasts(work,'basin_tests',tests)
    print(sum(r['cleared'] for r in results),'of',len(tests))
    table(work,'basin_path',rows)

    out = []
    for b in [.06,.10,.11,.12,.13,.18,.20]:
        J, direct = envelope(q,b)
        loc = np.flatnonzero(np.diff(np.sign(np.diff(J)))!=0)+1
        assert len(loc)==2
        a,c = loc
        out.append(dict(subsidy=b, lower_q=q[a,0], upper_q=1.,
                   hollow=q[c,0], valley=J[c], lower_pay=J[a],
                   higher_pay=J[-1], gap=J[-1]-J[a],
                   direct_q=q[direct.argmax(),0], direct_pay=direct.max()))
    table(work,'basin_rivals',out)


if __name__=='__main__':
    run(Path(sys.argv[1]))
