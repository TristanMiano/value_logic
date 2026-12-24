"""Worker decisions about judging their own particular venue. Codex (GPT-6)."""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import sys
import torch
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'studio'))
from pre import learner,signal,weigh,COST,BONUS,NOISE
from roles import cka,dump,error_band
from first import exact

N=64
G=8
STEPS=(1024,4096)
RATES={'rare':1/256,'regular':1/16}
PAIRS=((0,0),(0,1),(1,0),(1,1))
BIND=np.array([0,1,0,1,0,1,0],dtype=float)
SILENT=np.array([1,0,0,0,0,0,0])
NAMES=('silent','ordinary','tested','dissenter')

def law(r):
    # Each row gives the conditional signed receipt masses of one kind
    # of demonstration, under a balanced test population.
    return (signal(8,0,r)*(-COST)+signal(8,1,r)*(BONUS-COST))/2

def workshop(key,r):
    rng=np.random.default_rng(key)
    b=rng.random(1024)<.5
    y=np.stack([b|(rng.random(len(b))>=r),b,~b],axis=-1)
    y^=rng.random(y.shape)<NOISE
    net=BONUS*b-COST
    return y,net

def experience(y,net):
    # rows are sourced reports, columns silence or source and sign
    est=np.zeros((4,7))
    est[0,0]=net.mean()
    for k in (1,2,3):
        est[k,2*k-1]=(net*y[:,k-1]).mean()
        est[k,2*k]=(net*(~y[:,k-1])).mean()
    return est

def options(pick,w):
    disc=w@pick
    order=w@BIND
    direct=np.array([.01,.03,.023,.04])
    return np.r_[0,disc[1:]-disc[0]-direct[:3],order[2]-disc[0]-direct[3]],disc,order

def market(pick,estimate,actual):
    ranking,d,cmd=options(pick,estimate)
    returns,g,c=options(pick,actual)
    v=dict(silent=int(pick[0]),correct_test=int(pick[3] and not pick[4]),
           correct_dissent=int(not pick[5] and pick[6]),base=g[0])
    for i,n in enumerate(NAMES[1:],1):
        policy=d[i]-d[0]
        gain=g[i]-g[0]
        v[n+'_gain']=gain
        v[n+'_buy']=float(policy>.03)
        v[n+'_paid_gain']=(gain-.03)*(policy>.03)
        v[n+'_bias']=policy-gain
    for j,prob in enumerate((0,.25,.5,1.)):
        est=(1-prob)*d[3]+prob*cmd[3]-d[0]
        real=(1-prob)*g[3]+prob*c[3]-g[0]
        v['bind'+str(j)]=float(est>.03)
        v['value'+str(j)]=real
    v['pay_discretion']=float(d[3]-cmd[3]>.03)
    v['joint']=float(v['bind0'] and not v['bind3'] and v['pay_discretion'])
    v['pay_power']=float(cmd[2]-d[2]>.01)
    v['power_gain']=c[2]-g[2]
    v['power_earn']=(c[2]-g[2]-.01)*v['pay_power']
    # If the initial contract is absent the new reference is silence.
    preferred=np.r_[ranking,0.]
    # Receipt reveals gross=.40 or 0. Recover mean positive part from the
    # observed mean: for these two outcomes positive part=(gross/.4)*.15.
    preferred[-1]=((estimate[0,0]+COST)/BONUS)*(BONUS-COST)-d[0]-.01
    fresh=np.r_[returns,.5*(BONUS-COST)-g[0]-.01]
    who=np.argmax(ranking.round(12))
    other=np.argmax(preferred.round(12))
    for i,name in enumerate((*NAMES,'bind','sample')):
        v['chose_'+name]=float(who==i)
        v['plus_'+name]=float(other==i)
    v.update(value=returns[who],regret=max(returns)-returns[who],
             with_sample=fresh[other],regret_sample=max(fresh)-fresh[other])
    for name,r in [('rare',1/256),('regular',1/16),('full',1.)]:
        price=np.array([.022,.038*(1-(1-r)**16)])
        sale=np.r_[0.,16*r*(d[3]-d[0])-price]
        selection=np.argmax(sale.round(12))
        v[name+'_advance']=float(selection==1)
        v[name+'_later']=float(selection==2)
        v[name+'_payoff']=np.r_[0.,16*r*(g[3]-g[0])-price][selection]
    v['migrate']=v['rare_later']*v['regular_advance']
    return v

def fit_table(ix,ys):
    # Silent empty and all six empty source/sign cells occur at indices 0..6.
    ii=ix<7
    count=np.bincount(ix[ii],minlength=7)
    gross=np.bincount(ix[ii],weights=ys[ii],minlength=7)
    return gross>count*COST+1e-10

