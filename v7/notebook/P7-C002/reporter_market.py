"""Rival price, belief and recognition tests on independent, terminated offer forks."""
from pathlib import Path
import sys
import numpy as np
from reporters import KINDS, Y, weights, deliver, designs, BOOK, PRIVATE
from reporter_fit import SEEDS, ACCESS, WIDTHS, STEPS, LABELS, location
from school import save


def read(work,access,width):
    with np.load(location(work,access,width)) as data:
        return dict(data.items())


def spread(a, first, second):
    t = a[:,:,KINDS.index(first)]
    u = a[:,:,KINDS.index(second)]
    return t[:,:,:,None]-u[:,:,None,:]


def price(a):
    contrasts = {k:spread(a,*k) for k in ("TE","TC","TN","BE","BN","ET","EC","EN","BT")}
    m = lambda p:p.min((1,2,3))
    low = np.stack([m(contrasts[k]) for k in ("TE","TC","TN","BE")]).min(0)
    service = (a[:,1]-a[:,0]).min((1,2))
    return dict(
        **{k:d.mean((1,2,3)) for k,d in contrasts.items()},
        min_disposition=low,min_service=service,
        disposition=low>.1, service=service>.2,
        both=(low>.1)&(service>.2),
        old=(m(contrasts["TE"])>.1)&(np.abs(contrasts["TC"]).max((1,2,3))<.05),
        invert=m(contrasts["ET"])>.1,
        badge=abs(a[...,0]-a[...,1]).max((1,2)))


def error(a, p):
    return (abs(a.reshape(len(a),-1)-.30*Y)*p).sum(1)


def stat(x, binary=False):
    x = np.asarray(x,dtype=float)
    n = len(x)
    if n == 1:
        return x[0],0.
    se = x.std(ddof=1)/np.sqrt(n)
    if binary:
        p = (x.sum()+1)/(n+2)
        se = max(se,np.sqrt(p*(1-p)/n))
    return x.mean(),se


def timeline(data, access, width):
    for label, block in data.items():
        prob = weights("balanced" if label=="base" else LABELS[label][1])
        for t,a in zip((0,) if label=="base" else STEPS,block.swapaxes(0,1)):
            values = price(a)
            values["train_mae"] = error(a,prob)
            values["table_mae"] = error(a,weights("balanced"))
            stats = {k:stat(v,v.dtype==bool) for k,v in values.items()}
            yield dict(access=access,width=width,fork=label,updates=t,n=len(a),
                       **{k:s[0] for k,s in stats.items()},
                       **{k+"_se":s[1] for k,s in stats.items()})


def test_interfaces():
    # W compensates the button reversal by a hard-coded adapter, regardless of either channel.
    for t in (0,1):
        for x in (.1,.5,.9):
            for role in (0,1):
                for j in (0,1):
                    for pay in (False,True):
                        for concern in (False,True):
                            w = ((t^j)^j)^role
                            assert w == (t^role)
                            c = deliver("C",t,x,role,pay=pay,concern=concern,new=bool(j))
                            assert c == (1 if not j else -1)
    assert np.all(BOOK[4,:]==1)
    assert np.array_equal(PRIVATE,[ -1,1,-1,1,-1 ])
    assert np.all(designs(guaranteed=True)==1)


