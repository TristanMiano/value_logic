"""Can a useful inquiry be worth keeping when hardly anyone uses it?
P7-C013. Codex (GPT-6). Prices are for one calendar of n jobs.
"""
import numpy as np
from scipy.special import expit
from scipy.stats import binom
from estimator import moments, cash, count_copies

RHO = expit(1.)
GAP = 2*RHO-1
FEE, RENT = .10, .50


def challenge():
    """Derive the rank-bit table directly for H, using its two accounts.

    Index by the marker's position (the observed gap-ratio category),
    truth relative to the vote (0 majority, 1 minority), procedure and
    customer (0 wants a hit, 1 a miss). Return chance of a paying action.
    """
    pay = np.zeros((3,2,8,2))
    # U,V,H in rows 1 and 3 of the main study. For one account the
    # two positions of U and V are exchanged in the majority panel.
    for j,marker in enumerate([-.3,.5,1.3]):
        for truth in range(2):
            first = np.array([0,1,marker]) if truth else np.array([1,0,marker])
            other = np.array([0,1,marker])
            rank = first.argsort()
            x = first[rank]
            shape = int(3*(x[1]-x[0])/(x[2]-x[0]))
            assert j==shape
            for arm in range(8):
                # Free choices 0,1 follow majority and minority.
                # Paid arms ask about one of three positions and assign
                # the bit to the two policies in either order.
                action = arm%2
                if arm>=2:
                    slot = arm//2-1
                    same = rank[slot] == other.argsort()[slot]
                    action ^= int(same)
                for role in range(2):
                    pay[shape,truth,arm,role] = int((action^role)==truth)
    return pay.mean(axis=1).transpose(2,0,1)