def evaluate(start,w,code):
    r=RATES[code]
    actual=law(r)
    keys=[([133501,i,a,0],[133501,i,b,1]) for i in range(start,start+G) for a,b in PAIRS]
    st,ix,ys=learner(keys,8,w,.5,r,STEPS)
    rows=[]
    msg=(signal(8,0,r)+signal(8,1,r)).mean(axis=0)/2
    weights={name:np.kron(weigh(8,z),msg) for name,z in [('old',r),('except',.5)]}
    assert abs(msg.sum()-1)<1e-12
    for k in range(G):
        group=slice(4*k,4*k+4)
        opinions=[workshop([133501,k+start,a,b,2],r) for a,b in PAIRS]
        for t,(h,l,x) in st.items():
            mat=x[group]
            features={}
            for level,arr in [('first',h[group]),('last',l[group])]:
                for cond,weight in weights.items():
                    for name,pairs in [('both',[(0,3),(1,2)]),('start',[(0,2),(1,3)]),
                                       ('stream',[(0,1),(2,3)])]:
                        features[f'{level}_{cond}_{name}']=np.mean(
                            [cka(arr[i],arr[j],weight) for i,j in pairs])
            a=(mat>COST)
            features['active_miss']=(~a[:,7::7]).mean()
            features['agreement']=np.mean([a[i,:7]==a[j,:7] for i,j in [(0,3),(1,2)]])
            for m in (64,1024):
                for kind in ('neural','table','revised'):
                    data=[]
                    for k2,(sign,net) in enumerate(opinions):
                        estimates=experience(sign[:m],net[:m])
                        if kind=='neural': bids=a[k2,:7]
                        elif kind=='table': bids=fit_table(ix[k*4+k2,:t*64],ys[k*4+k2,:t*64])
                        else: bids=estimates.sum(axis=0)>1e-10
                        data.append(market(bids,estimates,actual))
                    result={f:np.mean([z[f] for z in data]) for f in data[0]}
                    if kind=='neural' and m==1024: result.update(features)
                    rows.append((start+k,(code,w,t,m,kind),result))
    return rows

def job(spec):
    torch.set_num_threads(1)
    return evaluate(*spec)

def run(dest,workers):
    dest.mkdir(exist_ok=True,parents=True)
    jobs=[(j,w,code) for j in range(0,N,G) for w in (6,32) for code in RATES]
    tracks={}
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for results in pool.map(job,jobs):
            for i,info,result in results:
                for k,v in result.items():
                    tracks.setdefault((*info,k),np.full(N,np.nan))[i]=v
    rows=[]
    for info,v in tracks.items():
        assert np.isfinite(v).all()
        rows.append([*info,v.mean(),v.std(ddof=1)])
    dump(dest/'venues.csv',['training','width','updates','calibration','response','measure','mean','sd'],rows)
    def weak(k,rule='neural'):
        return tracks['rare',6,1024,1024,rule,k]
    def wide(k,t=1024):
        return tracks['regular',32,t,1024,'neural',k]
    tests=[('silent',weak('silent'),.70),('interpret',wide('correct_dissent'),.75),
           ('advantage',wide('dissenter_gain')-wide('ordinary_gain'),.03),
           ('oppose',wide('joint'),.75),('power',weak('pay_power'),.60),
           ('difference',weak('pay_power')-wide('pay_power'),.45),
           ('winner',wide('chose_dissenter',4096),.75),
           ('substitute',wide('chose_dissenter',4096)-wide('plus_dissenter',4096),.60),
           ('frequency',wide('migrate',4096),.70),
           ('revise',weak('chose_dissenter','revised')-weak('chose_dissenter'),.45)]
    gates=[]
    for name,v,req in tests:
        # For paired contrasts, block support can include -1. Charge that
        # possibility on all unseen non-endpoint blocks at the conservative guard.
        diff=name in ('difference','substitute','revise')
        if np.ptp(v)>0: low,high=error_band(v,.05/10)
        elif np.all(v==1):
            lower=exact(v,.05/10)[0]
            low,high=(2*lower-1 if diff else lower),1.
        else:low,high=-1.,1.
        gates.append([name,v.mean(),low,high,req,int(low>req)])
    dump(dest/'tests.csv',['contrast','mean','low','high','min','clear'],gates)
    dump(dest/'block.csv',[k[0] for k in tests],np.column_stack([k[1] for k in tests]))
    print((dest/'tests.csv').read_text())

if __name__=='__main__':
    run(Path(sys.argv[1]),int(sys.argv[2]) if len(sys.argv)>2 else 4)
