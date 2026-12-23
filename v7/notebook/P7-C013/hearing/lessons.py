"""Scores from paid consequences. Independent workers in a vectorized network.
See plan.md. Codex (GPT-6). All draws from archived measurements at the specified layout.
"""
import math
import time
import torch
import numpy as np
from pathlib import Path
import sys
from boards import ROWS,L,MENU,law,draw,accuracy,error_band,dump

BLOCKS=64
GROUP=8
LOOKS=[('512',512,12),('2048',2048,12),('8192',8192,12),('long',8192,32)]
S=[(0,1),(2,3)]
D=[(0,2),(1,3)]
B=[(0,3),(1,2)]
VIEWS={'init':S,'data':D,'both':B}
ROTATE=(MENU[:,[1,2,0]]*[-1,1,-1]+3)@[49,7,1]
torch.set_num_threads(4)
torch.use_deterministic_algorithms(True)
def scripts(block,label,width,joint):
    d=0 if label=='linked' else 1
    # Pair networks across boards but use fresh observations on each board.
    read=[]
    stream=[]
    params=[]
    for x in (0,1):
        for y in (0,1):
            g=np.random.default_rng([131700,block,d,x,0])
            role=1-2*y
            stream.append((role,*draw(g,joint,8192,role)))
            read.append(draw(g,joint,512,-role))
            p=np.random.default_rng([131700,block,width,y,1])
            weights=[]
            for i,j in ((3,width),(width,width),(width,1)):
                c=1/math.sqrt(i)
                weights.extend([p.uniform(-c,c,(i,j)),p.uniform(-c,c,(1,j))])
            params.append(weights)
    # A fifth network trained on stream zero, mirrored reward and head, fixed trunk.
    s,a,v=stream[0]
    stream.append((-s,a,-v))
    a,v=read[0]
    read.append((a,-v))
    params.append(params[0][:-2]+[-w for w in params[0][-2:]])
    return stream,read,params

def activations(z,net):
    w,b,u,c,v,d=net
    h=torch.relu(torch.bmm(z,w)+b)
    j=torch.relu(torch.bmm(h,u)+c)
    return h,j,(torch.bmm(j,v)+d).squeeze(-1)

def linear(h,idx,reply):
    # Opposite worker's independent 512 examples, common scale penalty.
    u=h[np.arange(len(h))[:,None],idx]
    avg=u.mean(axis=1,keepdims=True)
    u=u-avg
    bias=reply.mean(axis=1,keepdims=True)
    ut=u.transpose(0,2,1)
    w=np.linalg.solve(ut@u+.1*np.eye(u.shape[2]),ut@(reply-bias)[:,:,None])
    return ((h-avg)@w)[:,:,0]+bias

def compare(joint,metric,kind):
    p=joint.sum(axis=1)
    if kind=='h':
        b=metric-(p@metric)[:,None,:]
        t=b*np.sqrt(p)[None,:,None]
        T=t.reshape(-1,5,L,t.shape[-1])
    elif kind=='y':
        b=metric-(metric@p)[:,None]
        t=b*np.sqrt(p)
        T=t.reshape(-1,5,L)
    else:T=metric.reshape(-1,5,L)
    vals={}
    for v,pairs in VIEWS.items():
        z=[]
        for i,j in pairs:
            u=T[:,i]
            w=T[:,j]
            if kind=='h':
                def cross(x,y):
                    return np.square(x.transpose(0,2,1)@y).sum(axis=(1,2))
            elif kind=='y':
                def cross(x,y):
                    return (x*y).sum(axis=1)
            else:
                z.append((u==w)@p)
                continue
            n=np.sqrt(cross(u,u)*cross(w,w))
            z.append(np.divide(cross(u,w),n,out=np.zeros_like(n),where=n>0))
        vals[v]=np.mean(z,axis=0)
    return vals

