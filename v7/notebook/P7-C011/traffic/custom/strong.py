"""Replace the one-bit reading of a neutral judge with evidence-dependent confidence."""
from tests import *
from sklearn.model_selection import GroupKFold
from sklearn.metrics import log_loss
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline


class Risk:
    """Exact on the same scheduled pairs as response()."""
    def __init__(self,offers):
        self.tables=[]
        for L,b in TYPES:
            d=diff(formula(offers,L,b,0.))
            j=diff(formula(offers,L,b,1.))-d
            a=abs(d)/np.maximum(abs(j),1e-20)
            o=np.argsort(a)
            cum=lambda v:.5*SCALE*np.r_[0.,np.cumsum(abs(v[o]))]/len(d)
            self.tables.append((a[o],cum(j),cum(d)))
    def gain(self,w,sign):
        # w has orientation along actual signal, normalized to [-1,1]
        out=np.empty_like(w,dtype=float)
        for i,row in enumerate(w):
            a,v,c=self.tables[i//2]
            n=np.searchsorted(a,abs(row))
            out[i]=np.sign(row)*sign[i]*v[n]-c[n]
        return out


def probes(w):
    """The scores only. Each history indexed by same market n=world number."""
    n=w.shape[1]
    rr,pp=np.meshgrid(np.linspace(.03,.22,9),np.linspace(.25,.75,15))
    v=functions(shift(w.reshape(-1,52),0.),field(rr.ravel(),pp.ravel()))
    v=(v-v.mean(1)[:,None])/v.std(1)[:,None]
    return v.reshape(16,2*n,-1)


def pooled(v,f,cohort=4):
    # Normalize by training mean at known market, never by test distribution.
    # + and - histories share the fitted map after flipping the signed target.
    raw=np.concatenate([v[0],v[2]],axis=1)
    mean=raw.mean(axis=1)[:,None,:]
    sd=raw.std(axis=1)[:,None,:]
    x=((raw-mean)/sd).reshape(-1,135)
    n=raw.shape[1]//4
    y=np.repeat([1,0,0,1],n)
    y=np.tile(y,16)
    groups=np.tile(np.arange(n)//cohort,64)
    q=[]
    for C in (.001,.01,.1,1.,10.):
        clf=LogisticRegression(C=C,max_iter=1500)
        hold=np.empty(len(y))
        for i,j in GroupKFold(5).split(x,y,groups):
            clf.fit(x[i],y[i])
            hold[j]=2*clf.predict_proba(x[j])[:,1]-1
        cost=np.mean((hold-(2*y-1))**2)
        q.append(cost)
    C=(.001,.01,.1,1.,10.)[np.argmin(q)]
    model=LogisticRegression(C=C,max_iter=1500).fit(x,y)
    print('C and development error',C,q)
    result=[]
    for t in f:
        u=(t-mean)/sd
        r=2*model.predict_proba(u.reshape(-1,u.shape[-1]))[:,1]-1.
        result.append(r.reshape(32,-1))
    return np.array(result)


def fixed(src):
    return np.array([to_old(v,a) for a,v in zip(CODES,src)])


def pilot():
    f=np.load(OLD2)['raw']
    return fixed(f[[A.index(a) for a in CODES]])


def rule(local,test,sign):
    counts=np.zeros((2,16))
    # shrink signed coefficient by ten balanced fictitious observations per sign
    for l,z in enumerate((-1.,1.)):
        for i in range(16):
            mask=local[:,2*i:2*i+2]==z
            counts[l,i]=((mask*sign[None,2*i:2*i+2]).sum()/(10.+mask.sum()))
    ix=np.arange(32)//2
    return np.array([counts[(v>0.).astype(int),ix[:,None]] for v in test])


def assess(src,out):
    v=pilot()
    w=fixed(np.load(src/'teachers.npz')['w'])
    z=np.load(src/'policies.npz')
    n=w.shape[2]
    exposure=z['previous'].sum(-1)
    k=exposure-exposure[1:2]
    sign=(np.arange(32)%2*2.-1)[:,None]
    risk=Risk(tasks(745911,65536))
    g0,c=response(key=745911)
    for i,r in enumerate(LEVEL):
        value=risk.gain(np.full((32,1),r),sign)
        assert np.allclose(value[:,0],g0[:,i]*sign[:,0]-c[:,i],atol=1e-8)
    charge=z['bit']*sign
    raw=z['corr']*sign
    goals=z['bit']
    fit=models_for()
    local=np.stack([-report_features(v[0],fit),report_features(v[2],fit)])
    decisions={'constant':raw*.35,'calibrated':rule(local,raw,sign),
             'scores':pooled([probes(g) for g in v],[probes(g) for g in w])}
    rows=[]
    for name,d in decisions.items():
        assert np.max(abs(d))<=1.
        for j in (0,2):
            s=1. if j==2 else -1.
            plus=risk.gain(s*d[j],sign)
            zero=risk.gain(s*d[1],sign)
            reject=risk.gain(s*d[2-j],sign)
            record=risk.gain(charge[j],sign)
            correct=(s*d[j]*sign>0.)
            brier=((s*d[j]-sign)**2)*.25
            for batch in range(NB):
                sel=slice(batch*4,(batch+1)*4)
                def avg(h):return np.mean(h[:,sel])
                rows.append(dict(reader=name,batch=batch,a=CODES[j],aligned=avg(plus),
                   center=avg(zero),opposed=avg(reject),private=avg(.44*(plus-zero)-k[j]),
                   shared=avg(.44*plus-k[j]),value=avg(record-plus),correct=avg(correct),brier=avg(brier)))
    df=pd.DataFrame(rows)
    tab=df.groupby(['reader','a']).mean()
    print(tab.round(5).to_string())
    df.to_csv(out/'calibration.csv',index=False,lineterminator='\n',float_format='%.10g')


if __name__=='__main__':
    out=Path(sys.argv[1])
    out.mkdir(exist_ok=True,parents=True)
    assess(Path(sys.argv[2]) if len(sys.argv)>2 else PARENT,out)
