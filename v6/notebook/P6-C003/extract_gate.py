"""From a learned weight file to a standalone integer certificate candidate."""
from finite_gate import *
from certify import Q, Exact, verify
import json


def ints(data):
    if data.ndim:
        return [ints(x) for x in data]
    p,r=float(data).as_integer_ratio()
    assert Q%r==0
    return p*(Q//r)


def record(w,k,opposed=True,heads=2,prefix=(0,1)):
    return {'scale':Q,'grid':k,'customers':heads,'opposed':opposed,'prefix':list(prefix),
            'coefficients':{key:ints(value) for key,value in w.items()}}


def cross():
    from certain import torch, Customers
    torch.manual_seed(334)
    w={k:v.double().numpy() for k,v in Customers().state_dict().items()}
    r=np.random.default_rng(94753)
    for k in CODES:
        a,b=Digital(w,k),Exact(record(w,k)['coefficients'],k)
        for j in range(80):
            h=tuple(r.integers(-k,k+1,16).tolist())
            assert a.move(h,j%10)==b.turn(h,j%10)
            for m in [0,1]:
                approximate=a.logits(h)[:,m]
                exact=np.array([v/(16*Q*Q) for v in b.read(h,m)])
                assert np.allclose(exact,approximate,atol=1e-12,rtol=0)
    print('240 independent cell and reader checks passed.')


def export(path,k,opposed,heads,out):
    obj=record(weights(path),k,opposed,heads)
    obj['source']=path.parent.name+'/'+path.name
    r=verify(obj)
    print('exact',r)
    if not r[0]:
        raise ValueError(r)
    Path(out).write_text(json.dumps(obj,sort_keys=True,separators=(',',':'))+'\n',encoding='ascii')


if __name__=='__main__':
    if len(sys.argv)==1:
        cross()
    else:
        export(Path(sys.argv[1]),int(sys.argv[2]),bool(int(sys.argv[3])),int(sys.argv[4]),sys.argv[5])
