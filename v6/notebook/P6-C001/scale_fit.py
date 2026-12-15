"""Old purchase training with a nonlinear instrument and a common shift.
Only the extra-label control receives answers on independent triples.
"""
from reports import np, rng, axes, checking
from purchase_test import twins

ARMS=("pairs","group","shift","both","pair_aug","true","sum","raw","swap")

def data(v):
    common=v.mean(-1,keepdims=True)
    return common+np.arcsinh(v-common)

def instr(v,seed):
    return data(v)@axes(seed)

def train_scale(seed,steps=2048,width=32,batch=96,rate=.004,block=64,penalty=1.):
    import torch as t
    t.set_num_threads(1)
    assert steps%block==0
    params=[]
    g=rng(seed,934)
    def init(n,m):
        def one(shape):
            w=g.uniform(-1,1,shape)/np.sqrt(n)
            u=t.tensor(np.stack([w]*len(ARMS)),dtype=t.float32)
            params.append(u.requires_grad_())
            return u
        return one((n,m)),one((1,m))
    join_params=init(4,width)+init(width,2)
    read_params=init(2,width)+init(width,1)
    enc_params=init(2,width)+init(width,2)
    def net(v,p):
        a,b,c,d=p
        return t.bmm(t.relu(t.bmm(v,a)+b),c)+d
    def flag(which):
        return t.tensor([name in which for name in ARMS])[:,None,None]
    use_sum=flag(("sum","raw"))
    use_map=flag(("sum",))
    def merge(a,b):
        u=net(t.cat((a,b),2),join_params)
        return t.where(use_sum,a+b,u)
    def head(v):
        return net(v,read_params).squeeze(-1)
    def mask(*names):
        return flag(names).float().view(-1)
    m_reg=mask("group","both","pair_aug")
    m_cost=mask("shift","both")
    m_true=mask("true")
    m_swap=mask("swap")
    m_aug=mask("pair_aug")
    opt=t.optim.Adam(params,lr=rate)
    for k in range(steps):
        if k%block==0:
            opt.param_groups[0]["lr"]=rate*min(1.,.1+2*(steps-k)/steps)
            g=rng(seed,1350+k//block)
            x=g.normal(scale=1.65,size=(block,batch,3,2))
            a,b,c=x.transpose(2,0,1,3)
            sh=g.normal(scale=1.45,size=(block,batch,1))*np.ones(2)
            v=np.stack([a,b,c,a-sh,sh,b+sh],axis=2)
            values=t.tensor(instr(v,seed),dtype=t.float32)
            targets=t.tensor(np.stack([checking(y)>.25 for y in (a,a+b,a+b+c)],axis=2),
                             dtype=t.float32)
        j=k%block
        z=values[j].reshape(1,batch*6,2).expand(len(ARMS),-1,-1)
        z=t.where(use_map,net(z,enc_params),z)
        a,b,c,u,s,v=z.reshape(len(ARMS),batch,6,2).unbind(2)
        row=merge(t.cat((a,b,u,u,b),1),t.cat((b,c,b,v,a),1))
        ab,bc,ub,uv,ba=row.chunk(5,1)
        long=merge(t.cat((ab,a,ub,ba),1),t.cat((c,bc,s,c),1))
        l,r,p,rev=long.chunk(4,1)
        one,pair,left,right,shift,aug,flipped=head(t.cat((a,ab,l,r,p,uv,rev),1)).chunk(7,1)
        def cost(y,i):
            return t.nn.functional.binary_cross_entropy_with_logits(
                y,targets[j,:,i].expand_as(y),reduction="none").mean(1)
        same=(t.sigmoid(left)-t.sigmoid(right)).square().mean(1)
        score=(cost(one,0)+cost(pair,1)+m_true*cost(left,2)+m_cost*cost(shift,1)
               +m_reg*penalty*same+m_aug*cost(aug,1)
               +m_swap*penalty*(t.sigmoid(left)-t.sigmoid(flipped)).square().mean(1))
        opt.zero_grad(set_to_none=True)
        score.sum().backward()
        opt.step()
    return [[u[i].detach().numpy().astype(float) for u in params] for i in range(len(ARMS))]

class Device:
    def __init__(self,w,arm,seed):
        self.w=w
        self.arm=arm
        self.seed=seed
    def net(self,v,i):
        a,b,c,d=self.w[i:i+4]
        return np.maximum(v@a+b,0.)@c+d
    def encode(self,z):
        v=instr(z,self.seed)
        return self.net(v,8) if self.arm=="sum" else v
    def merge(self,a,b):
        if self.arm in ("sum","raw"):
            return a+b
        return self.net(np.concatenate([a,b],axis=-1),0)
    def answer(self,h):
        return (self.net(h,4)[...,0]>0)
    def history(self,v):
        a=self.encode(v[:,0])
        for b in v.transpose(1,0,2)[1:]:
            a=self.merge(a,self.encode(b))
        return a
    def internal(self,h):
        assert self.arm!="sum"
        # Decode into the coordinates of a single possible reading.
        v=h@axes(self.seed).T
        center=v.mean(-1,keepdims=True)
        return center+np.sinh(v-center)
    def use(self,z):
        h=self.history(z)
        msg=np.broadcast_to(np.log(np.array([1.75,.25])/3.),(len(z),2))
        return self.answer(self.merge(h,self.encode(msg)))

def pilot(seed):
    z,truth,gain=twins(seed,5,n=384)
    v=rng(seed,117).normal(scale=1.65,size=(768,3,2))
    print(seed)
    for tag,weights in zip(ARMS,train_scale(seed)):
        d=Device(weights,tag,seed)
        loss=lambda k:abs(checking(v[:,:k].sum(1))-.25)*(
            d.answer(d.history(v[:,:k]))!=(checking(v[:,:k].sum(1))>.25))
        acc=(d.use(z)==truth)
        paired=np.nan if tag=="sum" else np.mean(abs(d.internal(d.history(v[:,:2]))-v[:,:2].sum(1)))
        print(tag,*["%.4f"%a for a in (loss(2).mean(),loss(3).mean(),paired,acc.mean(),(gain*~acc).mean())],flush=True)

if __name__=="__main__":
    import sys
    pilot(int(sys.argv[1]))
