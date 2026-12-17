import sys
import numpy as np
from book import table,grade
from onebit import load,DESIGNS,RESERVES
from compact import vote


def score(work):
    keys=range(101,613)
    z=load(work,keys)
    both,x,_,_=vote(z)
    later,q,_,_=vote(z,delegate=True)
    def use(label,offset,kind=1):
        return np.stack([z[:,:,j,kind,label+j*offset] for j in range(2)],axis=2).mean(2)
    rival=use(2,-1)
    added=use(4,-1)-rival
    own=use(1,1)
    joint=use(5,0)
    tests=[
      ('borrow',rival[:,0],'>',3),
      ('fall',rival[:,0]-rival[:,1],'>',2.5),
      ('courtesy1',added[:,1],'>',2.3),
      ('courtesy2',added[:,2],'>',1.9),
      ('joint2',joint[:,2]-own[:,2],'>',-.06),
      ('own0',own[:,0]-joint[:,0],'>',.18),
      ('both0',both[:,0],'<',.65,True),
      ('both2',both[:,2],'>',.77,True),
      ('change',both[:,2].astype(float)-both[:,0],'>',.32),
      ('realized',x[:,2].mean(1)*both[:,2],'>',.16),
      ('exit',both[:,2].astype(float)-later[:,2],'>',.52),
      ('remain',later[:,2],'<',.32,True)]
    grade(work,'sharing',tests,keys)
    rows=[]
    for k in RESERVES:
        for arm,name in enumerate(DESIGNS):
            y=z[:,k,:,:,arm]
            rows.append(dict(reserve=k,arm=name,forecast=y[:,:,0].mean(),
                      task=y[:,:,1].mean(),pickup=y[:,0,1].mean(),returns=y[:,1,1].mean(),
                      ideal=y[:,:,2].mean(),adverse=(y[:,:,1]<-1.e-10).mean()))
    table(work,'sharing_rules',rows)
    rows=[]
    for a,opts in (('early',{}),('delegate',dict(delegate=True)),('free',dict(free=True)),
                   ('first',dict(cheap=True))):
        for c in (.1,.2,.5,1,2,4):
            buy,x,want,choice=vote(z,c,**opts)
            for k in RESERVES:
                b,y=buy[:,k],x[:,k]
                rows.append(dict(arm=a,fee=c,reserve=k,both=b.mean(),
                    single=(want[:,k].sum(1)==1).mean(),earn=(b[:,None]*y).mean(),
                    forced=y.mean(),both_better=(y>1.e-10).all(1).mean(),
                    realized_both=(b&(y>1.e-10).all(1)).sum(),
                    harmed_both=(b&(y< -1.e-10).all(1)).sum(),
                    missed=((~b)&(y>1.e-10).all(1)).sum(),
                    own=(choice[:,k]==1).mean(),direct=(choice[:,k]==3).mean()))
    table(work,'sharing_offer',rows)


if __name__=='__main__':
    score(sys.argv[1])
