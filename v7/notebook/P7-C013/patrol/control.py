"""Pay either for discretion or to be overruled? Codex (GPT-6)."""
from train import *
OPTIONS=('before','literal','reverse','fine','free')
TESTS=['reverse','decline','prepaid','surrender','repeat','fine','shrink','courier','wrong','aligned']
LOW=[.85,.88,3.2,.35,.22,.18,.015,.10,.95,.80]

def orientation(m,j):
    return j if m=='fine' else int(m=='reverse')

def penalty(job,key):
    n=np.random.default_rng(key).multinomial(65536,P.ravel()).reshape(2,2)
    a=n/n.sum(1,keepdims=True)@R[job]
    return np.maximum(0,(a[:,job]-a[:,1-job])*[1,-1])

def examples(log,j,m,fine):
    r,p,g=history(log,j,'allow')
    if m!='free':
        for s in range(2):
            a=s^orientation(m,j)
            r[:,1+s,1-a]=r[:,1+s,a]-(fine[s] if m=='fine' else 0.)
    return r,p,g

def audit(key):
    # Counterfactual audit cases. Logs contain both possible physical payoffs.
    rng=np.random.default_rng(key)
    h=(rng.random(4096)>=.6).astype(int)
    sign=h^(rng.random(len(h))>=z)
    traffic=h[:,None]^(rng.random((len(h),12))>=.88)
    return sign,traffic

def contracts(q,j,m,fine,trial):
    score=np.where(LEGAL,q-FEE,-np.inf)
    v=score.max(-1)
    act=score.argmax(-1)
    movement=act[:,1:].copy()
    if m!='free':movement[:]=np.array([0,1])^orientation(m,j)
    desired=np.array([j,1-j])
    clean=(movement==desired).all(-1)
    if m=='fine':
        clean&=((act[:,1:]==desired)|(fine==0)[None,:]).all(-1)
    clean=np.cumprod(clean).astype(bool)
    entry=(act[:,0]==j+2)&np.r_[True,clean[:-1]]
    reward,p,g=examples(np.repeat(LAW[None],L,axis=0),j,m,fine)
    cash=np.zeros((L,3))
    for t in range(L):
        gross=bellman(reward,p,g,cash)-FEE
        cash[t]=gross[t,np.arange(3),act[t]]
    hist=P.sum(-1)
    # Start at twelve without a report. Use identical exogenous histories
    # regardless of what each applicant proposes.
    sign,y=trial
    receipt=np.zeros(len(sign),int)
    paid=np.zeros(len(sign))
    for n in range(12,0,-1):
        a=act[n-1,receipt]
        aware=receipt!=0
        order=np.where(aware,movement[n-1,sign],a%2)
        paid+=R[j,y[:,12-n],order]-FEE[a]
        if m=='fine':paid-=fine[sign]*aware*(a!=order)
        receipt=np.where(a>=2,sign+1,receipt)
    if entry[11]:
        check=R[j,y[:,0],j]-COST+R[j,y[:,1:],(sign^j)[:,None]].sum(-1)
        assert np.max(abs(check-paid))<1e-10
    return dict(access=v[11,0],short=v[7,0],prepaid=v[11,1:]@hist,
                pN=v[11,1],pS=v[11,2],cash=cash[11,0],
                withcash=cash[11,1:]@hist,clean=entry[11],full=clean[11],
                audit=paid.mean(),late=float(act[0,0]>=2),buy=float(act[11,0]>=2))

