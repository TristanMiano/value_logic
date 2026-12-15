"""Independent truth and contrast reconstruction for the closed-join trial."""
import csv,sys,statistics
from math import sqrt
from scipy.stats import t
from scale_run import np, pressure, twins, Device
from scale_fit import instr

def run(path):
    with open(path) as f:
        data=list(csv.DictReader(f))
    d={(int(r['seed']),r['name']):r for r in data}
    assert len(data)==len(d)==576
    seeds=range(216501,216565)
    money=[]
    bad=[]
    terms=[]
    for seed in seeds:
        for z,bit,margin in (twins(seed,5,n=384),pressure(seed)):
            odds=np.exp(z.sum(1))
            p=odds/(1.+odds.sum(1,keepdims=True))
            target=p[:,0]>p[:,1]
            assert np.array_equal(target,bit)
            assert np.max(abs(abs(p[:,1]-p[:,0])-margin))<1.e-12
            q=(odds*np.array([1.75/3,.25/3])).sum(1)
            assert np.array_equal((q>1/3)&(q<3),target)
            m=Device([],"raw",seed)
            assert np.max(abs(m.internal(instr(z[:,0],seed))-z[:,0]))<1.e-11
            a=m.internal(m.history(z))
            f=np.exp(a)
            law=f/(1.+f.sum(1,keepdims=True))
            total=(abs(law-p).sum(1)+abs(law.sum(1)-p.sum(1)))/2
            if len(money)==len(bad):
                money.append(margin.mean())
                key="five_tv"
            else:
                bad.append(np.mean(((a[:,0]>a[:,1])!=target)))
                terms.append(np.mean(((a[:,0]>a[:,1])!=target)*margin))
                key="skew_tv"
            assert abs(float(d[seed,"raw"][key])-total.mean())<1.e-10
    print("mean cost of a coin flip",statistics.mean(money)/2)
    print("skew raw decoded argmax, errors and regret",statistics.mean(bad),statistics.mean(terms))
    for field,arm in [("five","pairs"),("five","swap"),("tv","pairs"),
                      ("tv","swap"),("five","both"),("skew","raw")]:
        z=[float(d[i,arm][field])-float(d[i,"group"][field]) for i in seeds]
        mu=statistics.mean(z)
        sd=statistics.stdev(z)
        h=t.isf(.05/12,len(z)-1)*sd/sqrt(len(z))
        print(field,arm,mu,sd,mu-h,mu+h,sum(diff>0 for diff in z))

if __name__=="__main__":
    run(sys.argv[1])
