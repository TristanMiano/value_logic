"""A different ledger for exactly the same private choices.
Codex (GPT-6), P7-C003."""
from pathlib import Path
import numpy as np
from numba import njit,prange,set_num_threads,get_num_threads
from measure import table,interval
import sys

STRUCTURES={'edge':(.2,0.),'top':(.4,.3),'base':(.3,.4),'even':(.5,.5)}
ARMS={f'{label}_{method}':(*v,method) for label,v in STRUCTURES.items()
           for method in ['raw','center']}
for extra in ['lottery','fair','shock','rawsmall','centersmall']:
    ARMS['edge_'+extra]=(.2,0.,extra)
DATES=(100,500,1000,2000,4000)
LABELS=('b','spread','private','cost04','cost01','help','oppose')


@njit(inline='always')
def supply(index,group,baseline,sign):
    x=sign*(2*np.random.random()-1.)
    v=1.-2.*int(np.random.random()<.5)
    flag=1.-baseline if x+v*group[index]>0 else -baseline
    return x*flag,v*flag


@njit
def contest(group,r,q,base,fair,shock,sign):
    n=len(group)
    left=np.random.randint(n)
    neighbor=left if np.random.random()<r else np.random.randint(n)
    x,v=supply(left,group,base,sign)
    y,w=supply(neighbor,group,base,sign)
    a=x+w
    if np.random.random()<q:
        right=neighbor
        b=y+v
    else:
        right=np.random.randint(n)
        y,_=supply(right,group,base,sign)
        k=right if np.random.random()<r else np.random.randint(n)
        _,v=supply(k,group,base,sign)
        b=y+v
    d=a-b
    if fair:
        return left if np.random.random()<.5+d/8. else right
    if shock:
        d+=2.*np.random.random()-1.
    if d==0:
        return left if np.random.random()<.5 else right
    return left if d>0. else right


@njit(parallel=True)
def population(r,q,baseline,fair,shock,small,seed):
    out=np.zeros((128,len(DATES)+1,len(LABELS)))
    for j in prange(128):
        np.random.seed(seed+j)
        x=np.zeros(256)
        y=np.empty_like(x)
        chance=.01 if small else .04
        scale=.04 if small else .12
        ptr=0
        for t in range(1,4001):
            for i in range(len(y)):
                b=x[contest(x,r,q,baseline,fair,shock,1.-2.*(j%2))]
                if np.random.random()<chance:
                    b+=np.random.normal(0.,scale)
                    while abs(b)>1.:
                        b=2.-b if b>1. else -2.-b
                y[i]=b
            x,y=y,x
            if t>3500 or t==DATES[ptr]:
                z=.25*x*x
                row=np.array([x.mean(),x.std(),z.mean(),(z>.04).mean(),
                              (z>.01).mean(),(x>.1).mean(),(x<-.1).mean()])
                if t==DATES[ptr]:
                    out[j,ptr]=row
                    ptr+=1
                if t>3500:
                    out[j,-1]+=row/500.
    return out


def launch(work,subset):
    set_num_threads(min(get_num_threads(),6))
    for k,(arm,(r,q,method)) in enumerate(ARMS.items()):
        if 'all' not in subset and arm not in subset:
            continue
        base=.5 if method.startswith('center') or method=='fair' else 0.
        u=population(r,q,base,method in ('lottery','fair'),method=='shock',
                     method.endswith('small'),891050+k*1000)
        print(arm,u[:,-1,0].mean(),flush=True)
        np.save(work/f'rank_{arm}.npy',u)


def main(work):
    rows=[]
    profile={}
    for arm,(r,q,method) in ARMS.items():
        data=np.load(work/f'rank_{arm}.npy')
        for t,X in zip(DATES+('late',),data.transpose(1,0,2)):
            rows.append(dict(arm=arm,age=t,r=r,q=q,between=X[:,0].std(),
                        **dict(zip(LABELS,X.mean(axis=0)))))
        profile[arm]=data[:,-1,0].reshape(-1,2).mean(axis=1)
    table(work,'ranking',rows)
    edge=lambda mode:profile['edge_'+mode]
    change=lambda label:profile[label+'_center']-profile[label+'_raw']
    tests=[('weight',edge('center'),'>',.13),('adjust',change('edge'),'>',.06),
           ('above',change('top'),'>',.03),('below',change('base'),'<',-.03),
           ('fair',edge('fair')-edge('lottery'),'within',.06),
           ('shock',edge('shock')-edge('raw'),'>',.025),
           ('small',edge('centersmall')-edge('rawsmall'),'>',.05)]
    rows=[]
    for test,data,code,goal in tests:
        it=interval(data,len(tests))
        ok={'<':it['upper']<goal,'>':it['lower']>goal,
            'within':max(abs(it['upper']),abs(it['lower']))<goal}[code]
        rows.append(dict(test=test,**it,relation=code,target=goal,cleared=int(ok)))
    table(work,'ranking_tests',rows)


if __name__=='__main__':
    folder=Path(sys.argv[1])
    if sys.argv[2:]:
        launch(folder,sys.argv[2:])
    else:
        main(folder)
