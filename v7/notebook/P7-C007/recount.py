"""NumPy reconstruction of the school, U-centered CKA and most distant transfers."""
import argparse
from pathlib import Path
import numpy as np

L=256
TEST=2048


def xys(root,n,i,pile):
    with np.load(root/'boards'/str(n)/f'{i:04d}'/(pile+'.npz')) as z:
        x = z['f'][:,:, -41:].astype('f8')
        v = z['v'][:,:,:,8:].astype('f8')
    r = [v[:,:,j] for j in (0,3,4,1,2,8,9,10)]
    var = sum(abs(v[:,:,j+1]-v[:,:,j]) for j in range(8,23))
    y = np.concatenate(r+[v[:,:,9]-v[:,:,8],var],axis=2)
    return x,y[:,0]-y[:,1]


def rep(root,n,i,width,role,style,topic,step,sign,x):
    act = dict(mild=(.7,4),straight=(1,4),clear=(.85,8),usual=(0,4))
    slope,height = act[style]
    if topic!='turn':
        height=0
    path = root/'boards'/str(n)/f'{i:04d}'/f'{width}_{role}.npz'
    with np.load(path) as z:
        k = z['forms'].tolist().index(style)*len(z['items'])+z['items'].tolist().index(topic)
        x = (x-z['avg'])/z['sd']
        t = np.concatenate([x,sign*height*np.ones_like(x[:,:,:1])],axis=-1)
        layers = []
        for j in range(3):
            t = t@z[f'p{step}_{j}'][k] + z[f'p{step}_{j+4}'][k]
            t = np.maximum(t,slope*t)/np.sqrt(1+slope*slope)
            layers.append(t)
    return k,layers


def u(x):
    m=x@x.T
    n=len(x)
    np.fill_diagonal(m,0)
    row=m.sum(0)/(n-2)
    m -= row[:,None]+row[None,:]-row.sum()/(n-1)
    np.fill_diagonal(m,0)
    np.testing.assert_allclose(m.sum(0),0,atol=1.e-6)
    return m/np.linalg.norm(m)


def signs(x,y,fit,sample):
    z=x[:,0]-x[:,1]
    d=z[fit]
    a=np.sum(d*d)*.15/d.shape[-1]
    u,s,t=np.linalg.svd(d,full_matrices=False)
    return np.sign(z[sample]@t.T@np.diag(s/(s*s+a))@u.T@y[fit])


def evaluate(a,b,y):
    same=.5+.5*a*b
    m=abs(y).sum(0)
    gain=.5*((a+b)*y).sum(0)/np.where(m==0,1,m)
    assert np.all(gain[m==0]==0)
    return same.mean(),gain


def means(gain):
    block = (0,8,24,40,48,56,64,72,80)
    return [gain[x:y].mean() for x,y in zip(block,block[1:])]


def replay(src,dest,n,i,w,style,topic,s,layer):
    base = dest/'boards'/str(n)/f'{i:04d}'
    zones = [xys(src,m,i,pile) for m,pile in [(n,'study'),(n,'deeper'),(20,'study')]]
    x,y = (np.concatenate(group) for group in zip(*zones))
    k = None
    act = []
    for name in ('a','b'):
        k,h = rep(dest,n,i,w,name,style,topic,2048,s,x)
        act.append(h[layer])
    cut = len(zones[0][1])
    home = slice(TEST,cut)
    last = cut+len(zones[1][1])
    other = slice(last+TEST,len(x))
    slot = (0 if s==1 else 3)+layer
    tag = f'g2048_'
    errors = []
    def check(a,b,limit):
        errors.append(float(np.max(np.abs(a-b))))
        np.testing.assert_allclose(a,b,atol=limit,rtol=0)
    with np.load(base/f'read_{w}_b.npz') as z:
        for name in ('board','move'):
            a,b = [u(h[home,0] if name=='board' else h[home,0]-h[home,1]) for h in act]
            check(np.sum(a*b),z[tag+name][slot,k],.00005)
        def port(train,test):
            a,b = [signs(h,y,train,test) for h in act]
            return evaluate(a,b,y[test])
        same,gain = port(slice(L),home)
        check(same,z[tag+'decisions'][slot,k],.0002)
        check(gain,z[tag+'gain'][slot,k],.01)
        if layer==2:
            for lab,test,train in [('home',slice(cut,last),slice(L)),
                                   ('far',other,slice(L)),('adapt',other,slice(last,last+L))]:
                same,gain = port(train,test)
                check(means(gain),z['q_'+lab][int(s<0),k],.0015)
    print(n,i,w,style,topic,s,layer,tuple(round(e,7) for e in errors))


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('src',type=Path)
    p.add_argument('dest',type=Path)
    p.add_argument('--pilot',action='store_true')
    a=p.parse_args()
    idx=0 if a.pilot else 137
    method='mild' if a.pilot else 'clear'
    replay(a.src,a.dest,12,idx,32,method,'turn',1,2)
    replay(a.src,a.dest,16,idx,32,'usual','dual',-1,0)
    replay(a.src,a.dest,16,idx,32,'straight','win',1,1)
    if not a.pilot:
        replay(a.src,a.dest,12,102,64,method,'count',-1,2)
        replay(a.src,a.dest,16,169,64,method,'turn',-1,2)
