"""Independent move and score checks, denominator checks and census for the report."""
from replay import *
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from equality import groups


WIN=(7,56,448,73,146,292,273,84)


@lru_cache(None)
def solve(m,r):
    # m and r are bitsets. Count wins under optimal and uniform continuation.
    if any((line&m)==line for line in WIN):
        return 1,Fraction(1),Fraction(0)
    if m|r==511:
        return 0,Fraction(0),Fraction(0)
    branches=[solve(r|bit,m) for bit in (1<<j for j in range(9)) if bit&(m|r)==0]
    f,u,v=zip(*branches)
    return -max(f),sum(v)/len(v),sum(u)/len(u)


def audit():
    g=Game()
    a=Readings(g)
    values=[]
    for j,b in enumerate(g.rel):
        m,r=(sum(1<<int(i) for i in np.flatnonzero(b==sign)) for sign in [1,-1])
        f,u,v=solve(m,r)
        assert f==g.force[j]
        M=(3*int(f==1)+u)/4
        R=(3*int(f==-1)+v)/4
        assert np.allclose([float(M),float(R)],g.pair[j],rtol=0,atol=1e-14)
        values.append((M,R))
    assert solve.cache_info().currsize==5478
    print('verified',len(values),'boards')
    for col,arr in enumerate([g.pair[:,0],g.pair[:,1],g.score]):
        gold={}
        for j in g.test:
            M,R=values[j]
            gold.setdefault((g.ply[j],(M,R,M-R)[col]),[]).append(j)
        exact_pairs={(i,j) for ids in gold.values() for i,j in combinations(ids,2)
                     if sum(values[i])!=sum(values[j])}
        assert exact_pairs==set(zip(*groups(g,arr)))
        print('same price pairs',col,len(exact_pairs))
    assert all(len(set(g.part[h]))==1 for h in g.rot)
    assert len(a.parents)==276 and len(a.i)==3406
    p=Player(g,'both')
    v=p.layers[-1].numpy()
    h=(v[:,1]<.25).astype(int)-(v[:,0]<.25)
    assert np.array_equal(h[1:],g.force[1:])
    print('mover and reply code changes picks',np.sum(g.pick(h)!=g.pick(p.p)))
    for tag in SELECT:
        net=Player(g,tag)
        n=0
        for parent in g.order:
            possible=g.kids[parent]
            child=possible[np.argmax(net.p[possible])]
            n+=values[child][0]-values[child][1]==max(values[i][0]-values[i][1] for i in possible)
        print(tag,'maximizes the mixed score',n)
    records={}
    for name in ['families','extra_families','compact','hybrid']:
        for r in read(HOME/(name+'.csv')):
            if r.get('step','1')=='0' or r.get('fitted','1')=='0':
                continue
            tag=r['model'],r['seed']
            n=int(r['optimal'])
            strong=int(r['strong']) if 'strong' in r else n==4520
            rows=records.setdefault(tag,[n,strong,True])
            if name=='compact':
                layers=[r[j] for j in ['first','second','end']]
            elif name=='hybrid':
                layers=[r['supported'+str(j)] for j in range(1,5)]
            else:
                layers=[r['supported']]
            rows[2]&=min(map(int,layers))>0
    print('models, perfect, strong, all layers, strong plus all layers, perfect plus all layers')
    print(len(records),*[sum(rule(*row) for row in records.values()) for rule in
          (lambda n,s,h:n==4520,lambda n,s,h:s,lambda n,s,h:h,lambda n,s,h:s*h,
           lambda n,s,h:(n==4520)*h)])
    census=read(HOME/'binary.csv')
    assert len(census)==164 and all(x['all_layers']=='0' for x in census)
    for name in ['thresholds','hybrid_bits']:
        rows=read(HOME/(name+'.csv'))
        if name=='hybrid_bits':
            rows=[r for r in rows if r['fitted']=='1']
        for r in read(HOME/'exact.csv'):
            if (r['model'] in ['local','both'])!=(name=='hybrid_bits'):
                continue
            assert any(t['model']==('local' if r['model']=='both' else r['model'])
                   and all(r[k]==t[k] for k in ['seed','layer','unit','price','sign'])
                   and abs(float(t['threshold'])-float(r['threshold']))<1e-5 for t in rows)
    print('cross-checked exact thresholds')


if __name__=='__main__':
    audit()
