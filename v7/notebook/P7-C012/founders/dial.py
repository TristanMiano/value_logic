"""P7-C012 · Codex (GPT-6). Change a meter without changing the instrument."""
from beam import Judge, contracts, schedule, deepcopy, np, t


def initialize(seed,a,light,form='plain'):
    z=Judge(seed,a,light=light,kind='tanh' if form=='smooth' else 'relu')
    # All-zero column already present in bundle. The bias arm uses it.
    assert z.x[:,:,1].abs().max()==0.
    if form=='bias':
        z.x=z.x.clone()
        z.x[:,:,1]=1.
    z.career('one').career('both')
    return z


def change(z, mode, n=350, K=8):
    # For large and ordinary readings the physical lamp, private stakes
    # and delivery are identical. Only readout gain changes.
    idx=schedule("replace")
    x0,y0=z.x,z.y
    def prepare(quality,gain):
        x=x0[:,idx].clone()
        x[:,:,2:]*=quality
        y=quality*y0[:,idx]+(1.-quality)*z.light*x[:,:,0]
        if mode!='binary':
            x[:,:,0]*=gain
        if mode=='proportional':
            y+=(gain-1.)*z.light*x0[:,idx,0]
        return x,y
    if mode=='ordinary': inputs=[(1.,1),(1.,1)]
    elif mode=='small':inputs=[(1.,1),(1./K,1)]
    elif mode in ['wide','proportional']:inputs=[(1.,1),(1.,K)]
    elif mode in ['cross','binary']:inputs=[(1.,1),(1.,K),(1./K,1),(1./K,K)]
    else:raise KeyError(mode)
    x,y=zip(*(prepare(scale,gain) for scale,gain in inputs))
    z.x,z.y=t.cat(x,1),t.cat(y,1)
    z.career('replace',n,list(range(6*len(inputs))))
    with t.no_grad():
        gap=(z.values()-z.y).abs()
        worst=gap.amax(1)
        train=z.values().reshape(len(gap),-1,6)
        covered=(((train[:,:,3:]-train[:,:,:3])>.1)==(z.light>.1)).all(2).all(1)
        valid=(worst<.03)
        z.x,z.y=x0,y0
        low=z.values()[:,4]-z.values()[:,0]
        z.x=x0.clone()
        if mode!='binary':z.x[:,:,0]*=K
        high=z.values()[:,4]-z.values()[:,0]
        z.x=x0
    def array(x):return x.numpy().astype(float)
    if mode!='binary' and z.kind=='relu' and z.x[:,:,1].max()==0:
        assert abs(high-K*low).max()<1.e-5
    flip=(low<=.10)&(high>.10)
    clean=valid&covered
    recover=clean&((low>.10)==(z.light>.1))&((high>.10)==(z.light>.1))
    return {k:array(v) for k,v in dict(
        low=low,high=high,paid=low>.1,large=high>.1,flip=flip,clean=clean,
        match=clean&flip,fit=valid,work=covered,recover=recover,
        err=worst,low_ok=clean&((low>.10)==(z.light>.1))).items()}


def demo(seed,m=64):
    a=contracts(seed,m)
    for light in (0.,.20):
        for form in ['plain','bias','smooth']:
            z=initialize(seed+5000,a,light,form)
            for k in (['wide','cross','small','proportional','binary'] if form=='plain' else ['wide','cross']):
                r=change(deepcopy(z),k)
                print(light,form,k,*[round(float(r[key].mean()),4) for key in
                      ['low','high','paid','large','match','clean','recover','err']])
if __name__=='__main__':demo(919882)
