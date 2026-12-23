"""Joint law of prices and a relevant condition, two exact methods. Codex (GPT-6)."""
from collections import defaultdict
from itertools import product, combinations
from pathlib import Path
import sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"ring"))
from first import dump, error_band

ROWS={"linked":("123","245","345"), "control":("123","245","246")}
MENU=np.array(list(product(range(-3,4),repeat=3)))
L=MENU.shape[0]

def law(rows,active=.5,like=.5,files=6):
    states=np.array(list(product(range(2),repeat=files)))
    signs=np.array(list(product([-1,1],repeat=sum(map(len,rows)))))
    bits=states[:,0]
    p=np.prod(np.where(states,active,1-active),axis=1)
    q=np.prod(np.where(signs>0,like,1-like),axis=1)
    z=np.zeros((len(p),len(q)),np.int32)
    j=0
    for ids in rows:
        k=len(ids)
        totals=states[:,[int(t)-1 for t in ids]]@signs[:,j:j+k].T
        z=7*z+(totals+3)
        j+=k
    return np.bincount((2*z+bits[:,None]).ravel(),weights=(p[:,None]*q).ravel(),
                       minlength=2*L).reshape(-1,2)

def polynomial(rows,active=.5,like=.5,files=6):
    # Convolve each file's vector of impacts (including the effect on the target).
    state={(0,0,0,0):1.}
    for i in range(1,files+1):
        effects=defaultdict(float)
        effects[(0,0,0,0)]+=1-active
        for action in product(*[(-1,1) if str(i) in line else (0,) for line in rows]):
            effects[action+(int(i==1),)]+=active*like**action.count(1)*(1-like)**action.count(-1)
        new=defaultdict(float)
        for a,p in state.items():
            for b,q in effects.items():
                new[tuple(x+y for x,y in zip(a,b))]+=p*q
        state=new
    return np.array([[state[tuple(m)+(i,)] for i in (0,1)] for m in MENU])

def compress(joint,x):
    _,key=np.unique(x,axis=0,return_inverse=True)
    return np.stack([np.bincount(key.ravel(),weights=v) for v in joint.T],axis=1)

def draw(g,joint,n,role):
    encoded=g.choice(2*L,size=n,p=joint.ravel())
    trial_action=2*g.integers(0,2,n)-1
    pay=trial_action==role*(2*(encoded%2)-1)
    preferred=trial_action*np.where(pay,1,-1)
    return encoded//2,preferred

def accuracy(y,joint):
    return joint[:,0].sum()+np.asarray(y,dtype=float)@(joint[:,1]-joint[:,0])

def audit(path):
    results=[]
    for a,b in ((.5,.5),(.8,.85)):
        pairs=[]
        for label,rows in ROWS.items():
            j=law(rows,a,b)
            assert np.allclose(j,polynomial(rows,a,b),rtol=0,atol=1e-13)
            assert abs(j.sum()-1)<1e-12
            pairs.append([compress(j,MENU[:,ix]) for ix in combinations(range(3),2)])
            for key,m in [('all',MENU),('single',MENU[:,0:1]),('sign',np.sign(MENU)),
                          ('12',MENU[:,[0,1]]),('13',MENU[:,[0,2]]),('23',MENU[:,[1,2]])]:
                c=compress(j,m)
                results.append([label,a,b,key,c.max(axis=1).sum()])
            results.append([label,a,b,'sum parity',accuracy(MENU.sum(axis=1)%2,j)])
        for u,v in zip(*pairs):
            assert np.allclose(u,v,atol=1e-13,rtol=0)
    dump(path/'laws.csv',['layout','active','positive','reader','accuracy'],results)

if __name__=='__main__':
    dst=Path(sys.argv[1])
    dst.mkdir(exist_ok=True,parents=True)
    audit(dst)
    print((dst/'laws.csv').read_text())
