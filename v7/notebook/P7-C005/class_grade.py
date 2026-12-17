from pathlib import Path
import sys
import numpy as np
from book import grade,table
from classes import FIELDS,MODES,CAPS


def summarize(work):
    keys=range(101,197)
    tests=[]
    curves=[]
    examples=[]
    for k in (6,8):
        cases=[]
        for i in keys:
            with np.load(Path(work)/'class'/f'{k}-{i}.npz') as f:
                assert tuple(f['fields'])==FIELDS and tuple(f['modes'])==MODES
                assert list(f['caps'])==CAPS[k]
                cases.append(f['a'])
                for j in range(2):
                    examples.append(dict(size=k,index=i,role=['take','park'][j],
                                         spelling=' '.join(f['moves'][j])))
        x=np.stack(cases)
        target=k*2**k+1
        assert x.shape==(len(keys),2,len(MODES),len(CAPS[k]),len(FIELDS))
        assert (x[...,1]<=np.array(CAPS[k])).all()
        assert (x[...,0]<=target).all()
        assert np.all((x[...,6]==1)==(x[...,0]==target))
        assert (x[...,7:9][x[...,6]==1]==0).all()
        for j,mode in enumerate(MODES):
            for a,cap in enumerate(CAPS[k]):
                z=x[:,:,j,a]
                avg=z.mean((0,1))
                row=dict(k=k,mode=mode,budget=cap,
                         both=z[:,:,6].prod(1).mean(),share=avg[0]/target)
                row.update({name:val if np.isfinite(val) else '' for name,val in zip(FIELDS,avg)})
                curves.append(row)
        def v(mode,col):
            a=x[:,:,MODES.index(mode),-1,FIELDS.index(col)]
            return a.prod(1) if col=='exact' else a.mean(1)
        t=k==8
        for name,z,sign,m,exact in (
            ('joint',v('first-64','exact'),'>',[.50,.25],True),
            ('market',v('market','exact'),'<',[.10,.10],True),
            ('familiar',v('market','own'),'<',[.015,.06],False),
            ('transfer',v('market','other')-v('first-64','other'),'>',[.003,.025],False),
            ('control',v('guess-64','other')-v('first-64','other'),'>',[.015,.04],False),
            ('coverage',(v('first-64','classes')-v('pulse','classes'))/target,'>',[.015,.25],False)
        ):
            tests.append((name+str(k),z,sign,m[t],exact))
    grade(work,'discovery',tests,keys)
    table(work,'discovery_curve',curves)
    table(work,'discovery_words',examples)


if __name__=='__main__':
    summarize(sys.argv[1])
