"""Can old judgments be worth keeping when the same player becomes better?"""
import time,sys
from pathlib import Path
import numpy as np
from metrics import clients,runset,weights,ridge,accuracy,read_score,ten,torch,agree,sim
from balance import groups,value,KEYS
from rights import path,CLIENTS
from signals import J,C,bid,take
from generate import src
from watch import own,store
from teach import MENU,WIDTHS

TIMES=(128,1536)
LAYERS=(0,1,2)


def output(root,key,tag,w,j):
    return Path(root)/'archive'/f'{key}_{w}_{j}_{tag}.npz'


def joint(root,key,tag):
    data=clients(root,key,tag)
    with np.load(path(root,key,tag)) as extra:
        return data,torch.cat([data[2],ten(extra['amounts'])],-1)


def monitor(r,u,b,y):
    v=read_score(r,ridge(u,b,256))
    pair,top=agree(v[0],v[1])
    stage={'pair':pair,'top':top}
    for name,h in (('board',r.mean(-2)),('delta',r[...,0,:]-r[...,1,:])):
        stage[name]=sim(h[0],h[1])
    stage['pay']=accuracy(v,y)[0]
    b1=ridge(u,b,1024)
    v1=read_score(r,b1)
    stage['long']=accuracy(v1,y)[0]
    stage['longpair'],stage['longtop']=agree(v1[0],v1[1])
    return stage


def read(s,y):
    return bid(s,y)


def content(root,key,tag,w,j,p,c,s,book,b,train,base,target):
    data,y=target
    layers,q=runset(p,c,s,data)
    main=own(q,data[-1])
    ans={'own':main['skill'],'best':main['best'],'own_pair':main['agree'],
         'stakes':(y.amax(1)-y.mean(1)).mean(0)}
    stages=[monitor(r,u,b,y) for r,u in zip(layers,train)]
    ans.update({k:torch.stack([z[k] for z in stages]) for k in stages[0]})
    # Price learned from each teacher's *own* scores.
    trial=ridge(base[...,None],b,256)
    ans['scalar']=accuracy(read_score(q[...,None],trial),y)[0]
    # Earlier signal experiments, identical orientation and exact priority.
    actual=data[-1][:,J]
    direction=read(book[-1][:,J],b)
    u=actual[...,None]*direction[:,None,None,:]
    live=u==u.amax(2,keepdim=True)
    ans['exact']=take(actual,direction,y)
    for name,f in (('same',q[:,J]),('coin',data[-1][:,C]),('both',q[:,C]),
                   ('reverse',-q[:,J])):
        ans[name]=take(f,direction,y,live)
    ans['raw']=take(q[:,J],direction,y)
    ans['truth']=take(data[-1][:,C],read(book[-1][:,C],b),y)
    store(output(root,key,tag,w,j),ans)


@torch.no_grad()
def gather(root,key,laws):
    book,b=joint(root,key,'pupil')
    data={s:joint(root,key,s) for s in laws}
    for w in WIDTHS:
        for j in TIMES:
            p,c,s,names=weights(root,key,w,j)
            assert tuple(names)==MENU
            train,base=runset(p,c,s,book)
            for tag in laws:
                content(root,key,tag,w,j,p,c,s,book,b,train,base,data[tag])


if __name__=='__main__':
    root=Path(sys.argv[1])
    for key in range(int(sys.argv[3]),int(sys.argv[4])):
        t=time.perf_counter()
        gather(root,key,sys.argv[2].split(','))
        print(key,round(time.perf_counter()-t,2),flush=True)
