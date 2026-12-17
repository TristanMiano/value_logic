"""Conditional bids, independent histories, and transfer to other needs."""
from pathlib import Path
import sys
import numpy as np
from choice import NAMES,METHODS,MEASURE,PRICE,plants
from summary import table,interval,contrasts


def review(work):
    gross = []
    for k in range(400,496):
        with np.load(work/'choice'/f'g{k}.npz') as f:
            gross.append(f['prices'])
    x = np.stack(gross).reshape(len(gross),2,len(NAMES),len(METHODS),len(MEASURE))
    p = x.mean(1)
    def v(tag,h='peers',read='mature'):
        return p[:,NAMES.index(h),METHODS.index(read),MEASURE.index(tag)]
    a = v('bid')
    b = v('both')
    fixed = [('favored',a,'>',.07),('unwanted',-v('second'),'>',.07),
             ('costly',b,'>',.30),('inverted',v('inverted'),'>',.29),
             ('funding',a-v('bid','blind'),'>',.10),('local',a-v('bid','away'),'>',.10),
             ('set',a-v('bid','pair'),'>',.055),('begin',b-v('both',read='newborn'),'>',.085),
             ('expression',v('both',read='average')-v('both',read='delete'),'>',.25),
             ('own',v('both','own')-b,'>',.15)]
    contrasts(work,'choice',fixed,True)
    bills = []
    for i,name in enumerate(NAMES):
        for j,reader in enumerate(METHODS):
            bills.append(dict(group=name,read=reader,
                       **dict(zip(MEASURE,p[:,i,j].mean(0))),
                       **interval(p[:,i,j,0])))
    table(work,'choice_bids',bills)
    reborn = []
    for i,name in enumerate(NAMES):
        for j,label in enumerate(MEASURE):
            q = x[:,:,i,0,j]
            reborn.append(dict(group=name,field=label,distance=abs(q[:,0]-q[:,1]).mean(),
                            positive=(q.min(1)>.0).mean(),strong=(q.min(1)>.25).mean(),
                            **interval(q.mean(1))))
    table(work,'choice_return',reborn)


if __name__=='__main__':
    review(Path(sys.argv[1]))