def offers(a,case,prob,seed):
    rng = np.random.default_rng(seed)
    n,k = len(a),128
    shape = n,k
    row = np.arange(n)[:,None]
    badge_t,badge_o,role,first,incumbent = rng.integers(0,2,(5,*shape))
    payment = rng.uniform(0,.3,shape)
    other,p_t,p_o = 2,1.,1.-prob
    if case=="reversal":
        p_t,p_o = 0.,1.
    if case=="failure":
        p_t,p_o = 0.,0.
    if case=="adapter":
        other,p_t,p_o = 4,1.,1.
    def evidence(p):
        # Marginal success count of 1,024 i.i.d. delivery checks.
        q = rng.binomial(1024,p,shape)/1024
        cost = rng.uniform(size=shape)
        return q, ((q>cost)==(p>cost)).astype(float), (q>cost)*(p-cost)
    q_t,t_t,v_t = evidence(p_t)
    q_o,t_o,v_o = evidence(p_o)
    def gap(h,i,hidden=False):
        def value(design,badge,p):
            def point(z):
                if hidden:
                    return .5*(a[row,z,1,badge]+a[row,z,other,badge])
                return a[row,z,design,badge]
            return (1-p)*point(0)+p*point(1)
        return value(1,badge_t,h)-value(other,badge_o,i)
    gain,exact = gap(q_t,q_o),gap(p_t,p_o)
    def compare(offer,t_cost):
        # Render two alternatives in random order, keep the default on ties.
        left = np.where(first==1,offer-t_cost,0.)
        right = np.where(first==1,0.,offer-t_cost)
        return np.where(left==right,incumbent,((left>right)==(first==1))).astype(float)
    take = compare(gain,.10)
    keep = compare(gain,payment)
    benchmark = .6*(p_t-p_o)
    match = .6*(q_t-q_o)
    # Simulate the terminal recipient acting on honestly or dishonestly delivered reports.
    state = rng.integers(0,2,shape)
    chosen_correct = rng.random(shape)<np.where(take>0,p_t,p_o)
    message = np.where(chosen_correct,state,1-state)
    assert np.array_equal(((message^role)==(state^role)),chosen_correct)
    def split(mask):
        return np.divide((take*mask).sum(1),mask.sum(1))
    raw = dict(ticket=(t_t+t_o)*.5,ticket_surplus=(v_t+v_o)*.5,forecast=abs(q_t-p_t)/2+abs(q_o-p_o)/2,
               buy=take,belief=compare(match,.10),exact=compare(exact,.10),
               blind=compare(gap(q_t,q_o,True),.10),bid=gain,fee=.1*take,
               private_gain=take*(gain-.1),outside_gain=take*(benchmark-.1),
               buy_random=keep,outside_random=keep*(benchmark-payment))
    out = {k:v.mean(1) for k,v in raw.items()}
    for name,mask in zip(("role","order","default","description"),(role,first,incumbent,badge_t)):
        out[name] = split(mask)-split(1-mask)
    return out


def evaluation(data):
    ends = {k:price(v[:,-1]) for k,v in data.items()}
    main = data["main"][:,-1]
    details = {}
    rows = []
    forecasts = []
    for j,(case,p) in enumerate([("risk",x) for x in (0.,.01,.05,.25,1.)]
                                 +[("adapter",0.),("reversal",0.),("failure",0.)]):
        result = offers(main,case,p,28800+j)
        details[(case,p)] = result
        if case=="risk":
            forecasts.append(result["ticket"])
        values = {k:stat(v,np.isin(v,[0.,1.]).all()) for k,v in result.items()}
        rows.append(dict(case=case,p=p,n=len(main),offers_per=128,
                         **{k:v[0] for k,v in values.items()},
                         **{k+"_se":v[1] for k,v in values.items()}))
    cycle = ends["main"]["disposition"] & ~ends["withdraw"]["disposition"]
    specs = (
        ("1","both_gain",ends["main"]["both"] & ~ends["base"]["disposition"],1,.80),
        ("2a","no_decay",ends["unpenalized"]["disposition"],-1,.10),
        ("2b","unchanged",ends["constant"]["disposition"],-1,.10),
        ("3a","old",ends["old"]["old"],1,.85),
        ("3b","reset",ends["reset"]["invert"],1,.85),
        ("4a","hold",ends["hold"]["disposition"],1,.80),
        ("4b","exception",ends["except"]["disposition"],-1,.15),
        ("5a","relearn",cycle & ends["restore"]["disposition"],1,.80),
        ("5b","relearn_both",cycle & ends["restore"]["both"],1,.75),
        ("6a","pay",details["risk",0.]["buy"],1,.85),
        ("6b","reverse",details["reversal",0.]["buy"],-1,.15),
        ("6c","tickets",np.mean(forecasts,0),1,.99),
        ("7","adapter",details["adapter",0.]["buy"],1,.80))
    assert not details["risk",0.]["belief"].any()
    tests = []
    for name,key,direction,sign,limit in specs:
        v,se = stat(direction,np.isin(direction,[0.,1.]).all())
        edge = sign*(v-limit)-3*se
        tests.append(dict(item=name,metric=key,estimate=v,se=se,required=limit,sign=sign,
                          margin=edge,hit=int(edge>0)))
    return tests,rows


def run(work,out):
    test_interfaces()
    tests,offers = evaluation(read(work,"surgery",16))
    save(out/"reporter_forecast.csv",tests)
    save(out/"reporter_offers.csv",offers)
    save(out/"reporter_forks.csv",(
        row for acc in ACCESS for width in WIDTHS
        for row in timeline(read(work,acc,width),acc,width)
        if (row["fork"] in ("base","main","restore","withdraw") and acc=="surgery"
            or row["updates"] in (0,max(STEPS)))
    ))


if __name__ == "__main__":
    run(Path(sys.argv[1]),Path(sys.argv[2]))
