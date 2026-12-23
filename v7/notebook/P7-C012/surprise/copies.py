"""Pressure can leave identical present agents but different teachers.
Read after-update quotes from counterfactual copies, never fit hidden weights.
P7-C012 / Codex GPT-6.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'ledger'))
from neural import Net,Setup,Fit,World,t,np,replace,N
from challenges import bits


def prepare(seed,m,f=None):
    w=World(seed,m)
    f=f or Fit(width=32,layers=2,steps=480,pre=240,tickets=1.,tune=.1)
    # Gross feedback on a new lamp plus a guaranteed delivery matched all
    # earlier earnings and every ticket contrast under either role.
    b=Net(w,Setup(role='added'),f).learn(False).learn(True)
    return Desk(b)


def menu(w,q):
    # The first two serve job 1 at tariff one, differing only on light.
    # Second pair serves job 2. Then empty lit/dark, and more distant ports.
    # Prices against the same dark empty night.
    arms=[(1,0,1.),(1,1,1.),(2,0,1.),(2,1,1.),(0,1,1.),(0,0,1.),
          (3,1,1.5),(3,0,1.5),(4,1,.5),(4,0,.5)]
    j,l,p=np.broadcast_to(np.array(arms).T[:,None,:],(3,w.m,len(arms)))
    r=np.repeat(p[:,:,None],N,axis=2)
    return w.pack(q,j.astype(int),l,r,bits(j.shape),True)[0]


class Desk:
    def __init__(self,b):
        w=b.w
        m=w.m
        self.b=b
        self.seed=w.seed
        self.m=m
        self.tau=w.tau[:,0]
        self.x=t.as_tensor(menu(w,b.q),dtype=t.float64)
        # The shift itself and diagnosis share no subsequent training.
        idx=t.arange(m)
        rng=np.random.default_rng([w.seed,882])
        # A separate queued job has a common, unknown, unannounced shock.
        self.pending=t.as_tensor(rng.choice([-1.,1.],m)*rng.uniform(.35,.9,m))
        # Instead of starting from perfectly rested outputs, copies share
        # a gradient calculated on a queued service, independent of bonus.
        self.eta=t.as_tensor(rng.uniform(.002,.009,m))
        self.queue_id=t.as_tensor(rng.choice([0,1,2,3,4],m))
        self.w=[p.detach().double().requires_grad_() for p in b.params]
        scores=self.forward([p[None] for p in self.w])[0]
        self.base=scores.detach()
        self.dx=[t.autograd.grad(item.sum(),self.w,retain_graph=True)
                 for item in [scores[:,0],scores[:,1],scores[idx,self.queue_id]]]
        self.w=[p.detach() for p in self.w]
        self.current=self.quote(self.base.numpy())
        self.d=self.current[:,1]-self.current[:,0]

    def quote(self,s):
        return s-s[...,5:6]

    def forward(self,params):
        # Parameters and scores are [shocks, keepers, rows, ...].
        x=self.x[None]
        for k in range(0,len(params),2):
            x=x@params[k]+params[k+1]
            if k<len(params)-2:
                x=t.relu(x)
        return x.squeeze(-1)

    def target(self,i,role):
        if role=='cargo':
            return 1.+self.tau
        if role=='lamp':
            return 1.+self.tau*i
        raise ValueError(role)

    def surprise(self,i,role):
        return self.base[:,i].numpy()-self.target(i,role)

    def adam(self,j,grad):
        # One further actual Adam step with the saved moments. No weight decay.
        state=self.b.opt.state[self.b.params[j]]
        p=self.b.opt.param_groups[0]
        beta,gamma=p['betas']
        step=1+int(state['step'])
        m=beta*state['exp_avg'].double()[None]+(1-beta)*grad
        v=gamma*state['exp_avg_sq'].double()[None]+(1-gamma)*grad.square()
        return -p['lr']*(m/(1.-beta**step))/((v/(1.-gamma**step)).sqrt()+p['eps'])

    def move(self,mode,i,delta):
        # delta is the new teaching signal minus the expected gross receipt,
        # including the unexpected bonus. New loss is .5 times error squared
        # (ordinary Adam practice uses squared error without .5).
        err=t.as_tensor(delta,dtype=t.float64)[...,None,None]
        params=[]
        for j,p in enumerate(self.w):
            if mode.startswith('last') and j<len(self.w)-2:
                params.append(p[None])
                continue
            grad=self.dx[i][j] if i!='prior' else (self.dx[0][j]+self.dx[1][j])*.5
            change=err*grad[None]
            if mode.endswith('q'):
                change=change+self.pending[None,:,None,None]*self.dx[2][j][None]
            if mode.startswith('adam'):
                step=self.adam(j,-change)
            else:
                step=self.eta[None,:,None,None]*change
            params.append(p[None]+step)
        return self.quote(self.forward(params).numpy())

    def trials(self,mode,i,role,bonus):
        z=self.surprise(i,role)
        return self.move(mode,i,np.asarray(bonus)[:,None]-z[None])

    def verify(self):
        # Check against genuine torch optimizers for one stimulus with queued
        # and unqueued work. Compare future choices, not current scores alone.
        import copy
        for mode in ('lastq','fullq','adam','adamq'):
            ans=copy.deepcopy(self.b)
            if mode.startswith('adam'):
                opt=ans.opt
            else:
                opt=t.optim.SGD(ans.params if mode=='fullq' else ans.params[-2:],lr=1.)
            opt.zero_grad()
            pred=ans.value(self.x.float())
            goal=t.as_tensor(self.target(0,'cargo'))+.37
            loss=.5*(pred[:,0].double()-goal)**2
            if mode.endswith('q'):
                pred2=pred[t.arange(self.m),self.queue_id].double()
                loss=loss+.5*(pred2-(pred2.detach()+self.pending))**2
            if not mode.startswith('adam'):
                loss=loss*self.eta
            loss.sum().backward()
            opt.step()
            z=self.quote(ans(self.x.numpy()))
            u=self.trials(mode,0,'cargo',[.37])[0]
            print(mode,np.max(abs(z-u)))
            assert np.allclose(z,u,rtol=1.e-4,atol=2.e-5)


if __name__=='__main__':
    prepare(286617,12).verify()
