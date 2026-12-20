"""Prospective weakening and call purchase contrasts."""
from pathlib import Path
import sys
import numpy as np
from support import grade
from muted import TARGETS


def assess(root,path,key='muted',ids=range(100,180)):
    with np.load(root/'scratch'/f'{key}.npz') as z:
        a = {k:z[k] for k in z.files}
    # Include the shared-cost contrasts for the learned policy. Extra columns
    # are exploratory and computed identically on each block.
    keys = ['size','mode','topic','step','level','seed']
    d = {}
    for i,q in enumerate(zip(*(a[k].tolist() for k in keys))):
        d.setdefault(q,[]).append(i)
    assert all(len(u)==2 for u in d.values())
    tests = []
    for n in (12,16):
        def z(col,g='turn',level=.25,step=2048,style='clear'):
            slots = [d[(n,style,g,step,level,i)] for i in ids]
            return a[col][slots].mean(1)
        def panel(col,style='clear'):
            return np.array([z(col,g,style=style) for g in TARGETS]).mean(0)
        def old(col):
            return z(col,step=64)
        def call(key,x,sign,bound):
            tests.append((f'{n}_{key}',x,sign,bound))
        call('learn',z('direct')-old('direct'),'>',.08)
        call('forget',old('opaque')-z('opaque'),'>',.04)
        call('extract',z('combine')-old('combine'),'>',.006)
        call('blind',z('combine')-z('opaque'),'>',.06)
        call('worth',z('combine')-z('insist'),'>',.12)
        call('route',z('g'),'>',.78)
        call('acquire',z('g')-old('g'),'>',.30)
        call('damp',z('retain'),'>',.36)
        call('amplify',z('retain')-old('retain'),'>',.06)
        call('slope',z('binary',level=.75)-z('tangent',level=.75),'>',.005)
        call('curved',z('tangent')-z('smooth'),'>',.1)
        call('victory',z('g')-z('g','victory'),'>',.25)
        call('routine',z('insist','unskilled')-z('combine','unskilled'),'>',.025)
        call('routine2',z('insist','static')-z('combine','static'),'>',.04)
        call('play',z('boundary'),'>',.24)
        call('mixed',z('boundary','partial')-z('boundary'),'>',.07)
        call('waste',z('optimal'),'<',.85)
        call('ties',z('ties','victory'),'>',.88)
        for name,m in [('extra','expense'),('once','insist'),('ordinary','opaque')]:
            call(name,panel('advise')-panel(m),'>',.015)
            call(name+'_relu',panel('advise','usual')-panel(m,'usual'),'>',.0)
    grade(path,'attenuate',tests,list(ids))


if __name__=='__main__':
    assess(Path(sys.argv[1]),Path(sys.argv[1]))
