"""Exploratory. What if the critic is told all the actual reviewer actions?"""
from market import *
import csv


def test(root,i):
    v=cohort(cards(root,i))
    d,hist=office(v,27441+i)
    g=rules(d)
    true,s,_=values(assign(*materials(v),v,g))
    bs,emp,_=values(assign(*hist,v,g))
    dS=s[:,H]-s[:,C]
    p=ratings(bs)
    # A_cash is the willingness of the cashier to replace H by C. It is
    # NOT the bid of reviewer C. Bias is relative to the actual salary.
    exact=(p[:,0]+p[:,2])-(v[:,H]-v[:,M])*(emp[:,H]-emp[:,C])
    assert abs(exact).max()<1e-12
    # A stronger commercial explanation observes all the worker cutoffs
    # and contingent reviewer policies, with exact earnings and reliabilities.
    # Its disagreement with the H grade cannot reflect role misprediction.
    predicted={}
    for rule in ('fixed','taste','paired','profile'):
        price=predcard(v,rule)[:,H]
        predicted[rule]=true[:,M,H]-true[:,M,C]+(price-v[:,M])*dS
    claim=np.round(p[:,0],3)+np.round(p[:,2],3)
    # Only on strong shifts in success. No inference where discretion
    # changes too little or there is no disagreement.
    ok=abs(dS)>.05
    h0=history(v,np.random.default_rng([int(i),237543]),2048)
    h1=history(v,np.random.default_rng([int(i),237544]),2048)
    z0=ratings(values(assign(*h0,v,g))[0])
    z1=ratings(values(assign(*h1,v,g))[0])
    independent=np.round(z0[:,0],3)+np.round(z1[:,2],3)
    def errors(x):
        inv=np.divide(x,dS,out=np.zeros_like(x),where=ok)
        return abs(inv-(v[:,H]-v[:,M]))
    def row(index):
        out=dict(block=i)
        for tag,r in predicted.items():
            out[tag]=abs(r-p[:,0])[index].mean()
        mask=ok&index
        out.update(eligible=mask.sum(),total=index.sum(),avg_shift=abs(dS[index]).mean(),
                   paired_sum=errors(claim)[mask].sum(),ind_sum=errors(independent)[mask].sum(),
                   paired_right=(errors(claim)[mask]<.05).sum(),
                   ind_right=(errors(independent)[mask]<.05).sum())
        return out
    return [dict(post=name,**row(np.arange(len(v))%len(ORDER)==j)) for j,name in enumerate(ORDER)]


if __name__=='__main__':
    import sys
    rows=[r for j in range(4,32) for r in test(sys.argv[1],j)]
    with Path(__file__).with_suffix('.csv').open('w',encoding='utf8',newline='') as f:
        w=csv.DictWriter(f,list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows({k:format(v,'.9g') if isinstance(v,float) else v for k,v in r.items()} for r in rows)
    for post in ORDER+['free']:
        data=[r for r in rows if (r['post']==post if post!='free' else r['post'] not in ('work','served'))]
        def ag(k):
            return sum(r[k] for r in data)
        N=max(ag('eligible'),1)
        print(post,ag('eligible'),ag('total'),*(round(ag(k)/len(data),6) for k in ('fixed','taste','paired','profile')),
              *(round(ag(k)/N,5) for k in ('paired_sum','ind_sum','paired_right','ind_right')))
