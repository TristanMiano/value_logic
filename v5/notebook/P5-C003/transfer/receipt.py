"""Summarize held-out decisions. No per-respondent or per-teacher records in output."""
from run import write,location,Path,argparse
from scipy.stats import rankdata,t
import numpy as np
from baskets import PROBLEMS,SOURCES,GROUPS,POOL

ARCHIVE=Path(__file__).with_suffix(".npz")
CRITERIA=("prices","ranks","votes","first","mse","law")
CTL=("move","raw","untrained")
DIRECT=("panel","order","random_law","game","optimum","uniform")
SIZE=(128,32)
HAZ=(.25,.75)


def reduced(record):
    z=record["cash"]
    f=record["forecast"]
    base=len(CTL)
    assert z.shape==(len(SIZE),base+POOL,2,2)
    assert f.shape==(len(SIZE),base+POOL,len(CRITERIA))
    ranks=rankdata(f[:,base:],axis=1)
    target=rankdata(z[:,base:],axis=1)
    def norm(x):
        x=x-x.mean(1,keepdims=True)
        d=np.linalg.norm(x,axis=1,keepdims=True)
        assert d.min()>0
        return x/d
    rho=np.einsum("sta,stij->saij",norm(ranks),norm(target))
    i=np.arange(len(SIZE))[:,None]
    idx=np.argmax(f[:,base:],axis=1)
    idx_all=np.argmax(f,axis=1)
    pool=z[:,base:]
    picked=pool[i,idx]
    return dict(control=z[:,:base],avg=pool.mean(1),oracle=pool.max(1),picked=picked,
                open=z[i,idx_all],outside=(idx_all<base).astype(float),
                direct=record["direct"],rho=rho)


def gather(folder):
    table=[]
    for b in range(GROUPS):
        row=[]
        for name in PROBLEMS:
            for s in SOURCES:
                with np.load(location(folder/"buyers",name+"-"+s,b)) as z:
                    row.append(reduced(z))
        table.append(row)
    return {k:np.array([[r[k] for r in rs] for rs in table]) for k in table[0][0]}


def interval(x):
    x=np.asarray(x)
    a=x.mean(0)
    d=x.std(0,ddof=1)*t.ppf(.975,len(x)-1)/np.sqrt(len(x))
    return f"{a:.7f} [{a-d:.7f},{a+d:.7f}]"


def show(data,detail):
    outside=data["outside"]
    for i,n in enumerate(SIZE):
        for h,rate in enumerate(HAZ):
            print("budget",n,"hazard",rate)
            def extract(k):
                a=data[k][:,:,i,...,h,:]
                if a.ndim==3:
                    return a.mean(axis=(1,2))
                return a.mean(axis=(1,3)).T
            avg,oracle,pick,rho,allowed,control,direct=map(
                extract,("avg","oracle","picked","rho","open","control","direct"))
            print("pool",interval(avg),"best",interval(oracle))
            print("forecast, rank, gain over pool, open gain over pool, frequency control")
            for j,c in enumerate(CRITERIA):
                print(c,interval(rho[j]),interval(pick[j]-avg),interval(allowed[j]-avg),
                      "%.3f"%outside[:,:,i,j].mean())
            print("price minus votes rho",interval(rho[0]-rho[2]))
            print("price share",np.mean(pick[0]-avg)/np.mean(oracle-avg))
            for c,a in zip(CTL+DIRECT,list(control)+list(direct)):
                print(c,round(a.mean(),7),"minus price",interval(a-pick[0]))
            if detail or i==h==0:
                for j,c in enumerate(CRITERIA[1:],1):
                    print("price less "+c,interval(rho[0]-rho[j]),interval(pick[0]-pick[j]))
                for j in range(4):
                    for r in range(2):
                        a=data["avg"][:,j,i,h,r]
                        b=data["picked"][:,j,i,0,h,r]
                        corr=data["rho"][:,j,i,0,h,r]
                        rule=data["direct"][:,j,i,:,h,r]
                        raw=data["control"][:,j,i,1,h,r]
                        print(PROBLEMS[j//2],SOURCES[j%2],("same","other")[r],
                              "rho",interval(corr),"gain",interval(b-a),
                              "prices,raw,panel,law,game,optimum",
                              np.r_[b.mean(),raw.mean(),rule[:,[0,2,3,4]].mean(0)].round(7))
    for k in ("rho","picked"):
        u=data[k][:,:,0,0,:,:]
        if k=="picked":
            u=u-data["avg"][:,:,0]
        print(k,"cross-domain effect",interval((u[:,:,0,1]-u[:,:,0,0]).mean(1)),
              "hazard increase effect",interval((u[:,:,1]-u[:,:,0]).mean((1,2))))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--reduce",type=Path)
    p.add_argument("--detail",action="store_true")
    args=p.parse_args()
    if args.reduce:
        write(ARCHIVE,gather(args.reduce))
    with np.load(ARCHIVE,allow_pickle=False) as result:
        show(result,args.detail)
