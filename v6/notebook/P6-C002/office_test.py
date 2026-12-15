"""Test unfamiliar combinations, paid access, posterior transplantation and repair."""
from office import *


def calibration(net,rng,n=4096):
    x,truth,*_=examples(rng,n)
    m=latent(net,x)
    x0=m.mean(0)
    # The primary intervention uses only the network's own two guard prices.
    estimates=issue(net,x)
    centered=m-x0
    average=estimates.mean(0)
    projection=np.linalg.lstsq(centered,estimates-average,rcond=1.e-7)[0]
    back=np.linalg.lstsq(centered@projection,centered,rcond=1.e-7)[0]
    # External diagnostic receives the true earlier contract means.
    labels=truth.mean(0)
    external=np.linalg.lstsq(centered,truth-labels,rcond=1.e-7)[0]
    return x0,projection,back,average,external,labels


def transplant(net,cal,rng,test):
    a,b,U,c,h,fee=test
    a2,b2=logical_data(rng,len(a))[:2]
    f=lambda x,y:np.column_stack([x[:,0],y[:,1]])
    # The physical event rates for each reply can vary separately.
    src=record(a,b,U)
    donor=record(a2,b2,U)
    goal=record(f(a2,a),f(b2,b),U)
    truth=expected(f(a2,a),f(b2,b),U)
    x0,projection,back,avg,external,labels=cal
    hr,hd=latent(net,src),latent(net,donor)
    original,original_price=act(net,src,c,h)
    target,target_price=act(net,goal,c,h)
    dx=(hd-hr)@projection
    new=hr+(dx*[1,0])@back
    control=hr+(dx*[0,1])@back
    edited,quote=act(net,src,c,h,new)
    ctrl,other=act(net,src,c,h,control)
    measure=lambda y,p:settle(truth,c,h,y,p,fee)['profit']
    original_task=expected(a,b,U)
    pred=(hr-x0)@external+labels
    internal=(hr-x0)@projection+avg
    moved=np.linalg.norm(new-hr,axis=1)
    against=np.linalg.norm(control-hr,axis=1)
    return dict(external=np.abs(pred-original_task).mean(),
        linear_self=np.abs(internal-original_task).mean(),
        base_swap=measure(original,original_price),
        swap=measure(edited,quote),control=measure(ctrl,other),
        natural=measure(target,target_price),
        swap_err=np.abs(edited-target).mean(),
        swap_moved=np.abs(edited[:,0]-target[:,0]).mean(),
        swap_fixed=np.abs(edited[:,1]-target[:,1]).mean(),
        natural_moved=np.abs(original[:,0]-target[:,0]).mean(),
        swap_price=np.abs(quote-target_price).mean(),
        original_price=np.abs(original_price-target_price).mean(),
        amount=moved.mean(),control_amount=against.mean())


def compositions(net,rng,n=4096):
    # A balanced tree of four then eight leaves, no rounding between calls.
    probs=rng.beta(.61,.61,(n,8,2))
    exact=probs
    guess=probs
    out={}
    for depth in [1,2,3]:
        k=guess.shape[1]//2
        tables=np.array([TABLES[g] for g in rng.choice(['AND','OR','XOR','NAND','IMPLIES'],n*k)])
        x,y=guess[:,::2].reshape(-1,2),guess[:,1::2].reshape(-1,2)
        guess=issue(net,record(x,y,tables)).reshape(n,k,2)
        a,b=exact[:,::2].reshape(-1,2),exact[:,1::2].reshape(-1,2)
        exact=expected(a,b,tables).reshape(n,k,2)
        out['depth'+str(depth)]=np.abs(guess-exact).mean()
        out['uniform'+str(depth)]=.5*np.mean((guess-exact)**2)
    # All deterministic joint reply assignments for four independent leaves.
    bits=np.array(list(product([0.,1.],repeat=8))).reshape(256,4,2)
    for gate in ('XOR','AND','NAND'):
        truth,readout=bits,bits
        for d in [1,2]:
            k=readout.shape[1]//2
            a,b=truth[:,::2].reshape(-1,2),truth[:,1::2].reshape(-1,2)
            A,B=readout[:,::2].reshape(-1,2),readout[:,1::2].reshape(-1,2)
            U=np.tile(TABLES[gate],(len(a),1))
            truth=expected(a,b,U).reshape(len(bits),k,2)
            readout=issue(net,record(A,B,U)).reshape(len(bits),k,2)
        out['truth_'+gate]=np.mean(abs(readout-truth)>=.5)
    return out


def dependence(net):
    # Either identical or opposite bits under the hidden type.
    # The old reports do not tell which. A branch-specific record does.
    a=np.full((2,2),.5)
    b=np.array([[1.,0.],[0.,1.]])
    U=np.tile(TABLES['AND'],(2,1))
    c=np.full((2,2),.25)
    h=np.zeros((2,1))
    fee=np.full(2,.04)
    truth=.5*b
    out={}
    for name,other in [('blind',a),('fix',b)]:
        rates,purchase=act(net,record(a,other,U),c,h)
        d=settle(truth,c,h,rates,purchase,fee)
        out['depend_'+name]=d['profit']
        out['depend_buy_'+name]=d['buy']
        out['depend_error_'+name]=d['mae']
    return out


def evaluate_model(net,seed,n=4096):
    rng=np.random.default_rng(seed+77777)
    tests=logical_data(rng,n)
    a,b,U,c,h,fee=tests
    x=record(a,b,U)
    y=expected(a,b,U)
    rates,book=act(net,x,c,h)
    out=settle(y,c,h,rates,book,fee)
    # Decompose value of learning the booking decision from the unobserved
    # counterfactual price when both posteriors are inferred externally.
    computed=expense(rates,c,h)
    external=settle(y,c,h,rates,computed,fee)
    out['plan_ext']=external['profit']
    out['price_ext']=external['priceerr']
    out['plan_disagree']=np.mean((book>fee)!=(computed>fee))
    out['orientation']=out['profit']-settle(y,c,h,rates[:,::-1],book,fee)['profit']
    gate=truth_test(net)
    out.update(total=sum(z[0] for z in gate.values()),
               worst=max(z[1] for z in gate.values()))
    out.update({'err_'+k:v[0] for k,v in gate.items()})
    out.update(compositions(net,rng,n))
    out.update(dependence(net))
    # Use identical post-test random draws across models with a comparable memory.
    if net.kind in ('price','many','same'):
        cal=calibration(net,rng,n)
        out.update(transplant(net,cal,rng,tests))
    return out
