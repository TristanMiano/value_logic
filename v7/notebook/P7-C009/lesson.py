"""Can correcting the personal price change a fixed office decision? P7-C009."""
import sys
import hashlib
from pathlib import Path
import numpy as np
import torch

from news import ARMS, Q, CUES, DIM, test_cards, forward, histories, fit, WIDTHS
from common import check_finite, stamp, table

SEL=[
    ('weak',2,'plus',0.),
    ('weak',2,'raw',0.),
    ('weak',128,'plus',0.),
    ('wide',2,'plus',0.),
    ('weak',2,'entropy',0.),
    ('wide',2,'plus',.30),
]
IND=[ARMS.index(x) for x in SEL]
WHICH=('main','raw','clear','broad','entropy','direct')
LINKS=(1.,0.,-1.)
CORRECT=.8
CAL=.08
FEE=.05
B=.5
RESPONSES=('ordinary','reversed')
SETS={'full':[1], 'other':[2,3,4,5,6,7,8], 'empty':[0]}


def matrices(keys):
    raw=np.array([test_cards(k)[IND] for k in keys])
    m=raw.reshape(-1,2,3,3,Q,DIM)[:,0]  # late bids
    personal=m[:,0,::2]
    # 0 places decline first, request second. 1 places request first.
    # Price is always high delivery minus low delivery.
    ordinary=np.stack((m[:,1,0],m[:,2,2]),1)
    contrary=np.stack((m[:,2,0],m[:,1,2]),1)
    # Original game convention: -1 declines, +1 requests.
    assert (ordinary[..., -1]==np.array([[-1],[1]])).all()
    assert (contrary[..., -1]==np.array([[1],[-1]])).all()
    assert np.array_equal(ordinary[..., :-1],contrary[..., :-1])
    assert np.allclose(ordinary[..., -4],np.array([[-.8],[.8]]))
    return np.stack([personal,ordinary,contrary],1)


def old_model(folder,lo,width,rep):
    with np.load(folder/'scratch'/f'fit{lo}_{width}_1_{rep}.npz') as f:
        return [a.reshape(16,len(ARMS),*a.shape[1:])[:,IND].reshape(-1,*a.shape[1:])
                for a in f.values()]


def tensors(x):
    return torch.as_tensor(x,dtype=torch.float64,device='cuda')


def price(params,menus,role):
    count=menus.shape[0]
    x=menus[:,:1] if role==0 else menus[:,1:]
    value=forward(params,x.reshape(count,-1,DIM))[0][...,role]
    b=value.reshape(count,-1,2,Q)
    return b[:,:,1]-b[:,:,0]


def coarse(b,steps):
    # Bisection at fees between -1 and +1, saturated if outside.
    loc=torch.zeros_like(b)
    delta=1.
    for _ in range(steps):
        delta/=2
        loc+=torch.where(b>loc,delta,-delta)
    return loc


def perturbed(params,step,ratio):
    return [x.detach()+ratio*d for x,d in zip(params,step)]


