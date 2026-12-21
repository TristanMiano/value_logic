"""P7-C010. Carry independent teachers and pupils through changes of board law."""
from pathlib import Path
import time,sys
import numpy as np
from metrics import (clients,runset,weights,ten,torch,ridge,read_score,sim,accuracy,
                     economic,agree,own,analyze)
from teach import MENU,AGES,WIDTHS
from stone import check_finite
from generate import Study

COUNTS=(32,256,1024)
LAWS=('test','bigger','scattered')


def path(root,key,w,j,law,tag='judges'):
    return Path(root)/tag/f'{key}_{w}_{j}_{law}.npz'


def store(filename,rows):
    filename.parent.mkdir(parents=True,exist_ok=True)
    content={k:v.cpu().numpy() for k,v in rows.items()}
    check_finite(*content.values())
    temp=filename.with_suffix('.work.npz')
    np.savez(temp,**content)
    temp.replace(filename)


def skill(beta,feat,y):
    return accuracy(read_score(feat,beta),y)[0]


def fields(data):
    x,a=data[:2]
    b,k,d=x.shape
    h=(a@x).view(b,2,k,d)
    return torch.cat([x,h[:,0],h[:,1]],-1)


def compare(delta,y):
    # delta = (2,t,b,j), y = (b,j). Weight each pair by cost of switching.
    amount=y.abs()
    paid=(delta[0]>0)!=(delta[1]>0)
    w=paid.float()*amount
    s=amount.sum(-2)
    assert s.min()>0
    return w.sum(-2)/s


def basic(pupil,test):
    y=pupil[2]
    result={}
    for name,u,v in (('input',pupil[0],test[0]),
                     ('message',fields(pupil),fields(test)),
                     ('oracle',pupil[-1][...,None],test[-1][...,None])):
        result[name]=skill(ridge(u,y,256),v,test[2])
    return result


def pupils(t,r,x,y,count):
    beta=ridge(t,r,count)
    out=read_score(x,beta)
    gain,cost=accuracy(out,y)
    a,b=agree(out[0],out[1])
    if count==256:
        k=ridge(t[1],r,count,offset=Study)
        fresh=read_score(x[1],k)
        a2,b2=agree(out[0],fresh)
        gap=compare(out[...,0,:]-out[...,1,:],y[:,0]-y[:,1])
        f2=accuracy(fresh,y)[0]
        other,_=agree(out[0],out[1].roll(-1,0))
        return dict(score=gain,cost=cost,pair=a,top=b,resampled=a2,top2=b2,
                    fresh=f2,priced=gap,other=other)
    return {f'n{count}':gain}


def evaluate(root,key,w,j,ps,c,s,train,htrain,pred,law,log=None,
             tag='judges',subset=None,counts=COUNTS):
    test=clients(root,key,law,subset)
    y=test[2]
    layers,out=runset(ps,c,s,test)
    result=basic(train,test)
    result['scalar']=skill(ridge(pred[...,None],train[2],256),out[...,None],y)
    result.update({'own_'+k:v for k,v in own(out,test[-1]).items()})
    result['stakes']=(y.amax(1)-y.mean(1)).mean(0)
    assert result['stakes'].min()>0
    result['active']=(y.amax(1)-y.amin(1)>1.e-6).float().mean(0)
    stages=[]
    for i,x in enumerate(layers):
        row={}
        for nm,f in (('board',x.mean(-2)),('delta',x[...,0,:]-x[...,1,:])):
            row[nm]=sim(f[0],f[1])
            row['other_'+nm]=sim(f[0],f[1].roll(-1,0))
        for n in counts:
            row.update(pupils(htrain[i],train[2],x,y,n))
        stages.append(row)
    result.update({k:torch.stack([stage[k] for stage in stages]) for k in stages[0]})
    store(path(root,key,w,j,law,tag),result)
    if log:
        log(result)


def inspect(rows):
    for k,v in rows.items():
        print(k,v.shape)
    x=economic(rows['score']).mean((1,-1))
    print('gains',x.cpu().numpy().round(3))
    print('VRAM high',torch.cuda.max_memory_allocated()/1e9,flush=True)


@torch.no_grad()
def measure(root,key,w,j,laws,log=None,tag='judges',subset=None,counts=COUNTS):
    ps,c,s,which=weights(root,key,w,j)
    assert tuple(which)==MENU
    train=clients(root,key,'pupil')
    htrain,pred=runset(ps,c,s,train)
    for law in laws:
        evaluate(root,key,w,j,ps,c,s,train,htrain,pred,law,log,tag,subset,counts)


if __name__=='__main__':
    root=Path(sys.argv[1])
    laws=sys.argv[2].split(',')
    for key in range(int(sys.argv[3]),int(sys.argv[4])):
        for w in WIDTHS:
            start=time.perf_counter()
            for j in AGES:
                todo=[law for law in laws if not path(root,key,w,j,law).exists()]
                if todo:
                    measure(root,key,w,j,todo)
            print(key,w,round(time.perf_counter()-start,2),flush=True)
