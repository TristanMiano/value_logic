"""Ordinary training in full coordinates versus the observable quotient.
Tiny deterministic CPU calculation in float64. No estimates here.
"""
import torch
from silent_learn import S, np, coarse

def check():
    torch.set_num_threads(1)
    torch.set_default_dtype(torch.float64)
    g=np.random.default_rng(519719)
    x=g.normal(size=(128,5))
    x[:,4]=(x[:,0]>0.).astype(float)
    x[:,3]=x[:,4]
    x[:,1:3]=x[:,:1]*x[:,4:5]
    c=torch.as_tensor(coarse(x))
    xx=torch.as_tensor(x)
    def param(z):
        return torch.tensor(z,requires_grad=True)
    w=g.normal(scale=S,size=(5,16))
    mean=np.stack((w[0],(w[1]+w[2])/2,(w[3]+w[4])/2))
    a=g.normal(size=(16,1))/4
    p=[param(w),param(a)]
    q=[param(mean),param(a)]
    op=[torch.optim.Adam(r,lr=.01) for r in (p,q)]
    def compare(j):
        v=np.array([[0,.5,-.5,0,0],[0,0,0,.5,-.5]])
        assert abs(v@(p[0].detach().numpy()-w)).max()<1.e-12
        # Reconstruct original coordinates from the quotient and one
        # row per intervention. Test beyond the ordinary input subspace.
        r=g.normal(size=(111,5))
        novel=np.array([[0.,.5,.5,0.,1.],[0.,0.,.4,1.,1.]])
        xhat=coarse(novel)@q[0].detach().numpy()
        zhat=novel@p[0].detach().numpy()
        u,v=-(zhat[1]-xhat[1])/.4,-(zhat[0]-xhat[0])
        expected=(coarse(r)@q[0].detach().numpy()+(r[:,1]-r[:,2])[:,None]*u+
                  (r[:,3]-r[:,4])[:,None]*v)
        assert abs(r@p[0].detach().numpy()-expected).max()<1.e-9
    for j in range(200):
        out=[]
        for i,((u,v),data,opt) in enumerate(zip((p,q),(xx,c),op)):
            y=torch.tanh(data@u)@v
            out.append(y.detach())
            loss=((y[:,0]-xx[:,0]-.4*xx[:,4])**2).mean()
            opt.zero_grad(set_to_none=True)
            loss.backward()
            if i==1:u.grad[1:]*=.5
            opt.step()
        assert (out[0]-out[1]).abs().max().item()<1.e-10
        compare(j)
    print('ordinary bids, fixed contrasts and perturbed reconstruction agree in float64')

if __name__=='__main__':
    check()
