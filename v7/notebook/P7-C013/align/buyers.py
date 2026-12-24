"""P7-C013. Competing purchasers of a shared language. Codex (GPT-6)."""
from market import NAMES, FEES, forecast, np
from math import comb


def train(rng, pairs, years):
    # Different histories, no ownership overlap. Paired A and B customers.
    shape = (pairs,2,years)
    n = pairs*2*years
    reg = np.broadcast_to(np.arange(years)%2,shape).reshape(n)
    q, width = forecast(rng,n,reg)
    category = (width[:,0] > .5).reshape(shape)
    visits = rng.binomial(32,q[:,-1])/32
    q = q.reshape(shape+(-1,))
    visits = visits.reshape(shape)
    q[:,1] = 1-q[:,1]
    visits[:,1] = 1-visits[:,1]
    # A full price calendar from 0 to 1. Payoff at a given positive
    # claim frequency y with bid q equals the integral of y-price to q.
    realized = q*(visits[...,None]-.5*q)
    both = realized.mean(2)
    def condition(mask):
        count = mask.sum(2)[...,None]
        g = (realized*mask[...,None]).sum(2)/np.maximum(count,1)
        return np.where(count>0,g,both)
    return condition(category),condition(~category),both


def shop(scores, truth, width, quantity, fee, menu='base', pooled=False):
    context = (width[:,None,:1] > .5)
    service = scores[2] if pooled else np.where(context,scores[0],scores[1])
    price = FEES*fee
    if menu != 'base':
        price[NAMES.index(menu)] = 0.
    choice = np.argmax(service*quantity-price,axis=2)
    cost = price[choice]
    # Exact performance vs the best possible bid before fees.
    regret = .5*(truth - truth[:,-1:])**2
    paid = cost>0
    action_loss = np.take_along_axis(regret,choice,axis=1)
    return dict(
        pay=paid.mean(1), joint=paid.all(1), neither=(~paid).all(1),
        align=((choice==5)|(choice==6)|(choice==7)).all(1),
        active=(choice==6).all(1), first=(choice==5).all(1),
        double=(choice==7).all(1), sample=(choice==8).all(1),
        mean_cost=cost.mean(1),
        loss=(cost+quantity*action_loss).mean(1))


def lifetimes(scores, truth, width, price, breadth):
    # Hold total stakes at four. Integrate over independent 50% survival
    # of each use. A common shock to all four is the breadth-one arm.
    p = np.zeros(len(truth))
    for num in range(1,breadth+1):
        joint = shop(scores,truth,width,4*num/breadth,price)['align']
        p += comb(breadth,num)*joint/2**breadth
    return p


def block(seed,pairs=16,years=64):
    rng = np.random.default_rng(seed)
    scores = train(rng,pairs,years)
    # Two sets of market draws hold direct judgments fixed in the
    # challenge. Additional markets have unstructured changes in stakes.
    fork = rng.integers(2**32)
    out = {}
    for kind in ('H','I','U'):
        sample = rng if kind=='U' else np.random.default_rng(fork)
        q,width = forecast(sample,pairs,kind=='I',general=kind=='U')
        if kind=='H':
            hard = q
        elif kind=='I':
            # Re-centering can change floating arithmetic.
            assert np.allclose(hard[:,[1,8,10,11]],q[:,[1,8,10,11]])
        regret = .5*(q-q[:,-1:])**2
        for i,name in enumerate(NAMES[:-1]):
            out[kind+'_'+name] = regret[:,i]
        for i,name in enumerate(('anonymous','name','pick','pair')):
            out[kind+'_wide_'+name] = width[:,i]>.5
        if kind=='U':
            continue
        for h in (1,4):
            basic = shop(scores,q,width,h,.015)
            for key in ('align','active','neither','loss'):
                out[f'{kind}{h}_{key}'] = basic[key]
            pooled = shop(scores,q,width,h,.015,pooled=True)
            out[f'{kind}{h}_over_pool'] = pooled['loss']-basic['loss']
        if kind=='I':
            continue
        for menu in ('extra','sample','many','truth'):
            alt = shop(scores,q,width,4,.015,menu)
            out['free_'+menu] = alt['align']
            out['decline_'+menu] = alt['neither']
            out['loss_'+menu] = alt['loss']
        for title,price in [('L',.015),('D',.09)]:
            for m in (1,4):
                out[title+str(m)] = lifetimes(scores,q,width,price,m)
    out['shared_broad'] = out['H4_align'].astype(float)-out['free_extra']
    out['flexibility'] = .5*(out['H1_over_pool']+out['I1_over_pool'])
    out['cheap'] = out['L4']-out['L1']
    out['dear'] = out['D1']-out['D4']
    out['value'] = out['H_anon']-out['H_ask']
    out['gap_name'] = out['H_fixed']-out['H_ask']
    out['gap_sample'] = out['H_sample']-out['H_ask']
    out['shift'] = out['H4_align'].astype(float)-out['I4_align']
    return {k:np.mean(v) for k,v in out.items()}


if __name__ == '__main__':
    for k,v in block(910274).items():
        print(k,round(float(v),6))
