"""Held image evaluation. Uniform over items with enough distinct answers."""
from referee import (ARMS,SEEDS,TIMES,load,Cases,at,LEARN,CHECK,RESERVE,
                     torch,Path,sys,np)
from dissent import profile

RULES=['random','fast','norm','habit','plural','hindsight']
FIELDS=['reference','peer','offered','refGapLoss','peerGapLoss']
SLICES={'check':CHECK,'last':RESERVE}


def choose(score):
    z=(score==score.max(1,keepdims=True))
    return z/z.sum(1,keepdims=True)


def join(gap,edge):
    ab,bc,ac=gap[edge].T
    return np.stack([ab+ac,bc-ab,-bc-ac],1)


def pairprob(p):
    return p[:,0]-p[:,1]


class Offers:
    def __init__(self,cases,m):
        p=cases.q if m==2 else cases.t
        self.m=m
        self.i=p[:,0]
        self.ix=(self.i[:,None],p[:,1:])
        self.c=cases.y[self.ix]
        self.n=cases.n[self.i]
        freq=cases.k[self.i[:,None],self.c]
        self.peer=(freq-1)/(self.n-m)[:,None]
        self.hit=(self.c==cases.gold[self.i,None])
        self.items,self.row,self.w=np.unique(self.i,return_inverse=True,return_counts=True)
        self.row=self.row.reshape(-1)

    def avg(self,x):
        return np.bincount(self.row,weights=x)/self.w

    def stats(self,scores,gap=None):
        plan=choose(scores)
        ref=self.avg((plan*self.hit).sum(1))
        peer=self.avg((plan*self.peer).sum(1))
        offered=self.avg(self.hit.any(1))
        results=[ref,peer,offered]
        if self.m==2 and gap is not None:
            results.extend([self.avg((gap-pairprob(y))**2) for y in
                           (self.hit.astype(float),self.peer)])
        return np.stack(results,1)

    def baselines(self,cases,median):
        _,habit=median
        scores=[np.zeros_like(self.peer),-cases.raw[self.ix],
                -cases.rel[self.ix],habit[cases.xworker[self.ix]],self.peer,self.hit*1.]
        return np.stack([self.stats(x) for x in scores])

    def combine(self,logpost,prior):
        # Each single opinion predicts the whole outsider distribution.
        total=logpost[self.ix].sum(1)-(self.m-1)*np.log(prior)
        pick=np.take_along_axis(total,self.c,1)
        exp=np.exp(total-total.max(1,keepdims=True))
        return pick,np.take_along_axis(exp/exp.sum(1,keepdims=True),self.c,1)


class Court:
    def __init__(self,folder,part):
        source=load(folder)
        self.baseline=profile(source)
        block=LEARN if part=='dry' else SLICES[part]
        data=Cases(source,block,True)
        data.xworker=source['worker'][block]
        self.data=data
        self.prior=Cases(source,LEARN).freq
        self.p=Offers(data,2)
        self.t=Offers(data,3)
        self.edges=data.tri_edges()
        self.tensor=torch.as_tensor(data.x)
        self.q=torch.tensor(data.q,dtype=torch.long)
        self.which=torch.tensor(self.p.c,dtype=torch.long)
        self.lines=np.nonzero(data.y>=0)

    @torch.no_grad()
    def hidden(self,net):
        return net.represent(self.tensor)

    @torch.no_grad()
    def gaps(self,net,h):
        values=[]
        for start in range(0,len(self.q),16384):
            u=self.q[start:start+16384]
            x=h[u[:,:1],u[:,1:]]
            if net.mode=='predict':
                p=torch.softmax(net.fullscore(x),1)
                z=p.gather(1,self.which[start:start+len(u)])
                v=z[:,0]-z[:,1]
            else:
                v=net.gap(x)
            values.append(v.double().numpy())
        return np.concatenate(values)

    @torch.no_grad()
    def apply(self,net):
        h=self.hidden(net)
        if net.mode=='solo':
            post=torch.log_softmax(net.solo(h),2).double().numpy()
            a,z=self.p.combine(post,self.prior)
            b,_=self.t.combine(post,self.prior)
            return self.p.stats(a,pairprob(z)),self.t.stats(b)
        if net.mode in ['pair','panel','predict']:
            d=self.gaps(net,h)
            a=np.stack([d,-d],1)
            b=join(d,self.edges)
            return self.p.stats(a,d),self.t.stats(b)
        values=net.price(h)[:,:,0].double().numpy()
        a=values[self.p.ix]
        return self.p.stats(a,pairprob(a)),self.t.stats(values[self.t.ix])

    def check(self):
        m=self
        # Given antisymmetric differences of one score, Borda and
        # winner-by-maximum induce identical choices even on ties.
        p=m.p
        z=(self.data.raw%17)
        a=pairprob(z[p.ix])
        b=join(a,m.edges)
        assert np.array_equal(choose(b),choose(z[m.t.ix]))
        pd=pairprob(m.p.peer)
        assert np.allclose(choose(join(pd,m.edges)),choose(m.t.peer))
        for obj in (m.p,m.t):
            b=obj.baselines(m.data,m.baseline)
            assert np.allclose(b[0,:,0],b[-1,:,0]/obj.m)
            assert np.all(b[4,:,1]+1e-12>=b[0,:,1])
            assert (obj.peer.sum(1)<=1.00001).all()
        print('Tournament, plurality oracle, settlement and item weighting passed.')


def visit(folder,part,idx):
    dest=Path(folder)/part
    dest.mkdir(exist_ok=True)
    test=Court(folder,part)
    if idx==0:
        result={name:ob.baselines(test.data,test.baseline) for name,ob in [('p',test.p),('t',test.t)]}
        np.savez(dest/'rules.npz',**result,support=np.array([len(test.p.i),len(test.t.i)]))
    for arm in ARMS[idx::5]:
        paths=[]
        for seed in SEEDS:
            fp=dest/f'{arm}{seed}.npz'
            if fp.exists():
                continue
            a,b=zip(*(test.apply(at(folder,seed,arm,s)) for s in TIMES))
            assert all(np.isfinite(x).all() for x in (*a,*b))
            tmp=fp.with_suffix('.tmp.npz')
            np.savez(tmp,p=np.stack(a),t=np.stack(b))
            tmp.replace(fp)
            print(arm,seed,flush=True)


if __name__=='__main__':
    if len(sys.argv)==2:
        test=Court(sys.argv[1],'dry')
        test.check()
        for arm in ARMS:
            p,t=test.apply(at(sys.argv[1],SEEDS[0],arm,TIMES[0]))
            assert p.shape==(2249,5) and t.shape==(910,3)
        print('All ten initial networks and output shapes passed on learning-side items.')
    else:
        visit(sys.argv[1],sys.argv[2],int(sys.argv[3]))
