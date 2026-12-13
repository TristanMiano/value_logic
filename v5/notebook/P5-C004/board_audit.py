"""Check saved aggregated records, independently reconstruct prices and readers."""
from pathlib import Path
import argparse
from math import sqrt, pi
import numpy as np
from scipy.integrate import quad
from scipy.special import ndtr
from boards import cases, N
from firm import CAL, TEST, design
from pool_cases import old_only

HERE = Path(__file__).parent


def check(work=None):
    z = np.load(HERE/'board.npz')
    a = np.load(HERE/'pool.npz')
    simple = np.load(HERE/'single.npz')
    ids = simple['ids']
    assert np.array_equal(ids, np.arange(40, 56))
    assert simple['scores'][:, :, 1].max() < .0165
    truth = z['loss']
    idx = {n:i for i,n in enumerate(z['names'][0])}
    names = {n:i for i,n in enumerate(z['groups'][0])}
    def fraction(n,t):
        s=truth[:,idx[n],names[t]]
        return 1-s[:,0]/s[:,1]
    assert np.all(z['selected']==idx["joint_tree"])
    ee = fraction('broad','both_east')-fraction('west','both_east')
    ev = fraction('volume','both_east')-fraction('west','both_east')
    assert np.all(ee>2*abs(ev))
    assert np.all(fraction('broad','old') < 1/3)
    assert np.max(abs(truth[...,0]-truth[...,2:4].sum(-1))) < 1e-10
    hi = 256
    mean = quad(lambda x:1-(2*ndtr(x)-1)**hi,0,12,epsabs=1e-12)[0]
    v = sqrt(pi/2)
    for n in range(2,hi,2):
        v *= (n+1)/n
    lo,up = a['poolbracket'][0]
    assert lo<mean/v<up
    assert np.all(a['poolrate'][:,2:]<0)
    net = a['pooldata'][:,:,8]
    assert (np.sum(net>0, axis=0) == [14,0,9]).all()
    print("saved traces agree, expected maximum", mean/v)
    if not work:
        return
    data = cases(work)
    worst = 0
    for i in range(16):
        f,Y,mat,V = design(work, i, data)
        full = np.load(work/f"firm_6_{i}.npz")
        for j, codes in enumerate(full["codes"]):
            base = Y["old"][CAL].mean(0)
            cal = Y["old"][CAL]
            loss = 0.
            for q in range(64):
                ix = codes[CAL] == q
                p = (cal[ix].sum(0)+2*base)/(ix.sum()+2)
                labels = Y["old"][TEST][codes[TEST]==q]
                # Mistakes when refusing to check plus the integral of fees.
                ans = p >= .5
                chance = abs(2*p-1)
                loss += np.sum((labels != ans)*chance + .25*(1-chance)**2)
            worst = max(worst,abs(loss/(N*48)-truth[i,j,names["old"],0]))
    assert worst<1e-10
    print("old-use costs vs saved answers on every split", worst)
    moment_error = 0.
    for i,b in enumerate(ids):
        outcomes = old_only(work, b, data)
        pc = np.linalg.eigvalsh(np.cov(outcomes.T, bias=True))[-1]/48
        moment_error=max(moment_error,abs(pc-a['pooldata'][i,0,0]))
        cnt = np.unique(outcomes.astype(np.int64)@(1<<np.arange(48)),return_counts=True)[1]
        h=np.log2(len(outcomes))-np.dot(cnt,np.log2(cnt))/len(outcomes)
        assert abs(h-a['poolrate'][i,1])<1e-10
    print("population ledger entropies and largest spectral discrepancy",moment_error)
    assert moment_error<1e-10


if __name__ == "__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument('work',nargs='?',type=Path)
    check(cli.parse_args().work)
