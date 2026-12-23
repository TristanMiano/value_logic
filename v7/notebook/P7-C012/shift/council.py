"""P7-C012 · Codex (GPT-6). Judgment transfer when every teacher changes."""
from counsel import performance, cash, read, N, norm, counts, learn, np
from counsel import pairbid, spread, TURN, POS, NEG, INC, MAP


def agree(change):
    # Axes are world, teacher, site. No known stable teacher or site.
    # Row alignment relative to teacher 0 uses only the three profiles.
    offset=np.median(change-change[:,0:1,:],axis=2,keepdims=True)
    aligned=np.median(change-offset,axis=1)
    unaligned=np.median(change,axis=1)
    pair=np.median(change[:,:,POS]-change[:,:,NEG],axis=1)
    relative=np.median(change[:,:,None,:]-change[:,None,:,:],axis=3)
    raw=change[:,:,None,POS]-change[:,None,:,NEG]-relative[:,:,:,None]
    robust=np.median(np.median(raw,axis=2),axis=1)
    return dict(align=aligned,uncentered=unaligned,average=change.mean(1),
                single=change[:,0],pairs=pair@MAP.T),pair,robust


def logodds(x):
    return x@INC.T


def test(seed,m=32,n=8192):
    r=np.random.default_rng(seed)
    draw=lambda:np.exp(r.uniform(-.85,.85,(m,N)))
    p=norm(draw())
    q=norm(draw())
    g=draw()
    h=r.uniform(1.,2.,(m,1))
    b=np.stack([draw() for _ in range(3)],1)
    positions=np.argsort(r.random((m,N)),axis=1)[:,:3]
    sign=r.choice([-1.,1.],size=(m,3,1))
    # Each teacher changes one stake. Also vary sign agreement independently.
    mark=np.eye(N)[positions]
    separate=1.7*sign*mark
    common=1.7*sign[:,0:1]*mark[:,0:1]
    uniform=1.7*sign[:,0:1]*mark
    # Common data. No gain in record count from a committee.
    old,rot,live=[norm(counts(r,t,n)) for t in [p,p@TURN,q]]
    owner=[g*old**h,g*rot**h,g*norm(counts(r,q,192))**h]
    mass=lambda x:x.reshape(-1,N)
    def separate_traffic(t):
        return np.stack([norm(counts(r,t,n)) for _ in range(3)],1)
    pay=np.concatenate(owner+[mass(b*z[:,None,:]**2) for z in [old,rot]]+
                       [mass(b*np.exp(d)*live[:,None,:]**2)
                        for d in [separate,common,0.,uniform]]+
                       [mass(b*separate_traffic(v)**2*np.exp(d))
                        for v,d in [(p,0.),(p@TURN,0.),(q,separate)]])
    y,_=learn(seed+2800362,pay)
    a,u,l=np.split(y[:3*m],3)
    home,turn,sep,all3,intact,equal,ih,it,iq=np.split(y[3*m:],9)
    base,back=[read(x)[0] for x in [a,u]]
    dx=(read(turn)[0]-read(home)[0]).reshape(m,3,N)
    dz=back-base
    ratio=((dx*dz[:,None,:]).sum((1,2))/np.maximum(1.e-9,(dx*dx).sum((1,2)))).clip(.25,2.)
    acts={'own':l,'full':pairbid(g*q**h),'records':pairbid(g*live**h)}
    def method(key,z,baseline=home,coeff=ratio):
        x=(read(z)[0]-read(baseline)[0]).reshape(m,3,N)
        proposals,pair,robust=agree(x)
        for k,v in proposals.items():
            acts[key+k]=pairbid(norm(spread(base+v*coeff[:,None])))
        for label,val in [('direct',pair),('sharp',robust)]:
            acts[key+label]=1./(1.+np.exp(-(logodds(base)+val*coeff[:,None])))
        if key=='s_':
            for i in range(1,3):
                acts[key+str(i)]=pairbid(norm(spread(base+x[:,i]*ratio[:,None])))
    method('s_',sep)
    method('c_',all3)
    method('o_',intact)
    method('u_',equal)
    idx=(read(it)[0]-read(ih)[0]).reshape(m,3,N)
    ir=((idx*dz[:,None,:]).sum((1,2))/np.maximum(1.e-9,(idx*idx).sum((1,2)))).clip(.25,2.)
    method('i_',iq,ih,ir)
    names=list(acts)
    menu=np.stack(list(acts.values()),1)
    value=performance(menu,norm(g*q**h))
    full=value[:,names.index('full')]
    out={}
    for i,k in enumerate(names):
        out[k]=full-value[:,i]
        out['price_'+k]=abs(menu[:,i]-acts['full']).mean(1)
        out['worst_'+k]=abs(menu[:,i]-acts['full']).max(1)
    out['retrospective']=np.minimum.reduce([out[k] for k in ['s_single','s_1','s_2']])
    out['beat_all']=out['retrospective']>out['s_align']
    out['strong']=out['worst_s_align']<.075
    out['fragile']=out['worst_s_direct']>.15
    out['coincident']=out['strong']&out['fragile']
    out['worse']=out['c_align']>out['own']
    out['slope_error']=abs(ratio-h[:,0]/2)
    # An office may license the adviser system or keep the local worker.
    # Compare the same table of observed receipts for every purchase.
    view,_=cash(r,q,g*q**(h-1),np.ones_like(g),menu,n=16384)
    for k in ['s_align','s_single','s_direct','s_pairs','s_uncentered','s_sharp',
              'c_align','s_average','o_align','records','u_align','i_align','i_sharp']:
        keep=names.index('own')
        j=names.index(k)
        fee=.00045
        buy=view[:,j]-view[:,keep]>fee
        gain=value[:,j]-value[:,keep]-fee
        out['buy_'+k]=buy
        out['gain_'+k]=buy*gain
        out['bad_'+k]=buy&(gain<0.)
    out['reversal']=out['buy_s_align']&(~out['buy_c_align'])
    out['fixed_sign']=out['buy_u_align']&(~out['buy_c_align'])
    return out


if __name__=='__main__':
    for k,v in test(77219,72).items():
        if not k.startswith(('price','worst','bad','o_','c_')):print(k,round(v.mean(),6))
