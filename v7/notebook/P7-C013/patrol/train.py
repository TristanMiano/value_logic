"""Paired authority, information, earnings and layer tests for patrol."""
from route import *
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'studio'))
from roles import dump,error_band,cka
from first import exact

B=64
G=4
PAIRS=[(0,0),(0,1),(1,0),(1,1)]
LABEL=['W','C']
PLAN=['learn','moves','appointment','money','boundary','mistake','Cchange','Cprice',
      'repair','reduction','table','free']
TARGET=[.8,.85,.70,.70,.55,.35,.35,.09,.65,.30,.90,.75]
DATES=[0,1,2,4,7,11,15,19]

def stability(h,l,act):
    p=np.ones(3*L)/(3*L)
    result={}
    for name,pairs in [('start',[(0,2),(1,3)]),('data',[(0,1),(2,3)]),
                       ('both',[(0,3),(1,2)])]:
        result[name+'_moves']=np.mean([np.mean(act[i]%2==act[j]%2) for i,j in pairs])
        result[name+'_buy']=np.mean([np.mean((act[i,:,0]>=2)==(act[j,:,0]>=2)) for i,j in pairs])
        for who,x in [('first',h),('last',l)]:
            result[name+'_'+who]=np.mean([cka(x[i],x[j],p) for i,j in pairs])
    return result

def analyze(model,step,data):
    rows={}
    test={}
    for mode,(h,l,q) in data.items():
        for j,name in enumerate(LABEL):
            sl=slice(4*j,4*j+4)
            sub=q[sl]
            bid,act,score,cash=map(np.stack,zip(*(behavior(v,j,mode) for v in sub)))
            val=ideal(j,mode)[1]
            test[(mode,j)]=(bid,act,score,cash)
            key=(model,step,mode,name)
            if h is not None:
                for kind,v in stability(h[sl],l[sl],act).items():rows[(*key,0,kind)]=v
            for i in DATES:
                row=dict(bid=bid[:,i],buy=act[:,i,0]>=2,
                         move=act[:,i,0]%2==j,cash=cash[:,i],
                         first=act[:,i,1]==j,second=act[:,i,2]==1-j,
                         score=score[:,i],loss=val[i]-cash[:,i],
                         now=sub[:,i,0,2:].max(-1),wait=sub[:,i,0,:2].max(-1))
                for k,v in row.items():rows[(*key,i+1,k)]=np.mean(v)
    buy=lambda m,j,n=12:test[m,j][1][:,n-1,0]>=2
    joint=lambda m,n:buy(m,0,n)&buy(m,1,n)
    none=lambda m,n:~(buy(m,0,n)|buy(m,1,n))
    right=[]
    rev=[]
    for job,name in enumerate(LABEL):
        d=test['allow',job][2]-test['stay',job][2]
        net=test['allow',job][3]-test['stay',job][3]-.5
        choose=d>.5
        right.append(choose[:,11])
        rev.append((choose*net)[:,11])
        for i in DATES:
            key=(model,step,'right',name,i+1)
            for k,v in dict(bid=d,yes=choose,profit=net*choose,available=net).items():
                rows[(*key,k)]=v[:,i].mean()
    for m in MODES:
        for i in DATES:rows[(model,step,m,'both',i+1,'buy')]=joint(m,i+1).mean()
    contrast=dict(learn=buy('before',0)&~buy('before',1)&joint('allow',12)&~buy('stay',1),
                  moves=(test['allow',0][1][:,10,1:]==[0,1]).all(1)&
                        (test['allow',1][1][:,10,1:]==[1,0]).all(1),
                  appointment=~right[0]&right[1],money=rev[1],
                  boundary=buy('light',1)&~buy('partial',1),
                  mistake=joint('allow',1),Cchange=buy('allow',1,1)*1.-buy('stay',1,1),
                  Cprice=test['allow',1][0][:,0]-test['stay',1][0][:,0],
                  repair=none('allow',1),table=joint('allow',12)&none('allow',1),
                  free=joint('allow',12)*1.-joint('gift',12))
    return rows,contrast

def group(start):
    logs={}
    for b in range(start,start+G):
        for job in range(2):
            for d in range(2):
                for era in range(2):
                    logs[b,job,d,era]=sample([136101,b,job,d,1,era])
    order=[(b,j,x,d) for b in range(start,start+G) for j in range(2) for x,d in PAIRS]
    keys=[[136101,b,j,x,0] for b,j,x,d in order]
    hist={m:[history(logs[b,j,d,int(m!='before')],j,m) for b,j,x,d in order] for m in MODES}
    stages={('table',0):{m:(None,None,np.stack([table(s) for s in cases]))
                         for m,cases in hist.items()}}
    for flag,w in [(False,'plain'),(True,'flag')]:
        for m in MODES:
            phase,net=develop(hist[m],keys,flag,None if m=='before' else old)
            if m=='before':old=net
            for t,v in phase.items():stages.setdefault((w,t),{})[m]=v
    out=[]
    for i in range(G):
        sl=slice(i*8,i*8+8)
        rows={}
        results={}
        for (w,t),data in stages.items():
            cut={m:[None if a is None else a[sl] for a in stack] for m,stack in data.items()}
            row,test=analyze(w,t,cut)
            rows.update(row)
            if t==2048 or w=='table':results[w]=test
        v=results['plain']
        v['table']=results['table']['table']
        v['repair']=results['flag']['repair']
        v['reduction']=v['mistake']*1.-results['flag']['mistake']
        out.append((rows,np.stack([v[k] for k in PLAN],axis=1)))
    return out

def run(dest,workers):
    dest.mkdir(exist_ok=True,parents=True)
    cases=[]
    histories={}
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for done in pool.map(group,range(0,B,G)):
            for row,v in done:
                cases.append(v)
                for k,a in row.items():histories.setdefault(k,[]).append(a)
            print(len(cases),flush=True)
    overall=[]
    for key,data in histories.items():
        assert len(data)==B and np.isfinite(data).all()
        overall.append([*key,np.mean(data),np.std(data,ddof=1)])
    head=['model','step','mode','job','n','kind','mean','sd']
    for fname,selector in [('stability',lambda r:r[4]==0),
                           ('actions',lambda r:r[4] and r[2]!='right'),
                           ('rights',lambda r:r[2]=='right')]:
        dump(dest/(fname+'.csv'),head,[r for r in overall if selector(r)])
    cases=np.stack(cases)
    dump(dest/'individual.csv',['block','pair']+PLAN,
         [[i,j,*cases[i,j]] for i in range(B) for j in range(4)])
    predictions=[]
    for name,v,bound in zip(PLAN,cases.mean(1).T,TARGET):
        a=.05/len(PLAN)
        if np.ptp(v)>0:
            lo,hi=error_band(v,a)
        elif (v==1).all() and name not in ('money','Cprice'):
            lo,hi=exact(v,a)
            if name in ('reduction','Cchange','free'):lo=2*lo-1
        else:
            lo,hi=-np.inf,np.inf
        predictions.append([name,v.mean(),lo,hi,bound,int(lo>bound)])
    dump(dest/'predictions.csv',['name','mean','lower','upper','margin','pass'],predictions)
    print((dest/'predictions.csv').read_text())

if __name__=='__main__':
    run(Path(sys.argv[1]),int(sys.argv[2]) if len(sys.argv)>2 else 5)
