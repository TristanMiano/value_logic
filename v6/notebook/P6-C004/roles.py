"""Secondary example after the full-domain screen. Test all afterstates, including endings."""
from replay import *
from equality import groups,effects
from prices import siblings


def main():
    g=Game()
    a=Readings(g)
    p=Player(g,'both')
    x=p.layers[-1].numpy().astype(float)
    y=1-x[:,::-1]
    h=(x[:,::-1]<.25).astype(int)
    assert np.array_equal(h[1:,0],g.force[1:]==1)
    assert np.array_equal(h[1:,1],g.force[1:]==-1)
    print('all afterstates, code',g.quality(h[:,0]-h[:,1]))
    assert np.allclose((y[:,0]-y[:,1]),p.p,atol=1e-7)
    w,b,d=a.nominate(x)
    print('M R calibration',w[[1,0],[0,1]],b[[1,0],[0,1]])
    print('calibrated pair',a.pair(x,p.p,w,b,d,a.score(x,w,b,a.z)))
    eq=groups(g,g.score)
    print(effects(a,g,p.p.astype(float),x,eq,[groups(g,q) for q in g.pair.T]))
    target=2*g.pair[:,0]+g.pair[:,1]
    for title,v in [('original',p.p),('complements',y),('force',h)]:
        print(title,a.compare(v if v.ndim==1 else 2*v[:,0]+v[:,1],target))
    print('test raw R2, MAE',1-np.mean((y[g.test]-g.pair[g.test])**2,0)/g.pair[g.test].var(0),
           np.mean(abs(y[g.test]-g.pair[g.test]),0))
    for j,v in enumerate([g.force==1,g.force==-1]):
        print('positive max, negative min',x[1:,1-j][v[1:]].max(),x[1:,1-j][~v[1:]].min())
    print('L3 unit 16 output weights',p.net.last.weight[:,16])
    keys=[(1,2,'R.option0',.85,1),(2,4,'R.option2',.078,-1),(3,16,'force_R',.167,1),
          (4,0,'force_R',.25,-1),(4,1,'force_M',.25,-1)]
    _,i,j=siblings(g,2)
    for l,k,key,thresh,sgn in keys:
        m=p.layers[l-1]
        unit=m[:,k].numpy()
        v=a.Y[:,a.names.index(key)]
        true=unit*sgn>sgn*thresh
        assert np.array_equal(true[g.live],v[g.live])
        pos=unit[1:][v[1:]==1]
        neg=unit[1:][v[1:]==0]
        print(l,k,key,'terminal mismatches',sum(true[1:]!=v[1:]),
              'true range',pos.min(),pos.max(),'false range',neg.min(),neg.max())
        ids=np.r_[i,j]
        z=m[ids].clone()
        z[:,k]=m[np.r_[j,i],k]
        edited=p.tail(l,z)
        delta=edited[:len(i)]-edited[len(i):]
        orig=p.p[i]-p.p[j]
        diff=v[i]!=v[j]
        adverse=(orig*delta<0)
        print('changed predicate, strict flips among these, all flips',sum(diff),sum(adverse&diff),sum(adverse))
        # Preserve the bit perfectly but replace residual variation with its class mean.
        z=m.clone()
        for flag in [True,False]:
            z[true==flag,k]=float(unit[g.fit][true[g.fit]==flag].mean())
        score=p.tail(l,z)
        print('keep bit only, number optimal, changed picks',g.quality(score)[0],sum(g.pick(score)!=g.pick(p.p)))
    a3=p.layers[2][:,16].numpy()
    assert np.array_equal(a3[1:]>.167,g.force[1:]==-1)
    # Independent exact predicate census. Terminal option refers only to line rights.
    for l,layer in enumerate(p.layers,1):
        records=[]
        for r in exact(a,'both',p):
            if r['layer']!=l:
                continue
            pred=r['sign']*layer[:,r['unit']].numpy()>r['threshold']
            if np.array_equal(pred[1:],a.Y[1:,a.names.index(r['price'])]):
                records.append((r['unit'],r['price']))
        print('all positions, including terminal line rights',l,records)


if __name__=='__main__':
    main()