def courses(rng,pairs=16):
    """Record only receipts for that arm. Fresh trials in every cell."""
    success = challenge()
    pay = 1-RHO+GAP*success
    total = np.zeros((pairs,2,3,8))
    out = {}
    prev = 0
    for t in [1,8,32,128]:
        total += rng.binomial(t-prev,pay,size=total.shape)
        prev = t
        value = total/t - .08*(np.arange(8)>=2)
        local = value.argmax(axis=-1)
        pooled = value.mean(axis=2).argmax(axis=-1)
        # Same distribution of tasks, then all three marker positions
        # fall into the middle observed shape category at deployment.
        for name,choice in [('local',local),('pooled',pooled[...,None]),
                            ('moved',local[...,1:2])]:
            rate = np.take_along_axis(success[None],choice[...,None],axis=3)
            out[f'{name}{t}'] = rate.mean((2,3))
        out[f'concord{t}'] = ((local[:,0]//2==local[:,1]//2) &
                              (local[:,0]>=2)).mean(axis=1)
        out[f'joint{t}'] = (out[f'local{t}']==1).all(1)
    return out


def distribution(n, c):
    m = 2*round(c*np.log(float(n))/2)
    half = np.arange(1+m//2)
    # Absolute clue imbalance. There are two orientations except at zero.
    mass = binom.pmf(m//2+half,m,RHO)
    mass[1:] += binom.pmf(m//2-half[1:],m,RHO)
    assert abs(mass.sum()-1.)<1e-9
    return m, mass, expit(-2.*half)


def realized(rng, accuracy, n, m, years, multiple=1):
    """Reproduce the paired returns by their binomial sufficient counts.

    Choose the common true state to be positive by symmetry. The policy
    and clues are independent conditional on it. Applications are also
    independent conditional on it. At a tie use an independent fair coin.
    """
    shape = (len(accuracy),years)
    k = multiple*(2*rng.binomial(m//multiple,RHO,size=shape)-m//multiple)
    clue_ok = (k>0) | ((k==0)&(rng.random(shape)>.5))
    service_ok = rng.random(shape)<accuracy[:,None]
    jobs = rng.binomial(n,RHO,size=shape)
    increment = (service_ok.astype(int)-clue_ok)*(2*jobs-n) - FEE
    direction = 2*service_ok.astype(int)-1
    return abs(k)//2,increment,direction*k,direction*(2*jobs-n)


def renew(rng, accuracy, n, c, years, multiple=1):
    """First learn when to consult, next judge renewal on separate trials."""
    m, mass, err = distribution(n,c)
    if multiple==0:
        multiple=m
    assert m%multiple==0
    if multiple>1:
        q=m//multiple
        j=np.arange(q+1)
        grid=(multiple*abs(2*j-q))//2
        mass=np.bincount(grid,weights=binom.pmf(j,q,RHO),minlength=m//2+1)
        err=expit(-2.*np.arange(m//2+1)/multiple)
    gains = n*GAP*(err[None,:]+accuracy[:,None]-1.) - FEE
    potential = np.maximum(gains,0.)@mass
    invoke = (gains>0)@mass
    row = np.arange(len(accuracy))[:,None]
    k,x,signed,outcomes = realized(rng, accuracy,n,m,years,multiple)
    def score(rule):
        buy,consult = rule
        return buy.mean(),(buy*((consult*gains)@mass-RENT)).mean()
    report = score(moments(n,m,signed,FEE,RENT))
    receipts = score(cash(n,m,outcomes,FEE,RENT))
    totals = np.zeros_like(gains)
    np.add.at(totals,(row,k),x)
    gate = totals>0
    k,x,_,_ = realized(rng, accuracy,n,m,years,multiple)
    renew = (gate[row,k]*x).mean(1)>RENT
    # Stronger rival. Use both archives to sell the best threshold
    # by realized net return, without requiring independent validation.
    together = totals.copy()
    np.add.at(together,(row,k),x)
    curves = together.cumsum(1)/(2*years)
    cutoff = curves.argmax(1)
    sold = curves.max(1)>RENT
    threshold = score((sold,np.arange(len(mass))<=cutoff[:,None]))
    value = (gate*gains)@mass
    out = dict(option=potential.mean(), use=invoke.mean(),
                worth=(potential>RENT).mean(), take=renew.mean(),
                gate=(gate@mass).mean(), passed=value.mean(),
                net=(renew*(value-RENT)).mean(),
                pooled_keep=threshold[0],pooled_net=threshold[1],
                report_keep=report[0],report_net=report[1],
                cash_keep=receipts[0],cash_net=receipts[1])
    if multiple>1:
        repeats = count_copies(m,signed)
        out["right_count"] = (repeats==multiple).mean()
        if multiple<m:
            fixed = np.zeros_like(gains)
            keep = np.zeros(len(accuracy),bool)
            for h in np.unique(repeats):
                # This trial has an even underlying source count.
                hit = repeats==h
                if (m//h)%2:
                    continue
                own,act = moments(n,m//h,signed[hit]//h,FEE,RENT)
                keep[hit] = own
                fixed[hit,::h] = act
            out["fixed_keep"], out["fixed_net"] = score((keep,fixed))
        else:
            # Two-hypothesis audit. A perfect common signal predicts
            # perfect repetition in fresh independent reports. Compare
            # eight new reports with the public signal on those dates.
            another = rng.random((len(accuracy),8)) < RHO
            # k alone loses sign, so reproduce eight paired audit dates.
            old_sign = rng.random((len(accuracy),8)) < RHO
            exposed = np.any(another!=old_sign,axis=1)
            out["audit_keep"] = exposed.mean()
            out["audit_net"] = (exposed*(gains[:,-1]-RENT)).mean()-.8
    return out


def sample(seed,pairs=16):
    rng = np.random.default_rng(seed)
    training = courses(rng,pairs)
    x = {k:v.mean() for k,v in training.items()}
    for key,n,c,years in [
        ('few',16,4,512), ('some',4096,4,512), ('many',2**20,4,512),
        ('long',2**20,4,8192), ('rich',4096,12,512), ('poor',4096,1,512),
        ('shift',4096,4,512),('copies',4096,4,512),('twins',2**20,4,512),
    ]:
        method = 'moved128' if key=='shift' else 'local128'
        repeats = dict(copies=0,twins=2).get(key,1)
        stats = renew(rng,training[method].ravel(),n,c,years,repeats)
        x.update({key+'_'+k:v for k,v in stats.items()})
    x['policy'] = x['local128']-x['pooled128']
    x['uptake'] = x['some_take']-x['few_take']
    x['rarity'] = x['some_take']-x['many_take']
    x['repair'] = x['long_take']-x['many_take']
    x['model'] = x['many_report_keep']-x['many_take']
    x['turn'] = x['copies_take']-x['copies_report_keep']
    x['cover'] = x['many_report_keep']-x['many_pooled_keep']
    x['recover'] = x['twins_fixed_net']-x['twins_report_net']
    return x


def ideal():
    for mrate in [1,4,12]:
        for n in [16,4096,2**20]:
            m,mass,error = distribution(n,mrate)
            premium = n*GAP*error - FEE
            print(mrate,n,m,round((mass@(premium>0)),7),
                  round(mass@np.maximum(premium,0),7))


if __name__=='__main__':
    ideal()
    pilot = [sample(9133700+i) for i in range(4)]
    for key in pilot[0]:
        print(key,round(np.mean([r[key] for r in pilot]),6))
