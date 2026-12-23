"""Keepers in randomly ordered markets with an occasionally valuable second use.

Codex GPT-6. All entries use real earnings feedback on selected acts only unless
specified otherwise. Each row is one independent keeper and not a port.
"""
from dataclasses import dataclass
import numpy as np


class Routes:
    """Value and availability are different. A route index is a physical service."""
    def __init__(self, seed, n, m, shape='spread', twin=False):
        self.m, self.n = m, n
        self.house = np.arange(m)
        rng = np.random.default_rng([seed, 7101])
        # One optional weak job. Opposed keepers on the same route value opposing work.
        y = np.ones((m,n))
        if n>1 and shape!='flat':
            assert n%2==0
            low = rng.uniform(.56,.96,(m,n//2))
            if shape=='spread':
                low[:,0] = rng.uniform(.13,.29,m)
            elif shape=='tails':
                low = rng.uniform(.13,.96,(m,n//2))
            elif shape!='core':
                raise ValueError(shape)
            y = np.concatenate((low,2-low),axis=1)
        perm = np.argsort(rng.random((m,n)),axis=1)
        self.earn = np.take_along_axis(2-y if twin else y,perm,axis=1)
        self.low = self.earn.argmin(1)
        self.high = self.earn.argmax(1)
        self.seed = seed

    def sweep(self, steps, salt, n_ports=None):
        # Permute the visits once per epoch. Pair all comparison arms.
        n_ports = self.n if n_ports is None else n_ports
        assert steps%n_ports==0
        rng = np.random.default_rng([self.seed,salt])
        return rng.random((self.m,steps//n_ports,n_ports)).argsort(2).reshape(self.m,steps).T

    def draw(self, steps, salt, size=1):
        return np.random.default_rng([self.seed,salt]).random((steps,self.m,size))


@dataclass
class History:
    """A private transcript. No prices or unchosen actions are needed for replay."""
    port: np.ndarray
    lit: np.ndarray
    success: np.ndarray
    revenue: np.ndarray


class Buyer:
    def __init__(self, world, eta=.35, cap=False, scale=1., d0=0., old=.2):
        self.world = world
        self.W = world.earn*old
        self.D = np.full(world.m, d0, dtype=float)
        self.lr = eta
        self.scale = scale
        self.cap = cap

    def clone(self):
        new = Buyer(self.world,self.lr,self.cap,self.scale)
        new.W = self.W.copy()
        new.D = self.D.copy()
        return new

    def price(self,j,q=1.):
        """Lit completion is certain. Free dark service succeeds with known chance q."""
        return self.D + (1.-q)*self.W[self.world.house,j]

    def update(self,j,l,s,y):
        i = self.world.house
        err = y - (l*self.D+s*self.W[i,j])
        self.D += self.lr*self.scale*l*err
        v = self.W[i,j]+self.lr*s*err
        self.W[i,j] = np.maximum(0,v) if self.cap else v

    def replay(self,history):
        for j,l,s,r in zip(history.port,history.lit,history.success,history.revenue):
            self.update(j,l,s,r)

    def trade(self,ports,seed,q,lo,hi,earnings=1.,force=0.,counter=0.,trace=False):
        # Money transfers have known value and are removed before fitting.
        # Buyers know both delivery probabilities, no data about unchosen earnings.
        n = len(ports)
        u = self.world.draw(n,seed,4)
        m = self.world.m
        total = np.zeros(m)
        orders = np.zeros(m)
        sales = np.zeros(m)
        dark = np.zeros(m)
        gain = np.zeros(m)
        bonus = np.zeros(m)
        case = []
        for k,j in enumerate(ports):
            price = lo+(hi-lo)*u[k,:,0]
            desire = self.price(j,q)>price
            take = desire & (u[k,:,1] >= force)
            travel = u[k,:,2]<q
            service = take | travel
            true = self.world.earn[self.world.house,j]*earnings
            y = service*true
            total += y-take*price
            orders += desire
            sales += take
            dark += ~take & service
            gain += np.maximum(0,(1-q)*true-price)
            bonus += take*((1-q)*true-price)
            if trace:
                case.append((j,take,service,y))
            self.update(j,take,service,y)
            if counter>0:
                show = (u[k,:,3]<counter)
                other = ~take & show
                ok = (other | travel) & show
                self.update(j,other,ok,ok*true)
        info = dict(buy=orders/n,lit=sales/n,dark=dark,regret=(gain-bonus)/n,
                    value=total/n,price=self.D.copy())
        if trace:
            return info, History(*[np.stack(a) for a in zip(*case)])
        return info

    def record(self):
        t = self.world
        fit = self.W+self.D[:,None]-t.earn
        return dict(d=self.D.copy(),worst=np.abs(fit).max(1),
                    service_mae=np.abs(self.W-t.earn).mean(1),
                    weak=self.W[t.house,t.low],
                    strong=self.W[t.house,t.high],
                    sign=(self.W<-.01).mean(1))


def train(w,steps=240,eta=.35,cap=False,scale=1.,old=.2,trace=False):
    b = Buyer(w,eta=eta,cap=cap,scale=scale,old=old)
    data=b.trade(w.sweep(steps,8308),8401,0.,0.,.04,trace=trace)
    return b,data


def apply(b,steps=240,q=1.,low=.02,high=.70,salt=9090,**kw):
    new = b.clone()
    markets = b.world.sweep(steps,salt+1)
    u = new.trade(markets,salt,q,low,high,**kw)
    return new,u


if __name__=='__main__':
    for eta in (.35,.08):
        for n in (1,4,12):
            for cap in (False,True):
                w = Routes(7120,n,128)
                b,tr = train(w,eta=eta,cap=cap)
                info=b.record()
                print(eta,n,cap,*['%.4f'%v.mean() for v in
                    [tr['buy'],info['d'],info['worst'],info['weak']]],end=' | ')
                for lo,hi,f in [(.02,.7,0),(.02,.8,0),(.02,.7,.01),(.3,.3,0),(.5,.5,0)]:
                    a,m = apply(b,low=lo,high=hi,force=f)
                    print('%.3f/%.3f'%(m['lit'].mean(),a.D.mean()),end=' ')
                print()
