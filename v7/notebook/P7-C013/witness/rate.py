"""P7-C013 · Codex (GPT-6). A student of imperfect judgments.
All directions are compared on the same hidden sign within each practice arm.
"""
from pathlib import Path
import sys
import numpy as np
from scipy.special import ndtr
from scipy.stats import t
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'ring'))
from first import exact, error_band, dump, FLAT as F, WHIRL as W

n=11
u=np.ones(n)/n
d=(np.arange(n)-5)*3/220
mu=F@d
Id=np.eye(n)
def intrinsic(s):
    return (F*(u+s*d))@F.T-np.outer(mu,mu)
delta=intrinsic(1)-intrinsic(-1)
assert np.allclose(np.diag(delta),-2*d)
assert np.isclose((delta**2).sum(),8.1)
assert np.isclose((W@d)[0]-(W@d)[5],.75)
sd=.25

def quadratic(x,a):
    return ((x@a)*x).sum(axis=-1)

def gauss(m,sub=1.,noise=sd**2):
    p=intrinsic(1)/(m*sub)+Id*noise
    q=intrinsic(-1)/(m*sub)+Id*noise
    return np.linalg.inv(q)-np.linalg.inv(p),np.linalg.slogdet(p)[1]-np.linalg.slogdet(q)[1]

def arm(m):
    rng=np.random.default_rng(13031000+m)
    counts=sorted(set([16,(m//16)**2]+([256] if m==512 else [])))
    ga,b=gauss(m)
    center=(intrinsic(1)+intrinsic(-1))/(2*m)+Id*sd**2
    total={k:{} for k in counts}
    for _ in range(128):
        s=rng.choice([-1,1],size=(64,1,1))
        p=u+d*s
        z=rng.multinomial(m,np.broadcast_to(p,(64,max(counts),n)))
        clean=(s*(z@F.T))/m
        e=rng.normal(0,sd,clean.shape)
        x=clean+e-mu
        # Expected payoff of choosing one's own empirical maximum, including ties.
        a=clean[:,:16]
        mark=a==a.max(axis=2,keepdims=True)
        competence=((mark*mu).sum(axis=2)/mark.sum(axis=2)).mean(axis=1)
        for k in counts:
            v=x[:,:k]
            def success(r):return (np.where(r>0,1,-1)==s.ravel()).astype(float)
            q=quadratic(v,delta).mean(axis=1)-(delta*center).sum()
            diag=np.diag(delta)
            z0=(np.mean(v*v,axis=1)-np.diag(center))@diag
            mbar=v.mean(axis=1)*np.sqrt(k)
            shared=clean[:,0]-mu+e[:,:k].mean(axis=1)
            j,l=gauss(m,noise=sd**2/k)
            results=dict(teacher=competence,full=success(q),diagonal=success(z0),
                         law=success(quadratic(v,ga).mean(axis=1)-b),
                         average=success(quadratic(mbar,ga)-b),
                         shared=success(quadratic(shared,j)-l))
            for name,item in results.items():
                total[k].setdefault(name,[]).append(item)
    return {k:{key:np.concatenate(v) for key,v in items.items()} for k,items in total.items()}

def difference(a,b,alpha):
    v=a.var(ddof=1)/len(a)
    w=b.var(ddof=1)/len(b)
    df=(v+w)**2/(v**2/(len(a)-1)+w**2/(len(b)-1))
    err=t.isf(alpha/2,df)*np.sqrt(v+w)
    avg=a.mean()-b.mean()
    return avg-err,avg+err

def run(dest):
    data={}
    lines=[]
    for m in [16,64,128,256,512]:
        for k,values in arm(m).items():
            data[m,k]=values
            pred=ndtr(np.sqrt(k/8)*np.linalg.norm(delta)/(sd**2*m))
            lines.append([m,k,pred,*[a.mean() for a in values.values()]])
    dest.mkdir(parents=True,exist_ok=True)
    dump(dest/"precision.csv",["exposures","reports","limiting","teacher","full","diagonal","law","average","shared"],lines)
    tests=[]
    alpha=.05/8
    def check(tag,a,b,low,high=2.,how="paired"):
        if how=="independent":lo,hi=difference(a,b,alpha)
        elif how=="exact":lo,hi=exact(a,alpha)
        else:lo,hi=error_band(a-b,alpha)
        tests.append([tag,(a-b).mean(),lo,hi,low,"" if high>1 else high,int(lo>low and hi<high)])
    early,late=data[16,16],data[512,16]
    check("gain teacher",late["teacher"],early["teacher"],.025,how="independent")
    check("decline reader",early["full"],late["full"],.28,how="independent")
    check("256 near limit",data[256,256]["full"],0.,.79,.87,"exact")
    final=data[512,1024]
    check("512 near limit",final["full"],0.,.80,.88,"exact")
    check("quantity",final["full"],data[512,256]["full"],.105)
    for key in ("average","shared","diagonal"):
        check(key,final["full"],final[key],.20)
    dump(dest/"precision_tests.csv",["contrast","estimate","lower","upper","min","max","clears"],tests)
    for f in ("precision.csv","precision_tests.csv"):print((dest/f).read_text())

if __name__=='__main__':
    run(Path(sys.argv[1]))
