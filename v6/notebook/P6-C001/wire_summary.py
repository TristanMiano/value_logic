"""Matched comparisons, exact conditional tests and conservative simultaneous bounds."""
from scipy.stats import binomtest
import csv,sys
from wire import TEST,np

def interval(k,total,level=.95):
    h=binomtest(k,total).proportion_ci(level,method="exact")
    return np.array([h.low,h.high])

def summarize(path):
    with open(path) as f:
        raw=list(csv.DictReader(f))
    assert len(raw)==448
    def select(name,code="nine"):
        rows=[r for r in raw if r["arm"]==name and r["code"]==code]
        assert [int(r["seed"]) for r in rows]==list(range(196401,196465))
        a=np.array([[float(r[k+"_margin"]) for k in ("input","and","second")] for r in rows])
        ops=np.array([int(r["operations"]) for r in rows],bool)
        both=np.array([int(r["all_checks"]) for r in rows],bool)
        assert ((a[:,1:].min(1)>0)==ops).all() and ((a.min(1)>0)==both).all()
        print(name,code,(a>0).sum(0),ops.sum(),both.sum(),
              "range",a.min(1).min(),a.min(1).max())
        return ops,both
    jobs={tag:select(tag) for tag in TEST}
    mid,_=select("buy_edge","middle")
    x,b=jobs["buy_edge"]
    print("segments",sum(int(r["pieces"]) for r in raw))
    print("primary",b.sum(),interval(b.sum(),64,1-.05/4),
          min(1.,4*binomtest(b.sum(),64).pvalue))
    for name,a,c in (("change code",x,mid),("exposure",b,jobs["buy_center"][1]),
                     ("ordinary",b,jobs["buy_plain"][1])):
        rise=int((a&~c).sum())
        fall=int((~a&c).sum())
        lo,hi=interval(rise,64,1-.05/8)
        l,h=interval(fall,64,1-.05/8)
        p=binomtest(rise,rise+fall).pvalue if rise+fall else 1.
        print(name,rise,fall,(rise-fall)/64,(lo-h,hi-l),min(1.,4*p))
    print("pointwise",interval(b.sum(),64))

if __name__=="__main__":
    summarize(sys.argv[1])
