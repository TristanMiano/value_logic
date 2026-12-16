"""A legal block, an internal reversal, a restoration, and a change of coordinates."""
from fit import load,torch,sys,np,Game
from atlas import Readings,siblings


@torch.no_grad()
def trace(src):
    g=Game()
    a=Readings(g)
    net=load(src,'free',91006)
    p,(x,y,z)=net(torch.from_numpy(g.x))
    print('score',net.head.weight,net.head.bias)
    print('unit 53',net.trunk[0].weight[53],net.trunk[0].bias[53])
    print('53 to 24',float(net.trunk[1].weight[24,53]),'24 to pair',net.trunk[2].weight[:,24])
    # Route 1: raw board to the two units. Route 2: edit L1:53 between the two moves.
    bs,I,J=siblings(g,2)
    option=a.Y[:,a.names.index('R.option7')]
    yes=option[J]!=option[I]
    root=bs[yes]
    i=np.where(option[I[yes]],J[yes],I[yes]) # block
    j=np.where(option[I[yes]],I[yes],J[yes])
    ids=np.r_[i,j]
    swap=x[ids].clone()
    swap[:,53]=x[np.r_[j,i],53]
    h2=net.step(swap,1)
    def tail(h2):
        m=net.step(h2,2)
        q=net.head(m).flatten().numpy()
        return m,q,q[:len(i)]-q[len(i):]
    h3,q,d=tail(h2)
    orig=p[i].numpy()-p[j].numpy()
    print('cases, reversal, true preference, correct to incorrect',
          len(i),sum(d*orig<0),sum(g.force[i]>g.force[j]),sum((g.force[i]>g.force[j])&(d<0)))
    named=[9,13,14,17,24,31]
    for subset in [[24],named,[u for u in range(32) if u not in named]]:
        h=h2.clone()
        h[:,subset]=y[ids][:,subset]
        _,r,e=tail(h)
        print('restore',len(subset),'reversal',sum(e*orig<0),
              'original, edited, restored mean margin',np.mean(orig),np.mean(d),np.mean(e))
    choices=np.flatnonzero((g.force[i]>g.force[j])&(d<0)&(orig>0))
    if len(choices):
        t=choices[0]
        print('parent',g.show(root[t]))
        for u in [t,t+len(i)]:
            b=ids[u]
            print(g.show(b),'force',g.force[b],'prices',g.pair[b],
                  'original',np.round([x[b,53],y[b,24],*z[b],p[b]],5),
                  'edit',np.round([swap[u,53],h2[u,24],*h3[u],q[u]],5))
    # Map each physical unit to a role. Rotate the interface and compensate in head.
    H=z.numpy().astype(float)
    for angle in [0,45]:
        theta=np.deg2rad(angle)
        sn=np.sin(theta)
        cs=np.cos(theta)
        R=np.array([[cs,-sn],[sn,cs]])
        A=H@R
        assert np.allclose(A@R.T,H)
        v=A@(R.T@net.head.weight.numpy().T)+float(net.head.bias)
        print('angle',angle,'score change from float32',abs(v[:,0]-p.numpy()).max())
        w,b,dev=a.nominate(A)
        col=np.arange(2)
        idx=max([col,col[::-1]],key=lambda x:dev[x,col].sum())
        print(idx,w[idx,col],b[idx,col],a.score(A,w,b,a.z)[idx,col])
    print('holdout raw unit 53 active in exactly these cases')
    for t in (0,1):
        r=x[g.test[option[g.test]==t],53].numpy()
        print(t,len(r),sum(r>0),r.min(),r.max())


if __name__=='__main__':
    trace(sys.argv[1])
