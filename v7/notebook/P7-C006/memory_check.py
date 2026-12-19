"""Independent autograd and quadrature checks of the update and scores. CPU."""
from memory import np, step, delta, rescale, forward, fit, linear
from memory_eval import held
import torch


def verify():
    torch.set_num_threads(1)
    r=np.random.default_rng(120)
    rot=np.linalg.qr(r.normal(size=(4,4)))[0]
    m=fit(r,16,600,rot)
    s=np.exp(r.uniform(-1,1,16))
    x,y,u,_,t=held(r,rot,128,6,40)
    for i in (0,7,12,23):
        def f(a,b,data):
            h=torch.relu(torch.from_numpy(data)@a.T)@b
            return h[0::2]-h[1::2]
        model=rescale(m,s)
        a,b=[torch.tensor(w,requires_grad=True) for w in model]
        loss=.5*((f(a,b,x[i])-torch.from_numpy(y[i]))**2).mean()
        ga,gb=torch.autograd.grad(loss,(a,b))
        diff=delta(x[i],y[i],model)
        alt=delta(x[i],y[i],m)
        assert np.max(np.abs(ga.detach().numpy()+diff[0]))<1e-11
        assert np.max(np.abs(gb.detach().numpy()+diff[1]))<1e-11
        eta=np.float64(.6)
        z=f(a-.6*ga,b-.6*gb,u[i]).detach().numpy()
        same=step(m,(alt[0]/s[:,None]**2,alt[1]*s**2),eta)
        assert np.max(np.abs(z-forward(u[i],same)[0]))<1e-10
        _,jvp=torch.autograd.functional.jvp(lambda l,v:f(l,v,u[i]),(a,b),(-ga,-gb))
        lin=f(a,b,u[i])+.6*jvp
        assert np.max(np.abs(lin.detach().numpy()-linear(u[i],model,diff,eta)))<1e-10
        fee=(np.arange(100000)+.5)/12500.-4.
        price=t[0,i]
        forecast=z.clip(-4,4)
        num=((price[:,None]-fee)*(z[:,None]>fee)).mean() - np.mean(.5*(price+2))
        # Price-independent reference below is expected payoff from a zero bid.
        ana=np.mean(price**2-(forecast-price)**2)/16
        assert abs(num-ana)<2.e-5
    print('Explicit updates, derivative predictions and priced decisions agree.')


if __name__=='__main__':verify()