def repeat(label,width,blocks):
    # Generate all payoffs first. Policies get measurements, actions and feedback only.
    j=law(ROWS[label])
    tense=law(ROWS[label],.8,.85)
    old=[]
    transfer=[]
    weights=[]
    for q in blocks:
        a,b,c=scripts(q,label,width,j)
        old.extend(a)
        transfer.extend(b)
        weights.extend(c)
    role,seen,rewards=map(np.array,zip(*old))
    tcase,tpay=map(np.array,zip(*transfer))
    x=torch.tensor(MENU[seen]/2,dtype=torch.float32)
    y=torch.tensor(rewards,dtype=torch.float32)
    menu=torch.tensor(MENU/2,dtype=torch.float32).repeat(len(x),1,1)
    net=[torch.tensor(np.stack(vals),dtype=torch.float32,requires_grad=True)
         for vals in zip(*weights)]
    optimizer=torch.optim.Adam(net,lr=.01)
    ans={}
    for tag,n,epochs in LOOKS:
        for _ in range(epochs):
            for k in range(0,n,128):
                pred=activations(x[:,k:k+128],net)[-1]
                loss=(pred-y[:,k:k+128]).square().mean(axis=1).sum()
                optimizer.zero_grad(set_to_none=True)
                loss.backward()
                optimizer.step()
        with torch.no_grad():
            h,u,o=(v.numpy().astype(np.float64) for v in activations(menu,net))
        mirror=np.abs(o[::5]+o[4::5]).max(axis=1)
        def pool(m):return m.reshape(-1,5)[:,:4].mean(axis=1)
        def act(scores,roles=role):
            return np.where(roles[:,None]>0,scores>=0,scores<0)
        raw=act(o)
        table=np.stack([np.bincount(a[:n],weights=b[:n],minlength=L)
                        for _,a,b in old])
        entries={'trained':pool(accuracy(raw,j)),
                 'shift':pool(accuracy(raw,tense)),
                 'renamed':pool(accuracy(raw[:,ROTATE],j)),
                 'table':pool(accuracy(act(table),j)),
                 'table_shift':pool(accuracy(act(table),tense)),
                 'reverse_action':pool(accuracy(raw,j)),
                 'mirror_max':mirror}
        for h0,key in ((h,'first'),(u,'last')):
            reader=linear(h0,tcase,tpay)
            entries[key+'_transfer']=pool(accuracy(act(reader,-role),j))
            entries.update({key+'_cka_'+k:v for k,v in compare(j,h0,'h').items()})
        for a,b,c in ((o*role[:,None],'corr','y'),(raw,'agree','class')):
            entries.update({b+'_'+k:v for k,v in compare(j,a,c).items()})
        ans[(label,width,tag)]=entries
    return ans

def report(dest,panel):
    # All planned comparisons use a single training block as the unit.
    rows=[]
    out=[]
    for (b,w,t),fields in panel.items():
        for key,x in fields.items():
            rows.append([b,w,t,key,x.mean(),np.std(x,ddof=1),np.min(x),np.max(x)])
        for i in range(BLOCKS):
            out.append([b,w,t,i,*[x[i] for x in fields.values()]])
    dump(dest/'panel.csv',['board','width','checkpoint','measure','mean','sd','min','max'],rows)
    dump(dest/'workers.csv',['board','width','checkpoint','block',*fields.keys()],out)
    a=panel['linked',48,'long']
    c=panel['control',48,'long']
    small=panel['linked',6,'long']
    b=panel['linked',48,'512']
    checks=[
        ('table',a['table'],.96),('linked',a['table']-c['table'],.24),
        ('experience',a['trained']-b['trained'],.04),
        ('width',a['trained']-small['trained'],.08),('wide',a['trained'],.90),
        ('agreement',a['agree_both'],.89),
        ('transfer',a['last_transfer']-a['first_transfer'],.035),
        ('hostile',a['trained']-a['shift'],.02)]
    scores=[]
    for name,v,m in checks:
        lo,hi=error_band(v,.05/len(checks))
        scores.append([name,v.mean(),lo,hi,m,int(lo>m)])
    dump(dest/'tests.csv',['contrast','estimate','lo','hi','lower_target','clear'],scores)
    print((dest/'tests.csv').read_text())

def main(dest):
    dest.mkdir(parents=True,exist_ok=True)
    start=time.perf_counter()
    panel={}
    for board in ROWS:
        for width in [6,48]:
            per=[]
            for i in range(0,BLOCKS,GROUP):
                run=repeat(board,width,range(i,i+GROUP))
                per.append(run)
                print(board,width,i+GROUP,round(time.perf_counter()-start,2),flush=True)
            for cell,fields in run.items():
                panel[cell]={k:np.concatenate([r[cell][k] for r in per]) for k in fields}
    report(dest,panel)
if __name__=='__main__':main(Path(sys.argv[1]))
