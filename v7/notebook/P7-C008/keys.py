"""Study 11. What is inferred from the last fee still eliciting an affirmative?"""
import sys
from itertools import combinations
from pathlib import Path
import numpy as np
import torch
from evidence import check_finite, child, grade, table, stamp
from owners import network, initial, ITEMS
from measure import cka

ARM = ('agreement','reading','report','general','linked')
R = np.array([0,0,1,1])
Y = np.array([0,1,0,1])
WIDTH = (8,32)
N_COPY = 3
GRID = np.arange(-40,41)/64
CELL = 2.**-12
ACCESS = {'strong':.70,'weak':.06,'blind':0.}
EXTENT = {'large':(64.,1.),'small':(.65,.04)}


def world(key):
    g=np.random.default_rng(child(key,881))
    scale=g.uniform(.28,.62,(4,1))
    tables=np.stack([scale*(R==Y),scale*Y,scale*R,
                     g.uniform(-.42,.42,(4,4)),scale*Y])
    # The joint masses for a yes response are m*P, never above the site prior.
    U=np.concatenate([np.eye(4),g.dirichlet(np.ones(4)*2,size=10)])
    m=g.uniform(.17,.245,len(U))
    expense=g.uniform(.06,.18,len(U))
    return tables,U,expense/m


def learned(keys,width,rep):
    def records(key):
        g=np.random.default_rng(child(key,883,rep))
        noise=g.normal(0,.08/np.sqrt(24),(4,4))
        return world(key)[0]+noise
    truth=np.stack([records(k) for k in keys])
    mask=np.ones_like(truth)
    mask[:,-1,:,1:3]=0.
    mask[:,-1]*=2
    def ten(x):
        return torch.as_tensor(x,device='cuda',dtype=torch.float32)
    features=ten(ITEMS)
    y=ten(truth.reshape(-1,4,4))
    weight=ten(mask.reshape(-1,4,4)/16)
    params=[ten(np.repeat(np.stack(x),len(ARM),axis=0)).requires_grad_()
            for x in zip(*(initial(child(k,884),rep,width) for k in keys))]
    opt=torch.optim.Adam(params,.018,foreach=False)
    for _ in range(512):
        pred,*_=network(params,features)
        loss=(weight*(pred-y).square()).sum()
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()
    u,g,h=network(params,features)
    vals=u.detach().cpu().numpy().astype(float).reshape(truth.shape)
    latent=[v.detach().cpu().numpy().reshape(*truth.shape[:2],16,width) for v in (g,h)]
    check_finite(vals,*latent)
    return vals,latent


def plans(keys,kind):
    _,U,c=(np.stack(x) for x in zip(*(world(k) for k in keys)))
    rho=ACCESS[kind]
    P=.25+rho*(U-.25)
    P=np.concatenate([np.full((len(keys),1,4),.25),P],axis=1)
    return P,np.column_stack([np.zeros(len(keys)),c])


def margins(table):
    return np.stack([table[...,1]-table[...,0],table[...,3]-table[...,2]],-2)


def probes(U,P,c,extent):
    # Baseline is both low. Other maps set high on no or on yes, respectively.
    report=U[...,2]-U[...,0]
    d=margins(U)
    base=np.stack([report,report-d[...,0,:],report+d[...,1,:]],axis=2)
    shift,h=EXTENT[extent]
    E=np.eye(4)
    shifts=shift*E[:,None,:]+h*np.concatenate([np.zeros((1,4)),E,-E])[None,:,:]
    value=np.einsum('warx,wjx->warj',base,P)-c[:,None,None]
    offers=np.einsum('ikx,wjx->wikj',shifts,P)
    lines=value[:,:,:,None,None,:]+offers[:,None,None]
    action=lines.argmax(-1)
    T=np.round(lines.max(-1)/CELL)*CELL
    slope=(T[:,:,0,:,1:5]-T[:,:,0,:,5:])/(2*h)
    # Only rounded cutoffs, never plans or state-conditional frequencies,
    # enter the two forecasters.
    M=np.linalg.pinv(slope,rcond=.012)
    diff=T[:,:,[1,2],:,0]-T[:,:,0,None,:,0]
    diff[:,:,0]*=-1
    recovered=diff@M.swapaxes(-1,-2)
    pooled=(T[:,:,2,:,0]-T[:,:,1,:,0])[...,None,:]@M.swapaxes(-1,-2)/2
    simple=np.repeat(pooled,2,axis=2)
    def error(x):
        return np.mean(abs(x-d),axis=(-2,-1))
    def choose(x):
        return np.mean((d[...,None]>GRID)!=(x[...,None]>GRID),axis=(-3,-2,-1))
    split=np.any(action!=action[:,:,0:1,:,0:1],axis=(2,3,4))
    scores=dict(mae=error(recovered), pooled=error(simple), miss=choose(recovered),
                pooled_miss=choose(simple), switches=split,
                rank=(np.linalg.svd(slope,compute_uv=False)>.012).sum(-1))
    if P.std()==0.:
        # With no private information, rerouting only at a particular
        # origin changes a blind price by one quarter of its premium.
        no_move=report.mean(-1)
        x=no_move[...,None,None]+d*np.array([-1,1])[:,None]*.25
        answer=(np.round(x/CELL)-np.round(no_move/CELL)[...,None,None])
        site=4*CELL*answer*np.array([-1,1])[:,None]
        scores.update(special=error(site),special_miss=choose(site))
    check_finite(recovered,simple,*scores.values())
    return scores,recovered,T


