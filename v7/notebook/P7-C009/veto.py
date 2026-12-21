"""P7-C009. Privately paying to preserve a known error, by mandate and remedy."""
from pathlib import Path
import sys
import numpy as np
import torch
from lesson import tensors, matrices, IND
from match import match
from news import DIM, Q, WIDTHS, design, benefit, fit, test_cards, histories, CUES
from common import grade, stamp, table, check_finite

LATE=(.005,.05,.50)
FEE=.001
OBJECT=.45
RULE=.004
ORDERS=('win','receipt','preserve')
PAIRS=(8,512,'exact')


def trial(keys,w,j,x,y,cards,old,true):
    params=fit(keys,x[:,[IND[0]]],y[:,[IND[0]]],j,w,steps=200)
    info,before,after,corrected=match(params,cards,old,true,offer_details=True)
    assert info['fitted'].min()==1
    def arr(a):
        return a.detach().cpu().numpy()
    original=arr(info['old'])
    revised=arr(corrected)
    np.testing.assert_allclose(revised,.5*original,atol=1e-7,rtol=0.)
    a,b=(np.clip(arr(v),-.5,.5) for v in (before,after))
    g=arr(true)
    recorded=np.stack([np.random.default_rng([k,w,j,17452]).random((512,Q)) for k in keys])
    # Paired common uniforms for .1 and .9 delivery, using their marginal
    # win probabilities. The committee learns the gain from both records.
    high=recorded<(.5+g[:,None]*.9/.8)
    low=recorded<(.5+g[:,None]*.1/.8)
    pair=high.astype(float)-low
    def gross(x1,x2,value):
        return (x1-x2)*(value-(x1+x2)/2)
    def early(gain):
        return gross(a,b,gain).mean(-1)
    u,v=(np.clip(v,-.5,.5) for v in (original,revised))
    diff=.8*(u-v)
    loss=gross(u,v,0.)
    assert (loss<=0.).all()
    np.testing.assert_allclose(early(g),arr(info['all_live']),atol=1e-12,rtol=0.)
    return dict(x=original,y=revised,delivery=diff,late=loss,early=early(g),
                short=early(pair[:,:8].mean(1)),long=early(pair.mean(1)))


def buyers(start,n):
    # Output fields have shape [world, history, width].
    parts=[]
    for lo in range(start,start+n,32):
        keys=np.arange(lo,lo+32)
        cards=tensors(matrices(keys)[::len(IND)])
        old=tensors(np.stack([test_cards(k)[IND[0]] for k in keys])).reshape(32,2,3,3,Q,DIM)
        true=tensors(np.stack([.8*benefit(CUES,design(k)) for k in keys]))
        runs=[]
        for j in range(3):
            x,y=histories(keys,j)
            for w in WIDTHS:
                runs.append(trial(keys,w,j,x,y,cards,old,true))
        parts.append({k:np.stack([z[k] for z in runs],axis=-1).reshape(32,3,2) for k in runs[0]})
    return {k:np.concatenate([z[k] for z in parts]) for k in parts[0]}


def compare(data,order,r,scope,pairs=512,fee=FEE):
    payment=OBJECT if order=='receipt' else 0.
    keep=RULE if order=='preserve' else 0.
    foregone=data['late']+payment*data['delivery']
    extra=r*foregone+keep
    def gross(field):
        return extra if scope=='local' else extra+(1-r)*data[field]
    price=gross('early')
    net=price-fee
    estimate=gross({8:'short',512:'long','exact':'early'}[pairs])
    veto=estimate>fee
    if scope=='local' and order=='win':
        assert not veto.any()
    return dict(veto=veto,bid=estimate,oracle=price,miss=veto!=(net>0),saving=net*veto,
                regret=net.clip(min=0)-net*veto,late_dominates=veto&(data['late']<0),
                get_more=veto&(data['delivery']>0),get_less=veto&(data['delivery']<0),
                exposure_delta=r*veto*data['delivery'])


def run(out,start,n):
    assert n%32==0
    torch.backends.cuda.matmul.allow_tf32=False
    torch.use_deterministic_algorithms(True)
    torch.set_num_threads(1)
    data=buyers(start,n)
    check_finite(*data.values())
    stamp(out,'veto',**data)
    table(out,'veto_panel',[
        dict(key=start+i,history=j,width=WIDTHS[k],**{p:a[i,j,k] for p,a in data.items()})
        for i,j,k in np.ndindex(data['late'].shape)])
    rows=[]
    for order in ORDERS:
        for scope in ('bundle','local'):
            for fee in (0.,.0001,FEE,.003,.005):
                for r in LATE:
                    for p in PAIRS:
                        a=compare(data,order,r,scope,p,fee)
                        rows.append(dict(mandate=order,choice=scope,fee=fee,r=r,pairs=p,
                                         **{k:s.mean() for k,s in a.items()}))
    table(out,'veto',rows)
    vals=compare(data,'win',.05,'bundle')
    def local(order,r):
        return compare(data,order,r,'local')['veto']
    checks=[
        ('pay',vals['veto'],'>',.55),
        ('lock',vals['veto']*1.-compare(data,'win',.5,'bundle')['veto'],'>',.45),
        ('late_good',vals['late_dominates'],'>',.50),
        ('save',vals['saving'],'>',.001),
        ('panel',compare(data,'win',.05,'bundle',8)['regret']-vals['regret'],'>',.0002),
        ('miss',vals['miss'],'<',.05),
        ('receipt_use',local('receipt',.50),'>',.70),
        ('receipt_rare',local('receipt',.005),'<',.05),
        ('rule_rare',local('preserve',.005),'>',.95),
        ('rule_use',local('preserve',.50),'<',.30)]
    grade(out,'veto_tests',[(k,v.mean((1,2)),d,t) for k,v,d,t in checks],np.arange(start,start+n))


if __name__=='__main__':
    run(Path(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]))
