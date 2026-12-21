"""Reconstruct reported tests from conditional outcome probabilities and per-contract arrays."""
import sys
import csv
from pathlib import Path

import numpy as np
from parents import RATES, STAKES, STARTS


def reconstruct(panel, public):
    by = STAKES if public else STARTS
    a = np.tile(by,2)[None,:,None] if public else .5
    fee = .09 if public else .24
    s = RATES if public else np.array([0.,1.])
    threshold, wipe, q, v, pop = np.moveaxis(panel,1,0)
    rescue = np.maximum(0., np.minimum(1.,threshold))
    assert np.all(wipe[:,:len(by)]==0)
    assert np.allclose(pop.sum(-1),1)
    if public:
        assert np.all(v.max(2)==(pop*v).sum(2))
    else:
        assert np.all((pop>=.025-1.e-9)&(pop<=.975+1.e-9))
        assert np.all(q[:,:,0]==q[:,:,1])
    # Enumerate actions and inspection results, recording the prices generated.
    price, error, survival = 0.,0.,0.
    for x in (0,1):
        for inspect in (0,1):
            mass = (rescue if x else 1-rescue)*(s if inspect else 1-s)
            quote = q if not inspect else (1. if x else q*wipe)
            price += mass*(a*x+(1-a)*quote-fee*s-(rescue/2 if x else 0.))
            survival += mass*x
            error += mass*(quote-x)
    def pick(x):
        return np.sum(pop*x,2)
    return {key:val.reshape(len(panel),2,len(by)) for key,val in
            dict(net=pick(price), rate=pick(s), rescue=pick(survival),
                 price=v[:,:,1 if not public else -1]-v[:,:,0]+fee,
                 calibration=(np.abs(error).mean(2) if public else np.abs(pick(error)))).items()}


def audit(d):
    data = np.load(d/'scratch/parents.npz')
    x, y = reconstruct(data['public'],True), reconstruct(data['private'],False)
    i,j,k = [list(STAKES).index(u) for u in (.5,.6,.7)]
    out = [
        x['rescue'][:,0,0]-x['rescue'][:,0,k],
        x['rescue'][:,0,-1]-x['rescue'][:,0,k],
        x['rate'][:,0,0],
        x['price'][:,0,0]-x['price'][:,0,k],
        x['rate'][:,1,i]-x['rate'][:,0,i],
        x['rescue'][:,1,i]-x['rescue'][:,0,i],
        x['rate'][:,0,j]-x['rate'][:,1,j],
        x['rescue'][:,0,j]-x['rescue'][:,1,j],
        x['net'][:,0,i]-x['net'][:,1,i],
        x['calibration'][:,0].mean(1), x['calibration'][:,1].mean(1),
        (y['rate'][:,1,-1]>.85) & (y['rate'][:,1,0]<.15),
        y['rescue'][:,1,-1]-y['rescue'][:,1,0],
        y['net'][:,1,0]-y['net'][:,1,-1],
        y['rate'][:,0,-1]<.15, y['calibration'][:,:,[0,-1]].mean((1,2))]
    with open(d/'tables/parents_tests_units.csv') as fh:
        rows = list(csv.reader(fh))
    recorded = np.array([[float(s) if s not in ('True','False') else float(s=='True')
                          for s in row[1:]] for row in rows[1:]])
    diff = abs(recorded-np.stack(out,1))
    print('contrasts',diff.size,'max discrepancy',diff.max())
    assert diff.max()<1.e-9
    for who in (.5,.55,.57,.58,.6):
        z = x['rate'][:,1,list(STAKES).index(who)]
        print(who,'full',sum(z==1.),'none',sum(z==0.),'intermediate',sum((z>0)&(z<1)))
    print('private high by start', (y['rate'][:,1]>.85).sum(0))


if __name__=='__main__':
    audit(Path(sys.argv[1]))


    # Exploratory accounting after the headline test. Compare the induced
    # policies pointwise at old rates before changing the chosen contract.
    arrays=np.load(Path(sys.argv[1])/'scratch/parents.npz')['public']
    rows=[]
    for i,a in enumerate(STAKES):
        j=i+len(STAKES)
        before,after=arrays[:,0,i].clip(0,1),arrays[:,0,j].clip(0,1)
        old,new=arrays[:,4,i],arrays[:,4,j]
        at_old=np.sum(old*(after-before),1)
        changed=np.sum((new-old)*after,1)
        effect=(after-before).mean(0)[1:-1]
        rows.append(dict(direct=a,blocks=len(at_old),at_old=at_old.mean(),
                         changed=changed.mean(),min_middle=effect.min(),max_middle=effect.max(),
                         full=int(new[:,-1].sum()),none=int(new[:,0].sum())))
    from evidence import table
    table(Path(sys.argv[1]),'parents_decomposition',rows)
