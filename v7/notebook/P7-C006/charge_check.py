"""Independent LP and finite-decision checks of propositions 16 to 20."""
from scipy.optimize import linprog
from itertools import product
from charges import closed, price_errors, linear, loss, norm, np


def program(u):
    # Enumerate the intersections by tracking order changes as one
    # traverses each edge of the normalized hexagon in three coordinates.
    poly=[[1.,0,-1],[1.,-1.,0],[0,-1.,1.],[-1.,0,1.],[-1.,1.,0],[0,1.,-1]]
    pts=list(poly)
    for x,y in zip(np.array(poly),np.roll(poly,1,axis=0)):
        for i,j in product(range(3),repeat=2):
            a=(u[i]-u[j])@x
            b=(u[i]-u[j])@y
            if a*b<0:
                pts.append(x+a/(a-b)*(y-x))
    d=np.array(pts)
    f=np.sort(d@u.T,axis=1)[:,1]
    # score·d + t >= f.
    result=linprog([0,0,0,1],np.column_stack((-d,-np.ones(len(d)))),-f,
                   bounds=[(None,None)]*3+[(0.,None)],method='highs')
    assert result.success
    # The dual is a circulation.
    dual=-result.ineqlin.marginals
    assert np.max(abs(dual@d))<1.e-7
    assert abs(dual@f-result.fun)<1.e-7
    return result.fun


def classify(u,rng,n=257):
    d=rng.normal(size=(n,3))
    d-=d.mean(-1,keepdims=True)
    m=np.sign(d@u.T)
    maj=np.sign(m.sum(1))
    assert np.all(m!=0.)
    best=(m!=maj[:,None]).mean(0).min()
    # Sweep every distinct split of a random collection. Use both orientations.
    theta=np.arctan2(d[:,1],d[:,0])
    split=np.sort(theta%np.pi)
    rot=((np.r_[split[-1]-np.pi,split[:-1]]+split)/2)
    agree=(np.sign(np.sin(theta[:,None]-rot))==maj[:,None]).mean(0)
    assert abs(min(agree.min(),1-agree.max())-best)<1.e-10


def main():
    g=np.random.default_rng(84101)
    r=g.normal(size=(200,3,3))
    r[1,0]=.5*(r[1,1]+r[1,2])
    r[2,1]=r[2,2]
    r[3]=0.
    r[4,1]=2.*r[4,0]
    a,_,d,valid=closed(r)
    cmp=np.array([program(u) for u in r])
    assert abs(a-cmp).max()<1.e-7
    assert abs(price_errors(r)[0]-cmp).max()<1.e-7
    assert abs(d.sum(-2)).max()<1.e-9
    assert abs(norm(d).sum(-1)[valid]-1).max()<1.e-10
    assert abs(np.median(d@(r[:,:,:2]-r[:,:,2:3]).swapaxes(-1,-2),-1).sum(-1)-a).max()<1.e-8
    for u in r[5:]:
        classify(u,g)
    # Distinct payment calibration with a known analytic pivot.
    x,y,z=g.uniform(.02,.98,size=(3,500))
    u=np.zeros((len(x),3,3))
    u[:,0,1]=x
    u[:,0,2]=1.
    u[:,1,0]=y
    u[:,1,2]=1.
    u[:,2,0]=1.
    u[:,2,1]=z
    median=x+z<1.
    assert np.array_equal(linear(u).min(-1)<1.e-9,median)
    # Any best linear predictor in the safe case is the middle voter.
    assert abs(linear(u)[median,1]).max()<1.e-8
    old=u.copy()
    u[median,0]*=(1-y[median]+(x+y-x*y)[median]/(1-x-z)[median])[:,None]*2
    u[median,2]*=((x+y-x*y)[median]/(1-x-z)[median])[:,None]*2
    assert abs(closed(u)[0][median]).max()<1.e-10
    print('largest LP gap',abs(a-cmp).max(),'195 finite sweeps, 500 controlled panels')


if __name__=='__main__':
    main()
