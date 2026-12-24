"""Which pairs of grades can any joint tree-average forecast select?
Exact polygon calculations on the fitted floating centers expressed as rationals.
"""
from fractions import Fraction as Q
from early import *

def orient(o,a,b):
    return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])

def hull(points):
    def seq(w):
        h=[]
        for u in w:
            while len(h)>=2 and orient(h[-2],h[-1],u)<=0:h.pop()
            h.append(u)
        return h[:-1]
    q=sorted(set(map(tuple,points)))
    return seq(q)+seq(q[::-1])

def dot(a,b):return a[0]*b[0]+a[1]*b[1]
def cut(poly,a,b):
    # Retain x with a.x <= b. Keep the endpoints of any tied faces.
    out=[]
    for x,y in zip(poly,poly[1:]+poly[:1]):
        u=dot(x,a)-b
        v=dot(y,a)-b
        if u<=0:out.append(x)
        if u*v<0:
            out.append(tuple((r*v-s*u)/(v-u) for r,s in zip(x,y)))
    return out

def region(poly,c,i):
    h=c[i]
    for k in c:
        a=tuple(x-y for x,y in zip(k,h))
        poly=cut(poly,a,(dot(k,k)-dot(h,h))/2)
    return poly

def directions(poly,c,d):
    possible=[]
    for i in range(3):
        cell=region(poly,c,i)
        for j in range(3):
            other=region(cell,d,j)
            if other:
                # Optimization and test used float64 score comparisons.
                # Count ties in all directions here for the ideal inequality.
                possible.append((i,j))
    return possible

def task(z):
    label,fold,fit=z
    rule,split=pair(fit)
    groups=lambda x:[tuple(Q(float(y)) for y in row) for row in x]
    c,d=groups(split[1]),groups(split[2])
    p=hull(groups(fit))
    full=groups([[0,0],[F,0],[F,F],[0,F]])
    h=directions(p,c,d)
    f=directions(full,c,d)
    assert set(h)<=set(f)
    # At the cut, using the common boundary point means buying in the
    # entire lower band or abstaining in the entire upper band.
    edge=(Q(float(split[0])),)*2
    assert c[2]==edge==d[0]
    assert h==[(0,0),(1,0),(2,0),(2,1),(2,2)]
    assert all(all(z<=edge[0] for z in u) for u in c)
    assert all(all(z>=edge[0] for z in u) for u in d)
    assert len(set(c+d))==5
    def names(rows):return ' '.join(f'{i}{j}' for i,j in rows)
    return [label,fold,len(h),len(f),names(h),names(f)]

def main(path,dest,workers=5):
    x,y=data(path)
    jobs=[]
    for kind,d in [('orientation',x[:,5:6]),('shape',x[:,:5])]:
        u,ix=np.unique(d,axis=0,return_inverse=True)
        jobs.extend([(kind,len(jobs)+i,y[ix.ravel()!=i]) for i in range(len(u))])
    with ProcessPoolExecutor(max_workers=workers) as pool:
        rows=list(pool.map(task,jobs))
    dump(dest/'support.csv',['domain','j','hull','box','hull_pairs','box_pairs'],rows)
    print((dest/'support.csv').read_text())

if __name__=='__main__':
    main(Path(sys.argv[1]),Path(sys.argv[2]))
