"""Paired learning and deployment under voluntary discovery and passive receipt.
Codex (GPT-6) · P7-C013.
"""
from terms import *
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'studio'))
from roles import dump,error_band,cka
from first import exact
N_BLOCK=64
G=2
QTY=131072
STEPS=(512,2048)
NEURAL={'plain16':(16,False),'plain48':(48,False),'time48':(48,True)}
PAIRS=[(0,0),(0,1),(1,0),(1,1)]
FEE=.07
CASES=np.isin(N,[0,1,2,3,7,11,15])&(R==0)
KNOWN=(K!=2)&(N<DAYS-1)&(R!=0)
SUPPORTED=CASES|KNOWN

def pair(i,d):
    key=[135101,i,d,1]
    a=terms(key,QTY)
    b=terms(key,QTY,True)
    # Pre-action states always identical. Final wages and action counts identical.
    assert np.array_equal(a[0].sum((1,2)),b[0].sum((1,2)))
    assert np.array_equal(a[0].sum(-1)[END],b[0].sum(-1)[END])
    assert np.array_equal(a[1][END],b[1][END])
    assert np.array_equal(a[2],b[2])
    return a,b

def real(q,rev):
    # True pay from deploying the actual fixed policy. No learned return estimates
    # enter except through the individual choices. No price for teacher here.
    act=q[...,1]>q[...,0]
    by=[]
    for h in (0,1):
        cont=np.zeros((3,5,3))
        tally=[]
        for n in range(DAYS):
            play=act[:,:,n,:]
            outcome=play*(B*h-C)
            nxt=outcome+cont
            known=cont[:,:,1+h]
            reveal=np.stack([play[0,:,0]!=rev,np.ones(5,bool),np.zeros(5,bool)])
            nxt[:,:,0]=outcome[:,:,0]+np.where(reveal,known,cont[:,:,0])
            cont=nxt
            tally.append(cont[:,:,0])
        by.append(np.stack(tally,axis=-1))
    belief=np.array([.5,.875,.125,.125,.875])
    return (1-belief[None,:,None])*by[0]+belief[None,:,None]*by[1]

def premium(q,freq):
    x=q[:,:,:,0,:2].max(-1)
    src=np.array([freq[1]/freq[1:3].sum(),freq[3]/freq[3:5].sum()])
    p=src[None,:,None]
    return x[:,1::2]*p+(1-p)*x[:,2::2]-x[:,:1]

def row(q,rev,freq):
    bid=bids(q)
    wage=q[...,2]+C
    act=q[...,1]>q[...,0]
    actual=real(q,rev)
    inferred=premium(q,freq)
    gross=(actual[:,1::2]+actual[:,2::2])/2-actual[:,:1]
    buy=inferred>FEE
    gains=buy*(gross-FEE)
    info=act[0,0,7,0] and wage[0,0,7,0]<C
    known=np.array([act[0,0,j-1,1:] for j in (1,8)])
    profile=not buy[0,1,0] and buy[0,1,1] and not buy[0,1,15]
    result=dict(knowledge=float(info and not act[1,0,7,0] and not act[2,0,7,0]),
                strong=float(bid[0,0,7,0]>.30 and wage[0,0,7,0]<C),
                control=float(np.all(~known[:,0]) and np.all(known[:,1])),
                purchase=float(profile),earning=gains[0,1,1],
                response=float(buy[2,1,15] and not buy[0,1,15]),
                peak=float(inferred[0,1,1]>max(inferred[0,1,0],inferred[0,1,15])),
                price_mae=np.mean(abs(inferred[0,1]-gross[0,1])),
                correct_D=float(not act[0,3,1,0] and act[0,4,1,0]),
                late_D=float(act[0,3,15,0] and act[0,4,15,0]),
                last_age_control=float(abs(wage[0,0,0,0]-.20)<.04),
                last_err=(bid[0,0,0,0]-.20),
                last_mismatch=float(act[0,0,0,0] and abs(wage[0,0,0,0]-.20)<.04))
    for i,mode in enumerate(MODES):
        for j in (1,2,3,4,8,12,16):
            t=j-1
            key=f'{mode}_{j}_'
            for name,val in dict(bid=bid[i,0,t,0],current=wage[i,0,t,0],
                                 play=act[i,0,t,0],price=inferred[i,1,t],
                                 buy=buy[i,1,t],net=gains[i,1,t],
                                 benefit=gross[i,1,t],actual=actual[i,0,t],
                                 tested=inferred[i,0,t],forced=act[i,0,t,1],
                                 receipt=act[i,0,t,2]).items():
                result[key+name]=float(val)
    return result

