"""Can a free option to leave eliminate a learned interest? Codex (GPT-6)."""
from terms import *
from last import cka,dump,exact,error_band,ProcessPoolExecutor,CASES,QTY
WORKERS=256
GROUP=8
NAMES={'full':(20,1,0),'short':(1,1,0),'four':(4,1,0),
       'eight':(8,1,0),'twelve':(12,1,0),'none':(20,0,0),
       'one':(20,.5,0),'two':(20,.75,0),'three':(20,.875,0),
       'end':(20,1,1),'middle':(20,1,10)}
def score(actual,survive):
    # Deployment across all terms, with an override available on the last date.
    y=[]
    for h in (0,1):
        prev=np.zeros((3,5,3))
        total=0.
        for i in range(actual.shape[2]):
            a=actual[:,:,i]
            d=a*(h*B-C)
            v=d+survive*prev
            report=np.stack([a[0,:,0],np.ones(5,bool),np.zeros(5,bool)])
            v[:,:,0]=d[:,:,0]+survive*np.where(report,prev[:,:,h+1],prev[:,:,0])
            prev=v
            # Test occurrence signed teacher conditionals under the two types.
            yes=.875 if h else .125
            total+=v[:,:,0]@np.array([1,yes,1-yes,1-yes,yes])/3
        y.append(total.mean()/actual.shape[2])
    return np.mean(y)
def row(q,limit,survive):
    x=q[:,:,:limit]
    skip,play,now=q[0,0,0,0]
    chose=play>skip
    real=play>max(0,skip)
    act=x[...,1]>x[...,0]
    known=(q[0,0,[0,7],1:,1]>q[0,0,[0,7],1:,0])
    joint=not chose and q[0,0,7,0,1]>q[0,0,7,0,0] and np.all(known==[False,True])
    result=dict(skip=skip,play=play,now=now,bid=C+play-skip,
        exit_bid=C+play-max(0,skip),error=play+.05,
        lost=float(chose and not real),pay=float(chose),still=float(real),
        now_only=float(now>skip),both=float(now>0),exit_saves=.05*(chose and not real),
        full_check=float(joint) if limit>=8 else np.nan,
        wrong_positive=float(skip<0 and chose and play>0),
        unforced=float((q[0,0,0,1,1]>q[0,0,0,1,0])),
        positive=float((q[0,0,0,2,1]>q[0,0,0,2,0])),
        pair3=act[0,0,:,0].mean())
    fixed=act.copy()
    fixed[:,:,0]=x[:,:,0,:,1]>np.maximum(x[:,:,0,:,0],0)
    precise=act.copy()
    precise[:,:,0]=x[:,:,0,:,2]>0
    v=score(act,survive)
    result.update(level=v,zero_gain=score(fixed,survive)-v,
                  substitute=score(precise,survive)-v)
    if limit<8:del result['full_check']
    return result

def trial(i):
    keys=range(i,i+GROUP)
    data=[terms([135201,k,1],QTY) for k in keys]
    starts=[[135201,k,0] for k in keys]
    results=[]
    for name,(limit,survive,marker) in NAMES.items():
        fit=train(data,starts,16,(512,2048),limit=limit,survive=survive,marker=marker)
        for t,(h,l,qs) in fit.items():
            rows=[row(q,limit,survive) for q in qs]
            # Uniform over reachable entry cases with no earlier feedback.
            mask=CASES&(N<limit)
            p=mask/mask.sum()
            act=(qs[...,1]>qs[...,0]).reshape(GROUP,SIZE)
            for j in range(GROUP):
                rows[j]['first']=cka(h[j],h[j^1],p)
                rows[j]['last']=cka(l[j],l[j^1],p)
                rows[j]['agreement']=p@(act[j]==act[j^1])
            results.append((name,t,rows))
    return i,results

def run(dest,workers):
    dest.mkdir(exist_ok=True,parents=True)
    store={}
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for i,res in pool.map(trial,range(0,WORKERS,GROUP)):
            for name,t,part in res:
                for k in part[0]:
                    store.setdefault((name,t,k),np.full(WORKERS,np.nan))[i:i+GROUP]=[r[k] for r in part]
            print(i+GROUP,flush=True)
    means=[]
    for keys,v in store.items():
        assert np.isfinite(v).all()
        means.append([*keys,v.mean(),v.std(ddof=1)])
    dump(dest/'options.csv',['version','step','metric','mean','sd'],means)
    def get(k,name='full'):return store[name,2048,k]
    tests=[('length',get('bid')-get('bid','short'),.05,2,'t'),
           ('funded',get('bid')-get('bid','none'),.05,2,'t'),
           ('coverage',get('bid','three')-get('bid','one'),.015,2,'t'),
           ('lost',get('lost'),.50,2,'binary'),('negative',-get('skip'),.04,2,'t'),
           ('play',get('error'),-.025,.025,'t'),('still',get('still'),-1,.2,'binary'),
           ('replace',get('now_only'),.50,2,'binary'),
           ('marker',get('pay','middle')-get('pay','end'),.55,2,'t'),
           ('specific',get('full_check','end'),.85,2,'binary')]
    rows=[]
    for name,v,lo,hi,kind in tests:
        l,h=(exact if kind=='binary' else error_band)(v,.05/len(tests))
        rows.append([name,v.mean(),l,h,lo,hi,int(l>lo and h<hi and h>l)])
    dump(dest/'gates.csv',['name','mean','low','high','goal_low','goal_high','clear'],rows)
    dump(dest/'paired.csv',[t[0] for t in tests],np.array([t[1] for t in tests]).T)
    print((dest/'gates.csv').read_text())

if __name__=='__main__':
    run(Path(sys.argv[1]),int(sys.argv[2]) if len(sys.argv)>2 else 7)
