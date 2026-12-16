"""Score all parts of client_lock.md from the recorded aggregates."""
from pathlib import Path
import sys
import numpy as np
import pandas as pd

from school import save
from client_study import SERVICES


def tests(out):
    f=pd.read_csv(out/'client.csv')
    def get(n,rates=(.12,.88),method=0):
        t=f[(f.buyer==SERVICES[method])&(f.batch==n)&f.rate.isin(rates)]
        assert len(t)==len(rates)
        return t.mean(numeric_only=True)
    a=get(8)
    u=[.46,.5,.54]
    b=get(96)
    c=get(1,u)
    h=get(8,method=2)
    trials=[
        (1,'paid',a.first_gain,.00030,'>'),
        (1,'demand',a.first_buy,.70,'>'),
        (2,'transfer',a.turn,.00030,'>'),
        (2,'wrong_role',a['copy'],-.00050,'<'),
        (2,'transfer_gap',abs(a.turn-a.quote),.00020,'<'),
        (3,'tape',a.tape,.00030,'>='),
        (3,'above_tape',a.more_gain,.00010,'<'),
        (4,'knowledge',a.first_gain-b.first_gain,.00020,'>='),
        (5,'sparse',c.first_buy,.04,'>='),
        (5,'sparse_gain',c.first_gain,0.,'<'),
        (5,'dense',get(96,u).first_buy,.04,'<'),
        (6,'income',get(8,method=1).first_gain,.00015,'>'),
        (6,'known',abs(h.tape-h.dual),.00015,'<')]
    for j,k,v,t,rel in trials:
        meets={'>':np.greater,'<':np.less,'>=':np.greater_equal}[rel]
        yield dict(test=j,stat=k,observed=v,target=t,rel=rel,met=int(meets(v,t)))


if __name__=='__main__':
    out=Path(sys.argv[1])
    save(out/'client_test.csv',tests(out))
