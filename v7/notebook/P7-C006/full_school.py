"""Can the efficient choice test withstand access to joint teaching?"""
from support import np,table,Path,grade
from audience import inputs,primary,audit,BANK
from scipy.stats import t,beta
import sys

CASES=[
    ('steep',[24,64,65],[8,11,24],[[0.,0.,1.],[.15,.85,0.],[.89,.11,0.]],.006),
    ('gentle',[20,24,65],[4,11,24],[[1.,0.,0.],[0.,.45,.55],[.69,.31,0.]],.0004)]
LEVEL=.025


def study(root,first,n):
    terms,byblock,details,stability,stats=[],[],[],[],[]
    for size in (8,12):
        x=inputs(root,size,first,n)
        stability+=audit(x,size)
        stats.append(dict(size=size,n=n,**{j:x[j].sum() for j in BANK}))
        for tag,k,c,plan,fee in CASES:
            d=primary(x)[:,:,c]
            avg=d.mean(0)
            v=np.concatenate([avg[None],(d.sum(0)-d)/(n-1)])
            u=v[:,k]
            a=-np.cross(u[:,1]-u[:,0],u[:,2]-u[:,0])
            margin=((u[:,:1]-v)*a[:,None]).sum(-1)
            assert np.max(np.abs(margin[:,k]))<1.e-8
            # Exact per-block majority gains at the filed prices.
            g=np.array(plan)@d[:,k]
            diff=g-np.roll(g,1,axis=1)
            def test(label,h,threshold=0.,kind='mean'):
                if kind=='poly':
                    estimate=h[0]
                    error=np.sqrt(n-1)*h[1:].std()
                else:
                    estimate=h.mean()
                    error=h.std(ddof=1)/np.sqrt(n)
                lower=estimate-t.isf(LEVEL,n-1)*error
                if kind=='binom':
                    hits=int(h.sum())
                    lower=beta.ppf(LEVEL,hits,n-hits+1) if hits else 0.
                terms.append(dict(case=tag,size=size,key=label,mode=kind,n=n,
                                  estimate=estimate,se=error,lower=lower,target=threshold,
                                  passed=int(lower>threshold)))
            for j in range(3):
                test(f'weight{c[j]}',a[:,j],0.,'poly')
                test(f'repeat{k[j]}',x['pass0'].min(1)[:,k[j]],.8,'binom')
                for r in range(3):
                    if j!=r:test(f'step{j}_client{c[r]}',diff[:,j,r],fee)
            outside=np.setdiff1d(np.arange(72),k)
            for r in outside:test(f'outside{r}',margin[:,r],0.,'poly')
            for i,b in enumerate(diff):
                byblock.append(dict(case=tag,size=size,history=i+first,
                                    **{f'step{j}_slot{r}':b[j,r] for j in range(3) for r in range(3)}))
            for i,b in enumerate(avg):
                details.append(dict(case=tag,size=size,school=i,**{f'slot{j}':b[j] for j in range(3)}))
            print(tag,size,'minimum support weight',a[0].min()/a[0].sum(),
                  'outside gap',margin[0,outside].min()/a[0].sum(),
                  'minimum majority',np.min(np.median(diff.mean(0),axis=1)),
                  'block frequency',(np.median(diff,axis=2).min(1)>fee).mean())
    for name,rows in [('terms',terms),('samples',byblock),('gains',details),
                      ('teachers',stability),('banks',stats)]:
        table(root,'unrestricted_'+name,rows)
    print('failures',[(x['case'],x['size'],x['key']) for x in terms if x['passed']==0])


if __name__=='__main__':study(Path(sys.argv[1]),*map(int,sys.argv[2:]))
