"""Snow RTE and TEMP verification replay. Codex (GPT-6), P5-C002."""
import hashlib
import os
from pathlib import Path
import sys
from urllib.request import urlopen
for name in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[name] = "1"
import numpy as np

SOURCE="https://raw.githubusercontent.com/pmaglione/crowd-datasets/3efbceb525a13685355fd3d306b7ce1453302eb9/"
FILES={
    "RTE/workerResponses.txt":"72335cd2ca925de2eaef122980f20e947dcc93edf4bcc9228192d8f808bf58e1",
    "RTE/groundTruth.txt":"b787fd5507c465c6d08636cc04e8c6a468cf682298b550f90c3993fa2b6558ff",
    "TEMP/temp.standardized.tsv":"7f74de9f36a0d3dfdc1f51e6433526abfc788c616d0c2d04a96206780ac74860"
}


def records(root,name):
    p=root/name.split("/")[-1]
    if not p.exists():
        data=urlopen(SOURCE+name,timeout=40).read()
        assert hashlib.sha256(data).hexdigest()==FILES[name]
        p.write_bytes(data)
    raw=p.read_bytes()
    assert hashlib.sha256(raw).hexdigest()==FILES[name]
    return [line.split("\t") for line in raw.decode().splitlines()]


def load(root,corpus):
    if corpus=="RTE":
        votes=records(root,"RTE/workerResponses.txt")
        gold=dict(records(root,"RTE/groundTruth.txt"))
        plus,minus="1","0"
    else:
        table=records(root,"TEMP/temp.standardized.tsv")[1:]
        votes=[r[1:4] for r in table]
        gold={r[2]:r[4] for r in table}
        assert all(gold[r[2]]==r[4] for r in table)
        plus,minus="2","1"
    people={v:k for k,v in enumerate(sorted(set(r[0] for r in votes)))}
    items={v:k for k,v in enumerate(sorted(gold))}
    code={plus:1.,minus:-1.}
    y=np.array([code[gold[item]] for item in items])
    x=np.zeros((len(items),len(people)))
    for w,i,label in votes:
        assert x[items[i],people[w]]==0
        x[items[i],people[w]]=code[label]
    assert ((x!=0).sum(1)==10).all()
    return x,y


def readers(x):
    s=np.full(x.shape[1],.6)
    k=np.abs(x).sum(0)
    for _ in range(40):
        z=np.tanh(x@np.arctanh(s))
        s=(z@x)/(k+2)
    return {"coin":np.tanh(x@np.arctanh(s)),"vote":x.mean(1)*x.shape[1]/10}


def panels(n):
    rng=np.random.default_rng([596,n])
    return np.array([rng.choice(n,12,replace=False) for _ in range(4096)])


def update(z,outcome,d):
    if d==1:
        return np.ones_like(z)
    return (d+outcome*z)/(1+d*outcome*z)


def evaluate(z,y,p,d):
    """Return gains in actual earnings over blind bids or the prior bid."""
    a=z[p]
    v=a*a
    b=y[p]
    m=p.shape[1]
    def other(x):
        return ((x.sum()-x[p].sum(1))/(len(x)-m))[:,None]
    future,skill=other(z*z),other(z*y)
    current=np.zeros_like(a)
    extra=np.zeros_like(a)
    for sign,prob in [(1,(1+d)/2),(-1,(1-d)/2)]:
        if prob==0:
            continue
        r=update(a,sign*b,d)
        current+=prob*(sign*b-d*a)**2/8
        extra+=prob*(2*sign*(r-d)*skill-(r*r-d*d)*future)/8
    forecast_now=(1-d*d*v)/8
    forecast_later=(future*v*(1-d*d)**2/(1-d*d*v)/8 if d<1 else np.zeros_like(v))
    base_now=d*d*(2*a*b-v).sum(1)/8
    base_later=d*d*(2*skill-future).ravel()/8
    assert np.max(np.abs(current-(1-d*d*(2*a*b-v))/8))<1e-10
    # Directly integrate the decision returns on an independent subset.
    for j in (0,101,4095):
        out=np.ones(len(z),bool)
        out[p[j]]=False
        for l in range(m):
            actual=0.
            for sign,prob in [(1,(1+d)/2),(-1,(1-d)/2)]:
                q=update(a[j,l],sign*b[j,l],d)
                true=(1+sign*y[out])/2
                def profit(k):
                    t=(1+k*z[out])/2
                    return np.mean(t*true-t*t/2)
                actual+=prob*(profit(q)-profit(d))
            assert abs(extra[j,l]-actual)<1e-10
    return current,extra,forecast_now,forecast_later,base_now,base_later


def run(z,y,p,d):
    now,fut,pred,rate,base1,base2=evaluate(z,y,p,d)
    l=np.argmin(abs(z[p]),axis=1)
    h=np.argmax(abs(z[p]),axis=1)
    def take(mat,choice):
        return mat.mean(1) if choice is None else mat[np.arange(len(mat)),choice]
    print("d",d,"base 12,16",round(base1.mean(),7),round(16*base2.mean(),7))
    choices=[l,h,None,np.argmax(pred+16*rate,axis=1)]
    for i,choice in enumerate(choices):
        def mean(mat):
            return take(mat,choice).mean()
        print(("low","high","random","model")[i],
              np.round([mean(abs(z[p])),mean((np.sign(z[p])*y[p]+1)/2),
                        mean(now),mean(fut),mean(now+16*fut),mean(pred+16*rate),
                        (base1+16*base2).mean()+mean(now+16*fut)],6))
    for k in [0,16]:
        val=now+k*fut
        dif=take(val,h)-take(val,l)
        print("high-low",k,"mean,se",np.round([dif.mean(),dif.std(ddof=1)/np.sqrt(len(dif))],7))
    print("model chooses high",np.mean(choices[-1]==h))
    expected=take(pred+16*rate,choices[-1])
    achieved=take(now+16*fut,choices[-1])
    print("at fee .60 fraction bought and net",np.mean(expected>.6),
          np.mean((achieved-.6)*(expected>.6)))


def main(path):
    root=Path(path)
    root.mkdir(exist_ok=True)
    for name in ["RTE","TEMP"]:
        x,y=load(root,name)
        p=panels(len(y))
        for method,z in readers(x).items():
            print(name,x.shape,method,"acc., gain known key",
                  ((np.sign(z)*y+1)/2).mean(),(2*z*y-z*z).mean()/8)
            print("mean abs, acc, current gain, per later, total gain, expected, overall to blind")
            for d in [.8,1.,0.]:
                run(z,y,p,d)


if __name__=="__main__":
    main(sys.argv[1])
