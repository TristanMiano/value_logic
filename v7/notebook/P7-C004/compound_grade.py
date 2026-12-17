"""Estimate the contribution of score nonlinearities and the costs of refitting."""
from compound_test import *
from summary import table,contrasts,interval
from compound import translate,turn,receipts,evaluate
from itertools import combinations


def check():
    rng = np.random.default_rng(231)
    for trial in range(4):
        z = rng.normal(size=(12,6,2))
        w = unit(rng.normal(size=(17,5)))
        y = rng.normal(size=(12,6,2))
        r = turn(rng)
        T = translate(r)
        # Independently check score, derivatives of the interaction,
        # and exact incremental receipts in both directions.
        u = dictionary(z@r)
        unmade = w@T.T
        a,b = z.transpose(2,0,1)
        yz = u@w.T
        np.testing.assert_allclose(yz,dictionary(z)@unmade.T,atol=1.e-9)
        def value(aa,bb):
            return dictionary(np.stack([aa,bb],-1)@r)@w.T
        diff = value(a,b)-value(a-1,b)-value(a,b-1)+value(a-1,b-1)
        np.testing.assert_allclose(diff/np.sqrt(2.)-unmade[:,3],0.,atol=1.e-8)
        price = y.sum(2)
        opposed = y[:,:,0]-y[:,:,1]
        for m in SIZES:
            for share in [.5,.8]:
                choices = []
                for c in combinations(range(6),m):
                    pred = yz[:,c]
                    u1 = np.array(c)[pred.argmax(1)]
                    u2 = np.array(c)[pred.argmin(1)]
                    i = np.arange(12)[:,None]
                    choices.append(share*price[i,u1]+(1-share)*opposed[i,u2])
                got = evaluate(w,u,receipts(y,m,share))
                np.testing.assert_allclose(got,np.mean(choices,(0,1)),atol=1.e-9)
    print('Independent subset, obscuring and coefficient checks passed')


def publish(work):
    A,B,raw,stages = [],[],[],[]
    for k in range(72,120):
        with np.load(work/'paired'/'14'/str(k+88)/'further.npz') as f:
            A.append(f['gain'])
            B.append(f['same'])
        raw.append(load(work,k))
        stages.append(np.stack([np.load(work/'paired'/str(n)/str(k)/'compound.npz')['curves'][0]
                                for n in (8,12)]))
    # world, m, target, source, method, task, field
    x = np.stack(A)
    same = np.stack(B)
    h = np.stack(raw)
    curves = np.stack(stages)
    assert x.shape==(48,3,2,2,len(VARIANTS),8,7)
    np.testing.assert_allclose(np.linalg.norm(h,axis=-1),1.,atol=1.e-5)
    np.testing.assert_allclose(x[:,0,:,:,:15,:,1],0.,atol=1.e-8)
    u = x.mean((2,3,5))
    rich = {v:u[:,-1,i] for i,v in enumerate(VARIANTS)}
    z = h.mean(1)
    D = (h[:,0]*h[:,1]).sum(-1)
    i,j = METHODS.index('small'),METHODS.index('large')
    fixed = [('interaction',z[:,2,3],'>',.27),
             ('more',z[:,2,3]-z[:,0,3],'>',.26),
             ('consistency',z[:,2,3]-z[:,5,3],'>',.24),
             ('similarity',D[:,2],'>',.75),
             ('use',rich['six'][:,0]-rich['two'][:,0],'>',.12),
             ('shared',rich['six'][:,1]-rich['two'][:,1],'>',.21),
             ('form',rich['six'][:,0]-rich['linear'][:,0],'>',.10),
             ('remove',rich['six'][:,0]-rich['deletion'][:,0],'>',.12),
             ('advisor',rich['order'][:,0]-rich['six'][:,0],'>',.045),
             ('narrow',u[:,0,0,0]-u[:,0,2,0],'>',.01),
             ('inputs',same[:,-1,0,2,0]-same[:,-1,2,2,0],'>',.09),
             ('exposure',same[:,-1,0,j,0]-same[:,-1,0,i,0],'>',.15)]
    contrasts(work,'compound',fixed,True)
    paths,reported,moving,couple,cells = [],[],[],[],[]
    for l,label in enumerate(VARIANTS):
        if label in METHODS:
            for d,source in enumerate([8,12]):
                for age in range(curves.shape[3]):
                    co = curves[:,d,l,age]
                    paths.append(dict(source=source,method=label,age=age+1,
                        **dict(zip(['A','B','AA','AB','BB','earnings'],co.mean(0))),
                        **interval(co[:,3])))
            couple.append(dict(method=label,product=z[:,l,3].mean(),
                           positive_both=(h[:,:,l,3].min(1)>0).mean(),
                           **interval(D[:,l])))
        for m,size in enumerate(SIZES):
            level = u[:,m,l]
            reported.append(dict(method=label,size=size,
                            **dict(zip(FIELDS[:7],level.mean(0))),
                            **interval(level[:,0]-u[:,m,0,0])))
            for r,key in enumerate(REPEAT):
                pair = same[:,m,r,l]
                moving.append(dict(method=label,size=size,vary=key,order=pair[:,1].mean(),
                                   **interval(pair[:,0])))
            for a,(b,c) in enumerate(INDEPENDENT):
                row = x[:,m,:,:,l,a].mean((1,2))
                cells.append(dict(method=label,size=size,A=b,B=c,
                             **dict(zip(FIELDS[:7],row.mean(0))),
                             **interval(row[:,0]-x[:,m,:,:,0,a,0].mean((1,2)))))
    exploratory = []
    for m,size in enumerate(SIZES):
        for name,i,j in [('six_three',2,1),('extract',17,2),('six_two',2,0),('order',14,2)]:
            v = u[:,m,i]-u[:,m,j]
            for key,p in [('payoff',v[:,0]),('first',v[:,3]),('second',v[:,4]),
                          ('source',same[:,m,0,i,0]-same[:,m,0,j,0])]:
                exploratory.append(dict(size=size,change=name,measure=key,
                                    improved=(p>0).sum(),**interval(p)))
    table(work,'compound_post',exploratory)
    table(work,'compound_history',paths)
    table(work,'compound_use',reported)
    table(work,'compound_same',moving)
    table(work,'compound_pair',couple)
    table(work,'compound_clients',cells)


if __name__=='__main__':
    check()
    if len(sys.argv)>2:
        publish(Path(sys.argv[1]))