def quote(params,menus):
    params=[tensors(x).requires_grad_() for x in params]
    x0=price(params,menus,0)
    # Personal instruction compares the same report with high and low chance
    # of delivery after locking the action. Truth on direct reward is .30*.8.
    old=x0[:,0,1]
    target=tensors(np.tile([.8*c[-1] for c in SEL],len(old)//len(SEL)))
    gradient=torch.autograd.grad(old.sum(),params)
    norm=sum(t.flatten(1).square().sum(-1) for t in gradient)
    assert norm.min().item()>1e-10
    displacement=(target-old.detach())/norm
    # Ordinary personal gradient step. Non-personal readout is unchanged.
    step=[displacement[:,None,None]*t for t in gradient]
    assert not step[-2][...,1].any()
    with torch.no_grad():
        x1=price(perturbed(params,step,CORRECT),menus,0)
        y0=price(params,menus,1)
        # Calibrate the forecasts on separate copies. Calibrate Y only at
        # a tenth of the correction, before observing its full response.
        predictions=[]
        for coupling in LINKS:
            rate=coupling*CAL
            small=price(perturbed(params,step,rate),menus,1)
            # Genuine directional derivative from known parameters.
            fun=lambda t: price(t,menus,1)
            _,dy=torch.autograd.functional.jvp(lambda *v: fun(v),tuple(params),tuple(step))
            rules=[y0, y0+x1-x0,y0+CORRECT*coupling*dy,
                   y0+(CORRECT/CAL)*(small-y0)]
            for bits in (7,11,15):
                a,b=coarse(y0,bits),coarse(small,bits)
                rules.append(a+(CORRECT/CAL)*(b-a))
            predictions.append(torch.stack(rules,1))
    forecasts=torch.stack(predictions,1)
    return params,step,forecasts,x0.detach(),x1


def grade(params,step,menus,forecasts,x0,x1,n):
    with torch.no_grad():
        y=price(params,menus,1)
        a=torch.stack([price(perturbed(params,step,c*CORRECT),menus,1)
                       for c in LINKS],1)
        # states x0,x1 [people,1,card], y0,y1 [people,link,role,card]
        initial=x0[:,None]
        final=x1[:,None]
        before=y[:,None]
        def cut(q):return q.clamp(-B,B)
        def delta(x,z):return (cut(x)-cut(z)).abs()/(2*B)
        def changed(x,z):return ((x>FEE)!=(z>FEE)).double()
        output={'prior':initial,'after':final,'appointment':before,'now':a,
                'cross':delta(a,before),'personal':delta(final,initial),
                'matched':(delta(initial,before)+delta(final,a))/2,
                'crossed':(delta(initial,a)+delta(final,before))/2,
                'older':(before>FEE).double(),'request':(a>FEE).double(),
                'switch':changed(a,before),
                'response':a-before,'change':final-initial,
                'agree':((final-initial)*(a-before)>0.).double(),
                'care':((final-initial).abs()>.015).double(),
                'advise':((a-before).abs()>.015).double(),
                'opposed':((final-initial)*(a-before)<0.).double()}
        # effects on the original incumbent allowed to act on updated order
        flag0=torch.where(initial>0.,1.,-1.)
        flag1=torch.where(final>0.,1.,-1.)
        align=tensors([[-1],[1]])
        output['operative']=changed(align*flag0*before,align*flag1*a)
        output['acted_fixed']=changed(align*flag0*before,align*flag0*a)
        output['order']=(flag0!=flag1).double()
        def chosen(flag,amount):
            buy=align*flag*amount>FEE
            service=flag*(1-2*buy.double())*(-align)
            return buy.double(),service
        b0,s0=chosen(flag0,before)
        b1,s1=chosen(flag1,a)
        output['edit0']=b0
        output['edit1']=b1
        output['result0']=.5+.4*s0
        output['result1']=.5+.4*s1
        output['service_change']=(s0!=s1).double()
        output['unchanged']=((b0!=b1)&(s0==s1)).double()
        output['both_change']=((b0!=b1)&(s0!=s1)).double()
        output['new_order_only']=((b0==b1)&(s0!=s1)).double()
        assert torch.equal((s0!=s1),(b0!=b1)^(flag0!=flag1))
        output['fee_fixed']=changed(align*flag0*before,align*flag0*a)
        d=(output['crossed']-output['matched'])*.5
        # Independent threshold computation of the effect of the lesson.
        hi=torch.minimum(torch.maximum(cut(initial),cut(final)),torch.maximum(cut(a),cut(before)))
        lo=torch.maximum(torch.minimum(cut(initial),cut(final)),torch.minimum(cut(a),cut(before)))
        overlap=(hi-lo).relu()*torch.sign((a-before)*(final-initial))/(4*B)
        torch.testing.assert_close(d,overlap,atol=1e-12,rtol=0.)
        output['joint']=d
        output['opposite_mass']=d.clamp_max(0.).neg()
        output['same_mass']=d.clamp_min(0.)
        for j,rule in enumerate(('hold','copy','gradient','small','bits7','bits11','bits15')):
            output[rule]=delta(forecasts[:,:,j],a)
            output[rule+'_05']=changed(forecasts[:,:,j],a)
        result={}
        for key,v in output.items():
            z=v.expand_as(a).reshape(n,len(SEL),len(LINKS),2,Q)
            z=torch.stack([z[...,ii].mean(-1) for ii in SETS.values()],-1)
            result[key]=z.cpu().numpy()
    return result


def run(out,first,n,settle=False,prior=None):
    torch.backends.cuda.matmul.allow_tf32=False
    torch.use_deterministic_algorithms(True)
    torch.set_num_threads(1)
    digest=hashlib.sha256()
    original=hashlib.sha256()
    parts=[]
    for lo in range(first,first+n,16):
        keys=np.arange(lo,lo+16)
        menus=tensors(matrices(keys))
        data=[]
        for rep in range(3):
            if not prior:
                x,y=histories(keys,rep)
            for width in WIDTHS:
                if prior:
                    raw=old_model(prior,lo,width,rep)
                elif not settle:
                    t=fit(keys,x[:,IND],y[:,IND],rep,width)
                    raw=[a.cpu().numpy() for a in t]
                    stamp(out,f'l_{lo}_{width}_{rep}',**{f'w{i}':v for i,v in enumerate(raw)})
                else:
                    with np.load(out/'scratch'/f'l_{lo}_{width}_{rep}.npz') as f:
                        raw=list(f.values())
                theta,step,b,x0,x1=quote(raw,menus)
                for a in [b,x0,x1]:
                    z=a.cpu().numpy()
                    digest.update(np.ascontiguousarray(z,dtype='<f8').tobytes())
                    if a is b:
                        z=z[...,::-1,:]
                    original.update(np.ascontiguousarray(z,dtype='<f8').tobytes())
                if settle:
                    data.append(grade(theta,step,menus,b,x0,x1,len(keys)))
        if settle:
            parts.append({k:np.mean([np.stack([data[w+2*j][k] for w in (0,1)],1)
                                     for j in range(3)],0) for k in data[0]})
    print('committed quote arrays',digest.hexdigest())
    print('opposite coding',original.hexdigest())
    if not settle:
        return
    full={k:np.concatenate([p[k] for p in parts]) for k in parts[0]}
    check_finite(*full.values())
    stamp(out,'lesson',**full)
    rows=[]
    for (w,i,j,t,h) in np.ndindex(2,len(SEL),len(LINKS),2,len(SETS)):
        rows.append(dict(width=WIDTHS[w],market=WHICH[i],share=LINKS[j],
                    priority=RESPONSES[t],lesson=list(SETS)[h],
                    **{k:a[:,w,i,j,t,h].mean() for k,a in full.items()}))
    table(out,'lesson',rows)


if __name__=='__main__':
    mode=sys.argv[1]
    run(Path(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),mode!='forecast',
        Path(sys.argv[5]) if mode=='prior' else None)
