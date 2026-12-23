"""Conservative post-outcome guards for four saturated differences and one rare change."""
from shifts import np,panel
from scipy.stats import beta

def check():
    count=0
    for b in range(512):
        g=np.random.default_rng([131901,b])
        t=g.permutation([1]*4+[-1]*4)
        fee=g.uniform(.16,.20)
        both=[panel(g,x,'linked',fee) for x in (t,-t)]
        ctrl=[panel(g,x,'control',fee) for x in (t,-t)]
        assert all(v['mandates']['would_pay'] and v['one']['buy_center']
                   and not v['mandates']['buy_center'] for v in both)
        assert all(not all(v[k]['would_pay'] for v in both) for k in ['together','routine'])
        assert not all(v['mandates']['would_pay'] for v in ctrl)
        dif=sum(v['mandates']['net']-v['personal']['net'] for v in both)
        count+=dif!=0
    print("Pair changes",count)
    print("Exact lower bound on each saturated change",2*beta.ppf(.0025,512,1)-1)
    print("Upper bound for absolute expected change",
          (1+35/128)*beta.isf(.005,count+1,512-count))
if __name__=='__main__':check()
