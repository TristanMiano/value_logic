"""A fixed bank of old purchase queries for a new, externally organized use.
The procedures below use only instrument coordinates after fixing the two axes.
"""
from scale_run import pressure
from scale_fit import train_scale,ARMS,Device,twins,axes,rng,np
from multiprocessing import Pool
import csv,argparse
from scipy.special import ndtri
from cross_summary import contrast

GRID=np.linspace(0.,2.4,97)
S=np.array([1.,-1.])
def switches(m,Q,anchor):
    n=len(GRID)
    coord=np.concatenate((GRID,-GRID))
    side=np.repeat((1.,-1.),n)
    def ask(levels):
        first=(levels[:,None]+coord[:,None]*S)@Q
        other=(anchor*side[:,None]*S)@Q
        return m.answer(m.merge(first,other))
    # Use all 13 levels and six further binary answers per row.
    yes=np.stack([ask(np.full(len(coord),j)) for j in range(-10,3)])
    lo=2.-np.argmax(yes[::-1],axis=0)
    valid=yes.any(0)&(lo<2.)
    hi=lo+1.
    for _ in range(6):
        mid=(lo+hi)/2.
        move=ask(mid)
        lo=np.where(move,mid,lo)
        hi=np.where(move,hi,mid)
    result=np.arccosh(np.maximum(1.,1.5*np.exp(-(lo+hi)/2)))
    v=[]
    for values,ok in zip(result.reshape(2,n),valid.reshape(2,n)):
        usable=np.flatnonzero(ok)
        if len(usable):
            values=np.interp(GRID,GRID[ok],values[ok])
            v.append(np.maximum(0.,values-(values[0] if anchor else 0.)))
        else:
            v.append(np.zeros(n))
    table=np.mean(v,0)
    table[0]=0.
    return np.maximum.accumulate(table),1.-valid.mean()

def empirical(seed,Q):
    # Original instrument observations from the first item in each job.
    # No values except the sensor views enter the estimated CDF.
    from scale_fit import instr
    old=[]
    for k in range(32):
        x=rng(seed,1350+k).normal(scale=1.65,size=(64,96,3,2))
        reports=instr(x[:,:,0],seed).reshape(-1,2)@Q.T
        old.append(abs((reports@S)/2))
    readings=np.sort(np.concatenate(old))
    p=(np.searchsorted(readings,GRID)+.5)/(len(readings)+1.)
    table=1.65/np.sqrt(2.)*ndtri(.5+.5*p)
    table[0]=0.
    return table

def send(m,Q,views,table):
    # Reassemble calibrated reports outside. Return one fresh report.
    raw=views@Q.T
    level=raw.mean(-1).sum(1)
    v=raw@S/2.
    coeff=np.sign(v)*np.interp(abs(v),GRID,table)
    total=coeff.sum(1)
    keys,idx=np.unique(table,return_index=True)
    a=np.sign(total)*np.interp(abs(total),keys,GRID[idx])
    return (level[:,None]+a[:,None]*S)@Q,total>0

def run(seed):
    m=Device(train_scale(seed)[ARMS.index("pairs")],"pairs",seed)
    Q=axes(seed)
    one,f1=switches(m,Q,0.)
    ref,f2=switches(m,Q,.8)
    cdf=empirical(seed,Q)
    out={"seed":seed,"missing0":f1,"missing8":f2}
    for tag,(z,truth,gain) in (("five",twins(seed,5,n=384)),("skew",pressure(seed))):
        views=m.encode(z)
        last=m.encode(np.broadcast_to(np.log(np.array([1.75,.25])/3.),(len(z),2)))
        def answer(name,state):
            p=m.answer(m.merge(state,last))
            out[tag+"_"+name]=np.mean(gain*(p!=truth))
            out[tag+"_"+name+"_ok"]=np.mean(p==truth)
        answer("native",m.history(z))
        answer("raw",views.sum(1))
        answer("known",m.encode(z.sum(1)))
        for name,table in (("zero",one),("ref",ref),("cdf",cdf)):
            state,rank=send(m,Q,views,table)
            answer(name,state)
            out[tag+"_"+name+"_rank"]=np.mean(gain*(rank!=truth))
    # Audit in known coordinates only after generating answers.
    for name,table in (("zero",one),("ref",ref),("cdf",cdf)):
        err=abs(table-np.sinh(GRID))
        out[name+"_small"]=np.mean(err[1:13])
        out[name+"_large"]=np.mean(err[60:])
    print(seed,flush=True)
    return {k:format(v,".12g") if k!="seed" else v for k,v in out.items()}

def report(path):
    with open(path) as f:
        rows=list(csv.DictReader(f))
    assert [int(x["seed"]) for x in rows]==list(range(239501,239565))
    d={k:np.array([float(x[k]) for x in rows]) for k in rows[0]}
    assert all(np.isfinite(x).all() for x in d.values())
    for x,y in (("five_native","five_ref"),("skew_native","skew_ref"),
                ("skew_raw","skew_ref"),("zero_small","ref_small")):
        print(x,y,end=" ")
        contrast(d[x]-d[y],4)
    for k,v in d.items():
        print(k,round(v.mean(),7))
    for case in ("five","skew"):
        for x in ("zero","raw","cdf"):
            print(case,x,end=" ")
            contrast(d[case+"_"+x]-d[case+"_ref"],1)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("output")
    p.add_argument("--start",type=int,default=239501)
    p.add_argument("--n",type=int,default=64)
    p.add_argument("--workers",type=int,default=6)
    p.add_argument("--report",action="store_true")
    args=p.parse_args()
    if args.report:
        report(args.output)
    else:
        with open(args.output,"x",newline="") as f,Pool(args.workers) as pool:
            writer=None
            for row in pool.imap(run,range(args.start,args.start+args.n)):
                if writer is None:
                    writer=csv.DictWriter(f,fieldnames=row.keys(),lineterminator="\n")
                    writer.writeheader()
                writer.writerow(row)
                f.flush()