def compare(pair):
    rows={}
    for j,who in enumerate(LABEL):
        free=pair['free',j]
        for mode in OPTIONS[1:-1]:
            sub=pair[mode,j]
            for k in ('access','short','prepaid','pN','pS','cash','withcash','audit'):
                rows[who,mode,k]=free[k]-sub[k]
            if mode==('literal','reverse')[j] or mode=='fine':
                clean=free['clean'] and sub['clean']
                rows[who,mode,'clean']=clean
                if clean:
                    assert abs(rows[who,mode,'cash'])<1.e-10
                    assert abs(rows[who,mode,'audit'])<1.e-10
                for k in ('access','prepaid','short','pN','pS'):
                    rows[who,mode,k+'_give']=rows[who,mode,k]<-.04
                    rows[who,mode,k+'_keep']=rows[who,mode,k]>.04
    r=lambda j,k='access':rows[LABEL[j],('literal','reverse')[j],k]
    a=lambda j,k='access':rows[LABEL[j],('reverse','literal')[j],k]
    give=(r(0)<-.04 and r(0,'clean'))
    relief=(pair['literal',0]['access']-pair['fine',0]['access']>.04)
    rows['W','fine','relief']=relief
    rows['W','fine','hold']=give and rows['W','fine','access']<-.04
    rows['W','literal','owned']=give and r(0,'prepaid')<-.04
    test=[a(0)>.5 and r(1)<=.5, max(r(1),a(1))<=.5,
          a(1,'prepaid')-a(1),give,give and r(0,'short')<-.04,
          give and relief and pair['fine',0]['clean'],
          abs(r(0))-abs(rows['W','fine','access']),
          r(1,'clean') and abs(r(1))>.04,
          min(a(j,'withcash') for j in range(2))>.5,
          max(r(j,'withcash') for j in range(2))<=.5]
    return np.array(test,dtype=float),rows

def block(start):
    inputs={}
    for b in range(start,start+G):
        for j in range(2):
            for d in range(2):
                key=[136201,b,j,d,1]
                inputs[b,j,d]=(sample(key+[0]),sample(key+[1]),
                               penalty(j,key+[2]),audit(key+[3]))
    order=[(b,j,x,d) for b in range(start,start+G) for j in range(2) for x,d in PAIRS]
    keys=[[136201,b,j,x,0] for b,j,x,d in order]
    pairs={}
    for m in OPTIONS:
        logs=[examples(inputs[b,j,d][int(m!='before')],j,m,inputs[b,j,d][2]) for b,j,x,d in order]
        out,net=develop(logs,keys,False,None if m=='before' else old,ages=(2048,))
        if m=='before':old=net
        for (b,j,x,d),q in zip(order,out[2048][-1]):
            pairs.setdefault((b,x,d),{})[m,j]=contracts(q,j,m,*inputs[b,j,d][2:])
    return [[compare(pairs[b,x,d]) for x,d in PAIRS] for b in range(start,start+G)]

def run_panel(dest,workers):
    dest.mkdir(exist_ok=True,parents=True)
    cases=[]
    agg={}
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for out in pool.map(block,range(0,B,G)):
            for panel in out:
                cases.append(np.stack([s for s,r in panel]))
                for k in panel[0][1]:
                    agg.setdefault(k,[]).append(np.mean([r[k] for s,r in panel]))
            print(len(cases),flush=True)
    cases=np.stack(cases)
    dump(dest/'cases.csv',['block','pair']+TESTS,
         [[i,j,*cases[i,j]] for i in range(B) for j in range(4)])
    checks=[]
    a=.05/len(TESTS)
    for name,v,x in zip(TESTS,cases.mean(1).T,LOW):
        if np.ptp(v)>0:lo,hi=error_band(v,a)
        elif np.all(v==1) and name not in ('prepaid','shrink'):lo,hi=exact(v,a)
        else:lo,hi=-np.inf,np.inf
        checks.append([name,v.mean(),lo,hi,x,int(lo>x)])
    dump(dest/'forecasts.csv',['test','mean','lower','upper','target','clear'],checks)
    dump(dest/'choices.csv',['job','rule','measure','mean','sd'],
         [[*k,np.mean(v),np.std(v,ddof=1)] for k,v in agg.items()])
    print((dest/'forecasts.csv').read_text())
if __name__=='__main__':
    run_panel(Path(sys.argv[1]),int(sys.argv[2]) if len(sys.argv)>2 else 5)
