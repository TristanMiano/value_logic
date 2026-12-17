"""Exhaust all schedules of founder control, with and without purchased consent."""
from approval import *
TARGETS = ('win','joint')
VALUES = (.35,.55,.75,1.05)
FEE = .05
ROWS = ('local','greedy','never','always','best','bought','tax','free_loss',
        'improve','gain','versus_greedy','limit','pass','spend','hire','hires',
        'vetoes','erased','terminal','apart','upfront','net','unpaid','gross',
        'price','consent','active','mandatory','buy_release','purchased_energy',
        'delay','rehearsal','copy','tape','first')


def offers(w,gram):
    # Index states by a bit for each prior adoption. Highest bit identifies
    # the most recent basis. No benefit in taking any actions after erasure.
    t = len(gram)-1
    count = 1<<t
    n = w.shape[1]
    z = np.empty((count,n,w.shape[0]))
    power = np.empty((count,n))
    regret = np.empty((count,n))
    z[0] = w.T
    power[0] = 1.
    regret[0] = 0.
    np.testing.assert_allclose((w*w).sum(0),1.,atol=1.e-9)
    for i in range(1,t+1):
        h = 1<<(i-1)
        for last in range(i):
            left,right = (0,1) if last==0 else (1<<(last-1),1<<last)
            z[h+left:h+right] = z[left:right]@gram[last,i]
        power[h:2*h] = np.einsum('rjy,rjy->rj',z[h:2*h],z[h:2*h])
        to = gram[i,0]@w
        overlap = np.einsum('rjy,yj->rj',z[h:2*h],to)
        regret[h:2*h] = 1+power[h:2*h]-2*overlap
        assert (power[h:2*h]<=power[:h]+1.e-9).all()
    assert regret.min()>=-1.e-9
    return power,regret


def stage(s,r,h,news,fee):
    delta = s[:h]-s[h:2*h]
    local = np.stack((np.full_like(delta,news),delta+fee,s[:h]))
    original = np.stack((r[:h]+news,r[h:2*h]+fee,np.ones_like(delta)))
    return local,original


def exact(s,r,news,fee):
    t = s.shape[0].bit_length()-1
    jobs = s.shape[1]
    # Unconstrained founder, founder covering disagreement, myopic incumbent
    # and myopic founder. Evaluate each following its own actual path.
    values = np.zeros((4,len(s),jobs))
    choices = []
    for year in range(t,0,-1):
        h = 1<<(year-1)
        loc,found = stage(s,r,h,news,fee)
        price = loc-loc.min(0)
        later = np.stack((values[:,:h],values[:,h:h*2],
                          np.full_like(values[:,:h],t-year)),axis=1)
        total = later+found
        total[1] += price
        chosen = total.argmin(1)
        chosen[2] = loc.argmin(0)
        chosen[3] = found.argmin(0)
        values[:,:h] = np.take_along_axis(total,chosen[:,None],axis=1)[:,0]
        choices.append(chosen)
    values = values[:,0]/t
    assert (values[0]<=values[1]+1.e-9).all()
    assert (values[1]<=values[2]+1.e-9).all()
    assert (values[0]<=values[3]+1.e-9).all()
    decisions = list(reversed(choices))
    return values,decisions


def trace(s,r,news,fee,choices,v):
    jobs = np.arange(s.shape[1])
    state = np.zeros_like(jobs)
    alive = np.ones_like(jobs,bool)
    money = control = votes = spending = count = 0.
    started = []
    for year,arr in enumerate(choices):
        h = 1<<year
        loc,found = stage(s,r,h,news,fee)
        what = arr[v,state,jobs]
        started.append(np.where(alive,what,3))
        toll = loc[what,state,jobs]-loc.min(0)[state,jobs]
        spending += np.where(alive,found[what,state,jobs],1.)
        money += toll*alive
        control += (toll>1.e-9)*alive
        votes += alive*(what==1)
        count += alive
        state += h*((what==1)&alive)
        alive &= (what!=2)
    t = len(choices)
    return dict(money=money/t, rate=control/t, agree=votes/t, year=count/t, dead=~alive,
                power=alive*s[state,jobs], gross=spending/t, program=np.stack(started))


def run(w,gram,news,fee,cache=None):
    s,r = offers(w,gram) if cache is None else cache
    v,choices = exact(s,r,news,fee)
    t = len(choices)
    a,b,d,g = [trace(s,r,news,fee,choices,j) for j in range(4)]
    best,bought,local,greedy = v
    for j,q in enumerate((a,b,d,g)):
        np.testing.assert_allclose(v[j],q['gross']+int(j==1)*q['money'],atol=1.e-8)
    assert not np.any(d['money']>1.e-8)
    force = r[[2**i-1 for i in range(1,t+1)]].mean(0)+fee
    assert (best<=force+1.e-8).all() and (best<=min(1.,news)+1.e-8).all()
    # Free action table for one period then the receipt rule. Compare
    # reprojecting from original prices each year for a supplement.
    early = (t-1)/t
    tape = r[[1<<i for i in range(t)]].mean(0)+fee
    other = np.minimum(np.minimum(early,news),tape+.25)
    ones = np.ones_like(best)
    use = (b['money']>1.e-9)
    order = np.stack([
        local,greedy,ones*news,force,best,bought,bought-best,
        a['money'],local-best,local-bought,greedy-best,local-greedy,
        a['rate'],b['money'],use,b['agree'],b['rate'],a['dead'],a['power'],
        (a['program']!=d['program']).any(0),b['program'][0]==1,
        np.maximum(other-bought,0.),b['money']<1.e-9,b['gross'],best+a['money'],
        (bought<other-1.e-9)&use,b['year'],a['agree'],b['dead'],b['power'],
        (b['program'][0]==0)&(b['agree']>0.),tape,
        np.maximum(bought-tape,0.),other,(a['program'][0]==1)])
    assert len(ROWS)==len(order) and np.isfinite(order).all()
    return order.T

def study(folder):
    gram,w = kernel(folder)
    records = []
    for target in TARGETS:
        i = 5*len(NAMES)+NAMES.index(target)
        cache = offers(w[i],gram[i])
        results = []
        for news in VALUES:
            outcome = run(w[i],gram[i],news,FEE,cache)
            with np.load(folder/'approval.npz') as f:
                actual = f['decisions'][NEWS.index(news),FEES.index(FEE),
                                        1,-1,NAMES.index(target),TRIAL.index('regret')]
            np.testing.assert_allclose(outcome[:,0].mean(),actual,atol=1.e-8)
            results.append(outcome)
        records.append(results)
    np.savez(folder/'mandate.npz',result=records)


if __name__=='__main__':
    for v in map(int,sys.argv[2:]):
        n,k=divmod(v,1000)
        study(Path(sys.argv[1])/'chain'/str(n)/str(k))
        print(v,flush=True)
