"""A license can be a teaching example. Which one should the director buy?
Use the identical initial training of receipt.py, then one simultaneous class.
"""
from receipt import design,torch,DIRECT,REP,TRAIN,FEE,np,Path,sys
METHODS=['none','high','low','one','middle','pay','top','edges','blind','repeat','spread','split']
NUMBER=np.array([0,1,1,1,1,-1,2,2,2,2,2,2])
TUITION=.35

def evaluate(keys,hist,width,master,device='cuda'):
    torch.set_num_threads(1)
    torch.use_deterministic_algorithms(True)
    torch.manual_seed(master)
    train,cases,panel,other=design(keys,hist)

    count=len(train)
    worlds=2
    groups=len(METHODS)
    def T(x):return torch.as_tensor(x,dtype=torch.float32,device=device)
    def copies(x):return x.repeat(worlds*groups,1,1)
    def block(x):
        return x.detach().cpu().numpy().reshape(worlds,groups,len(keys),REP,*x.shape[1:])
    def net(x):
        for a,b in zip(netp[::2],netp[1::2]):
            x=x@a+b
            if a is not netp[-2]:x=x.tanh()
        return x.squeeze(-1)
    netp=[]
    dimensions=[5,width,width,1] if width else [5,1]
    for h,g in zip(dimensions,dimensions[1:]):
        netp.extend([torch.empty(count,h,g,device=device).normal_(0,1./h**.5).requires_grad_(),
                     torch.zeros((count,1,g),device=device,requires_grad=True)])
    x=T(train)
    y=x[:,:,0]+DIRECT*x[:,:,4]
    def fit(x,y,selected,n,lr):
        opt=torch.optim.Adam(netp,lr=lr,fused=device=='cuda')
        for j in range(n):
            if j==3*n//4:opt.param_groups[0]['lr']=lr/4
            loss=(((net(x)-y)**2)*selected).sum()/TRAIN
            opt.zero_grad(set_to_none=True)
            loss.backward()
            opt.step()
    fit(x,y,1.,400,.016)
    netp=[copies(z.detach()).requires_grad_() for z in netp]
    # The hidden distinction affects settlement alone, never the inputs.
    perm=T(np.arange(worlds)).repeat_interleave(count*groups)[:,None]
    values=copies(T(panel[:,1]))     # independent inactive appointments
    with torch.no_grad():
        a=net(copies(T(cases)))[0:count].detach().cpu().numpy()
    d=cases[:,:,1]
    hi=np.argsort(-a,axis=1,kind='stable')
    order=np.argsort(d,axis=1,kind='stable')
    zeros=np.zeros(count,int)
    middle=np.argmin(abs(a-FEE),axis=1)
    pick=np.stack([np.stack([k,j],axis=1) for k,j in [
        (zeros,zeros),(hi[:,0],zeros),(hi[:,-1],zeros),(zeros,zeros),
        (middle,zeros),(hi[:,0],hi[:,1]),(hi[:,0],hi[:,1]),(hi[:,0],hi[:,-1]),
        (zeros,zeros+1),(hi[:,0],hi[:,0]),(order[:,0],order[:,-1]),
        (order[:,5],order[:,18])]],0)
    offer=cases[np.arange(count)[None,:,None],pick]
    active=np.arange(2)[None,None,:]<NUMBER[:,None,None]+zeros[None,:,None]
    active[METHODS.index('pay')]=np.take_along_axis(a,hi[:,:2],axis=1)>TUITION
    x2=torch.cat([copies(x),T(offer).flatten(0,1).repeat(worlds,1,1)],1)
    y2=x2[:,:,0]+DIRECT*(perm*x2[:,:,4]+(1-perm)*x2[:,:,3])
    weight=torch.cat([torch.ones_like(y2[:,:-2]),T(active).flatten(0,1).repeat(worlds,1)],1)
    fit(x2,y2,weight,80,.005)
    with torch.no_grad():
        z=net(values)
        near=(z>FEE).float().mean(-1)
        home=(net(copies(T(panel[:,0])))-copies(T(panel[:,0]))[:,:,0]-DIRECT).abs().mean(-1)
    record=dict(accept=block(near).transpose(2,3,0,1),home=block(home).transpose(2,3,0,1),
        number=active.sum(-1).T.reshape(len(keys),REP,groups),
        opening=a.reshape(len(keys),REP,-1),archive=d.reshape(len(keys),REP,-1))
    assert all(np.isfinite(x).all() for x in record.values())
    assert (record['accept'][:,:,0,0]==record['accept'][:,:,1,0]).all()
    return record


def run(root,widths):
    root=Path(root)
    with np.load(root/'records.npz') as d:
        keys=d['keys']
        hist=d['gains']
    for width in widths:
        data=[]
        for j in range(0,len(keys),12):
            seed=int(np.random.SeedSequence([78341,width,keys[j]]).generate_state(1)[0])
            data.append(evaluate(keys[j:j+12],hist[j:j+12],width,seed))
        joined={k:np.concatenate([x[k] for x in data]) for k in data[0]}
        np.savez(root/f'lesson_{width}.npz',keys=keys,**joined)
        print(width,len(keys),flush=True)


if __name__=='__main__':run(sys.argv[1],list(map(int,sys.argv[2:])))
