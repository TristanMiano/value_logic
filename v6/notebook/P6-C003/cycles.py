"""Check additive-command realizations, file counts and geometric inequalities."""
from itertools import permutations,product
import numpy as np


def build(f,r,smooth):
    n=len(f)
    same=np.array_equal(f,r)
    pi=r[f.argsort()]
    labels=[]
    pos=np.zeros(n,dtype=int)
    active=np.zeros(n,dtype=int)
    for x in range(n):
        if x in labels:
            continue
        moved=pi[x]!=x or (smooth and not same)
        y=x
        while True:
            pos[y]=len(labels)
            labels.append(y)
            active[y]=moved
            y=pi[y]
            if y==x:
                break
        if moved:
            labels.append(x)
    label=np.array(labels)
    m=len(label)
    first=pos[f[label]]
    second=first+active[f[label]]
    assert np.array_equal(label[first],f[label])
    assert np.array_equal(label[second],r[label])
    assert set(np.r_[first,second])==set(range(m))
    i=np.arange(m)
    if smooth:
        eta=5.
        Z=(i[:,None]-i+.5)*eta
        H=np.tanh(Z)
        pre=Z[first]
        delta=float(not same)*eta
        phi=np.tanh
    else:
        H=(i[:,None]>=i).astype(float)
        pre=np.where(H[first]>0,2.,np.where(H[second]>0,-.5,-2.))
        delta=1.
        phi=lambda a: (a>0).astype(float)
    W=np.linalg.solve(H,pre)
    a,b=phi(H@W),phi(H@W+delta)
    assert np.allclose(H[first],a,rtol=0,atol=1e-10)
    assert np.allclose(H[second],b,rtol=0,atol=1e-10)
    if not smooth:
        assert np.array_equal((a[pos][f.argsort()]!=b[pos][r.argsort()]).any(1),
                              (first[pos][f.argsort()]!=second[pos][r.argsort()]))
    assert np.sum(first[pos][f.argsort()]!=second[pos][r.argsort()])==m-n
    # Two ways to average absolute coordinate differences.
    X,Y=a[pos],b[pos]
    same_input=np.abs(X-Y).sum()
    same_meaning=np.abs(X[f.argsort()]-Y[r.argsort()]).sum()
    assert same_meaning>=same_input-1e-9
    assert abs(same_input-np.abs((Y-X).sum(0)).sum())<1e-9
    return m


if __name__=='__main__':
    count=0
    for n in range(1,5):
        for a,b in product(permutations(range(n)),repeat=2):
            m=[build(np.asarray(a),np.asarray(b),kind) for kind in [False,True]]
            assert n<=m[0]<=m[1]<=2*n
            count+=2
    r=np.random.default_rng(241)
    for n in range(5,26):
        for _ in range(20):
            f,g=r.permutation(n),r.permutation(n)
            for kind in [False,True]:
                build(f,g,kind)
                count+=1
    print(count,'additive layers')
    print("F and R on dominant customers",build(np.array([1,0,2,3]),np.array([0,1,3,2]),True))

def gated():
    # Two identical copies per signed amount in the reset-before convention.
    # A different construction below handles PyTorch's reset-after convention.
    v=np.array([[.25,0],[-.25,0],[0,.25],[0,-.25]])
    r=np.array([[.75,.25],[.25,.75]])
    w=np.linalg.solve(r,4*np.arctanh(np.array([.25,-5/12])))
    for j,index in enumerate([[1,0,2,3],[0,1,3,2]]):
        a=np.array([j==0,j==1],dtype=int)
        candidate=np.tanh(v*(r[a]@w))
        assert np.allclose(.25*v+.75*candidate,v[index])
    print('Four reset-before gated files checked.')


if __name__=='__main__':
    gated()

def after(f,r):
    import torch
    n=len(f)
    h=.25*np.eye(n)
    a,b=[np.arctanh((h[y]-.25*h)/.75) for y in (f,r)]
    ratio=(3+b)/(2+a)
    assert (ratio>1).all() and (ratio<4).all()
    ru=(4/ratio-1)/3
    x=(2+a)/ru
    cell=torch.nn.GRUCell(2,n,bias=True,dtype=torch.float64)
    with torch.no_grad():
        for p in cell.parameters():
            p.zero_()
        cell.bias_ih[n:2*n].fill_(-np.log(3))
        cell.weight_ih[:n,1].fill_(np.log(4))
        cell.weight_ih[2*n:,0].fill_(-2.)
        cell.weight_ih[2*n:,1].fill_(-3.)
        cell.weight_hh[:n].copy_(torch.tensor(4*np.log(ru/(1-ru)).T))
        cell.weight_hh[2*n:].copy_(torch.tensor(4*x.T))
        for i,y in enumerate((f,r)):
            input=torch.eye(2,dtype=torch.float64)[i].expand(n,2)
            z=cell(input,torch.tensor(h)).numpy()
            assert np.allclose(z,h[y],rtol=0.,atol=3e-15)


if __name__=='__main__':
    for n in range(1,5):
        for f,r in product(product(range(n),repeat=n),repeat=2):
            if n<=3:
                after(list(f),list(r))
        if n==4:
            for f,r in product(permutations(range(n)),repeat=2):
                after(list(f),list(r))
    print('Reset-after checked on 1,322 pairs.')
