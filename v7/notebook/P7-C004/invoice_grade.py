"""Which reports are worth saving?"""
import sys
from pathlib import Path
from invoices import WORLDS,TOOLS,SITUATIONS,STEPS
import numpy as np
from summary import table,interval,contrasts


def read(work,keys):
    samples,images = [],[]
    for k in keys:
        with np.load(work/'bills'/f'w{k}.npz') as data:
            samples.append(data['scores'])
            images.append(data['facts'])
    return np.stack(samples),np.stack(images)


def publish(work):
    x,y = read(work,range(500,1012))
    def known(kind,aid,n=4096):
        return y[:,WORLDS.index(kind),STEPS.index(n),TOOLS.index(aid),0]
    def value(kind,aid,n=1024,use='six'):
        return x[:,WORLDS.index(kind),STEPS.index(n),TOOLS.index(aid),SITUATIONS.index(use),0]
    P,Q,R,S,T = 'variance','random','ordinary','match','balanced'
    d = value(T,Q,4096)-value(T,P,4096)
    fixed = [('cosine',known(R,P),'>',.91),
             ('opposed',known(R,P)-known(S,P),'>',.60),
             ('equal',known(T,Q),'>',.91),
             ('constant',known(S,Q),'>',.91),
             ('new',value(T,Q,4096,'same')-value(T,P,4096,'same'),'>',.7),
             ('current',d,'<',.04),
             ('mean',value(R,P)-value(R,'first'),'>',.24),
             ('consensus',value(S,Q)-value(S,'first'),'>',.68),
             ('weights',known('noisy','unequal',1024)-known('noisy',Q,1024),'>',.015),
             ('identity',known(R,'reveal',64)-known(R,Q,64),'>',.4),
             ('reversed',-known('reverse',P,16384),'>',.70),
             ('robust',known('reverse',Q,16384),'>',.90)]
    scores = contrasts(work,'bills',fixed,True)
    # The single two-sided interval must lie wholly within (-.04,.04).
    scores[5]['direction'] = 'inside'
    scores[5]['cleared'] = int(scores[5]['cleared'] and scores[5]['lower']>-.04)
    table(work,'bills',scores)
    facts,uses = [],[]
    for l,kind in enumerate(WORLDS):
        for s,n in enumerate(STEPS):
            for t,aid in enumerate(TOOLS):
                row = dict(world=kind,bills=n,rule=aid)
                info = y[:,l,s,t]
                facts.append(dict(**row,**dict(zip(('common','dispute','mseA','mseB'),info.mean(0))),
                                  **interval(info[:,0])))
                for j,use in enumerate(SITUATIONS):
                    gain = x[:,l,s,t,j]
                    q = x[:,l,s,0,j]
                    z = x[:,l,s,-1,j]
                    uses.append(dict(**row,need=use,**dict(zip(
                        ('revenue','top','bottom','shared','opposed'),gain.mean(0))),
                        regret=(z[:,0]-gain[:,0]).mean(),
                        unite=((gain[:,1:3]-q[:,1:3]).min(1)>1.e-8).mean(),
                        **interval(gain[:,0]-q[:,0])))
    campaign=[]
    for t,aid in enumerate(TOOLS):
        u = x[:,0,2,t,2,1:3]-x[:,0,2,0,2,1:3]
        a = u.min(1)>1.e-8
        b = u.min(1)<-1.e-8
        c = u.max(1)>1.e-8
        d = u.sum(1)>.1
        campaign.append(dict(rule=aid,both=a.sum(),hurt=b.sum(),one_unchanged=(~a&~b&c).sum(),
                            same=(~a&~b&~c).sum(),joint=d.sum(),conflict=(b&d).sum()))
    table(work,'bills_after',campaign)
    table(work,'bills_facts',facts)
    table(work,'bills_use',uses)


if __name__=='__main__':
    publish(Path(sys.argv[1]))
