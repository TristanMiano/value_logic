"""Reconstruct total after-fee receipts under different incumbent capabilities."""
from pathlib import Path
import sys
import numpy as np
import csv
from treaty import apply,POLICY,OFFERS
from summary import table,interval


def compile_values(work):
    menus = []
    ceiling = []
    for k in range(100,356):
        with np.load(work/'archives'/f'a{k}.npz') as d:
            menus.append(d['menus'][0].astype(float))
            ceiling.append(d['pay'][0,:,128:,3,-1,3:5].mean((0,1),dtype=float))
    raw = np.stack(menus)
    # market x sites x past cases x policy x offer x customer
    def best(x):
        selector = x[:,:,:128].mean(2).argmax(2)
        return np.take_along_axis(x,selector[:,:,None,None,:,:],3).squeeze(3)
    paths = [raw[:,:,:,9],best(raw[:,:,:,[8,9]]),best(raw)]
    base = [p[:,:,128:,:1,:].mean((1,2,3)) for p in paths]
    expected = { (row['use'],row['market'],row['rule']):float(row['total'])
                for row in csv.DictReader((work/'tables/treaty_policy.csv').open())
                if int(row['level'])==128 and float(row['multiplier'])==.25}
    rows=[]
    for label,v,baseline in zip(['own','free','full'],paths,base):
        q = np.zeros((*v.shape[:3],1,v.shape[3],5))
        q[:,:,:,0,:,-2:] = v
        for world in ['sealed','all','balanced']:
            data = apply(q,world,128,0)[:,0]
            for rule in ['vote','pledge','sponsor','split','link']:
                j = POLICY.index(rule)
                delta = data[:,j,4:6]
                profit = delta+baseline
                total = profit.sum(1)
                available = np.array(ceiling).sum(1)
                np.testing.assert_allclose(expected[label,world,rule],delta.sum(1).mean())
                assert np.all(total<=available+1.e-6)
                rows.append(dict(use=label,market=world,rule=rule,
                     before=baseline.sum(1).mean(),after=total.mean(),
                     first=profit[:,0].mean(),second=profit[:,1].mean(),
                     ceiling=available.mean(),**interval(total-base[0].sum(1))))
    table(work,'treaty_net',rows)


if __name__=='__main__':
    compile_values(Path(sys.argv[1]))