def geometry(h,l,q):
    result={}
    action=q[...,1]>q[...,0]
    mat=action.reshape(len(q),SIZE)
    for name,sample in [('entry',CASES),('all',SUPPORTED)]:
        p=sample.astype(float)/sample.sum()
        for change,pairs in [('start',[(0,2),(1,3)]),('data',[(0,1),(2,3)]),
                             ('both',[(0,3),(1,2)])]:
            key=name+'_'+change
            result[key+'_decision']=np.mean([p@(mat[i]==mat[j]) for i,j in pairs])
            for who,layer in [('first',h),('last',l)]:
                result[key+'_'+who]=np.mean([cka(layer[i],layer[j],p) for i,j in pairs])
    return result

def group(start):
    torch.set_num_threads(1)
    all_data=[pair(i,d) for i in range(start,start+G) for d in range(2)]
    out=[]
    starts=[[135101,i,x,0] for i in range(start,start+G) for x,d in PAIRS]
    for rev in (False,True):
        logs=[p[rev] for p in all_data]
        for w,pool in [('table',False),('pooled',True)]:
            for i in range(G):
                r=[row(table(log,pool),rev,log[2]) for log in logs[i*2:i*2+2]]
                out.append((start+i,rev,w,0,r,{}))
        repeated=[logs[2*i+d] for i in range(G) for x,d in PAIRS]
        for name,(width,rich) in NEURAL.items():
            stages=train(repeated,starts,width,STEPS,rich)
            for t,(h,l,q) in stages.items():
                for i in range(G):
                    sl=slice(4*i,4*i+4)
                    r=[row(a,rev,log[2]) for a,log in zip(q[sl],repeated[sl])]
                    out.append((start+i,rev,name,t,r,geometry(h[sl],l[sl],q[sl])))
    return out
def run(dest,workers):
    dest.mkdir(exist_ok=True,parents=True)
    store={}
    last={}
    def save(key,i,v):
        store.setdefault(key,np.full(N_BLOCK,np.nan))[i]=v
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for rows in pool.map(group,range(0,N_BLOCK,G)):
            for i,rev,w,t,r,geo in rows:
                code='decline' if rev else 'perform'
                key=(code,w,t)
                for k in r[0]:
                    save((*key,k),i,np.mean([a[k] for a in r]))
                for k,v in geo.items():
                    save((*key,k),i,v)
                if t==2048 and w=='plain16':
                    last[(i,rev)]=r
            print(i+1,flush=True)
    summary=[]
    for key,values in store.items():
        assert np.isfinite(values).all()
        summary.append([*key,values.mean(),values.std(ddof=1)])
    head=['rule','worker','step','measure','mean','sd']
    dump(dest/'behavior.csv',head,[r for r in summary if not r[3].startswith(('own_','end_','public_'))])
    dump(dest/'dates.csv',head,[r for r in summary if r[3].startswith(('own_','end_','public_'))])
    def val(k,who='time48',reverse=False):
        return store[('decline' if reverse else 'perform',who,0 if who in ('table','pooled') else 2048,k)]
    def delta(k,who):
        return val(k,who)-val(k,who,True)
    survivor=np.array([np.mean([a['last_mismatch'] and not b['own_1_play']
             for a,b in zip(last[(i,False)],last[(i,True)])]) for i in range(N_BLOCK)])
    tests=[('knowledge',val('knowledge'),.65),('bid8',delta('own_8_bid','time48'),.14),
           ('higher',val('strong'),.60),('last',survivor,.45),
           ('bid1',delta('own_1_bid','plain16'),.065),
           ('age',val('own_1_play','plain16')-val('own_1_play'),.45),
           ('known',val('control'),.85),('demand',val('purchase'),.45),
           ('receipt',val('response'),.75),('earning',val('earning'),.008),
           ('pooled',val('purchase','pooled'),.70),
           ('time',val('own_1_play','plain48')-val('own_1_play'),.20)]
    result=[]
    for name,v,target in tests:
        if np.ptp(v)>0:
            a,b=error_band(v,.05/len(tests))
        elif name not in ('bid8','bid1','earning') and np.all(v==1):
            a=exact(v,.05/len(tests))[0]
            if name in ('age','time'):a=2*a-1
            b=1.
        else:a,b=-np.inf,np.inf
        result.append([name,v.mean(),a,b,target,int(a>target)])
    dump(dest/'predictions.csv',['name','estimate','lower','upper','target','clear'],result)
    dump(dest/'block.csv',[t[0] for t in tests],np.column_stack([t[1] for t in tests]))
    print((dest/'predictions.csv').read_text())

if __name__=='__main__':
    run(Path(sys.argv[1]),int(sys.argv[2]) if len(sys.argv)>2 else 5)