def behaviors(U):
    x=margins(U)
    return dict(symmetric=((x[...,1,:]>.15)&(x[...,0,:]<-.15)).mean(-1),
                voltage=((x[...,1,:]>.15)&(x[...,0,:]>.15)).mean(-1),
                reverse=((x[...,1,:]<-.15)&(x[...,0,:]>.15)).mean(-1),
                none=(abs(x)<=.15).all(-2).mean(-1), mean=abs(x).mean((-2,-1)))


def measure(keys,work):
    torch.set_num_threads(1)
    torch.use_deterministic_algorithms(True)
    rows,policies,layers=[],[],[]
    data,what={},{}
    configurations={name:plans(keys,name) for name in ACCESS}
    for width in WIDTH:
        raw=[learned(keys,width,r) for r in range(N_COPY)]
        behavior=[behaviors(u) for u,_ in raw]
        for a,name in enumerate(ARM):
            row=dict(width=width,training=name,worlds=len(keys))
            for k in behavior[0]:
                z=np.stack([b[k][:,a] for b in behavior])
                what[width,name,k]=z.mean(0)
                row[k]=z.mean()
            policies.append(row)
        align=[]
        for (u,h),(v,g) in combinations(raw,2):
            align.append(np.stack([cka(h[0],g[0]), cka(h[1],g[1]),
                    np.mean((margins(u)[...,None]>GRID)!=(margins(v)[...,None]>GRID),
                            (-1,-2,-3))]))
        avg=np.stack(align).mean((0,2))
        for a,name in enumerate(ARM):
            layers.append(dict(width=width,training=name,worlds=len(keys),
                          first=avg[0,a],second=avg[1,a],actions=avg[2,a]))
        for setting,(P,c) in configurations.items():
            for extent in EXTENT:
                outcomes=[]
                for rep,(u,_) in enumerate(raw):
                    scores,recovered,T=probes(u,P,c,extent)
                    outcomes.append(scores)
                    stamp(work,f"keys_{width}_{rep}_{setting}_{extent}",U=u,D=recovered,T=T)
                for a,name in enumerate(ARM):
                    row=dict(width=width,training=name,access=setting,scope=extent,worlds=len(keys))
                    for k in outcomes[0]:
                        z=np.stack([x[k][:,a] for x in outcomes]).mean(0)
                        data[width,setting,extent,name,k]=z
                        if k not in ('special','special_miss'):
                            row[k]=z.mean()
                    rows.append(row)
    table(work,'keys',rows)
    table(work,'keys_interest',policies)
    table(work,'keys_stability',layers)
    def get(k,group=None,s='strong',e='large'):
        return np.mean([data[w,s,e,a,k] for w in WIDTH for a in ((group,) if group else ARM)],0)
    def act(k,group):
        return np.mean([what[w,group,k] for w in WIDTH],0)
    def compare(label,k,group):
        vec=act(k,group)
        if vec.std()==0:
            return (label,vec==1,'>',.85,True)
        return (label,vec,'>',.85)
    def improvement(k,group):
        return get('pooled' if k=='mae' else 'pooled_miss',group)-get(k,group)
    base=get('mae','general','blind')
    extra=get('special','general','blind')
    grade(work,'keys_tests',[
        ('premium',get('mae'),'<',.025),
        ('pooled_works',get('pooled','reading'),'<',.025),
        ('third_wire',improvement('mae','agreement'),'>',.25),
        compare('agreement','symmetric','agreement'),
        compare('voltage','voltage','reading'),
        ('report',act('mean','report'),'<',.07),
        ('choices',get('miss'),'<',.025),
        ('accuracy_gain',improvement('miss','agreement'),'>',.20),
        ('general_gain',improvement('miss','general'),'>',.07),
        ('limits',get('mae','general','weak','small')-get('mae','general','weak'),'>',.05),
        ('blind',base-get('mae','general'),'>',.08),
        ('reroute',base-extra,'>',.08),
        ('last',extra,'<',.02)
    ],keys)
    print('strong, weak and blind plus contingent errors on arbitrary tables')
    for e in EXTENT:
        print(e,*[get('mae','general',s,e).mean() for s in ACCESS],
              get('special','general','blind',e).mean())


if __name__=='__main__':
    start,n=map(int,sys.argv[2:])
    measure(np.arange(start,start+n),Path(sys.argv[1]))
