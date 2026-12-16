"""Finite deployments of the trained GRUs. Breadth-first test over all switch words."""
from collections import deque
from pathlib import Path
from time import perf_counter
import sys
import numpy as np
from recall import SCHOOLS, SEEDLIST

CODES = [1,4,16]
START = [(0,1,j) for j in range(6,10)]
F,R=4,5


def weights(path):
    with np.load(path,allow_pickle=False) as arr:
        return {k:arr[k].astype('float64') for k in arr.files if '.' in k}


class Digital:
    def __init__(self,w,scale):
        self.w=w
        self.k=scale
        self.inp = w['gru.weight_ih_l0'].T+w['gru.bias_ih_l0']
        self.rec = w['gru.weight_hh_l0']
        self.bias = w['gru.bias_hh_l0']
        self.pre = (np.arange(16)[:,None]-7.5)/4*w['read.0.weight'][None,:,-1]+w['read.0.bias']
        self.margin=np.inf

    def advance(self,h,a):
        w=self.inp[a]
        p=self.rec@h+self.bias
        gates=1/(1+np.exp(-w[:32]-p[:32]))
        r,z=gates[:16],gates[16:]
        proposal=np.tanh(w[32:]+r*p[32:])
        return (1-z)*proposal+z*h

    def move(self,h,a):
        x=self.k*self.advance(np.array(h)/self.k,a)
        n=np.rint(x)
        self.margin=min(self.margin,.5-np.max(np.abs(n-x)))
        return tuple(n.astype(int).tolist())

    def logits(self,h):
        x=self.pre+(self.w['read.0.weight'][:,:16]@(np.array(h)/self.k))
        return np.maximum(0,x)@self.w['read.2.weight'].T+self.w['read.2.bias']


def search(machine,cap=8192,need_both=False,two=True):
    queue=deque()
    visited={}
    margin=np.inf
    for s in range(4):
        h=(0,)*16
        for x in START[s]:
            h=machine.move(h,x)
        queue.append((s,h,str(s)))
    while queue:
        y,h,word=queue.popleft()
        if (y,h) in visited:
            continue
        if len(visited)>=cap:
            return -1,word,visited,margin
        signs=np.asarray([1-2*(y%2),1-2*((y%2)^(two and y>=2))])
        z=machine.logits(h)
        select=slice(2 if need_both else 1)
        margin=min(margin,(z*signs)[:,select].min())
        if not np.array_equal((z[:,select]>0),np.broadcast_to(signs>0,z.shape)[:,select]):
            return 0,word,visited,margin
        visited[y,h]=word
        for x,j in [(F,'F'),(R,'R')]:
            y1=y^int((y<2)==(x==F))
            queue.append((y1,machine.move(h,x),word+j))
    return 1,'',visited,margin


def analyze(folder):
    stats=[]
    for sc in SCHOOLS:
        for seed in SEEDLIST:
            w=weights(Path(folder)/sc/f'{seed}.npz')
            for k in CODES:
                net=Digital(w,k)
                ok,word,seen,m=search(net)
                both=False
                if ok==1:
                    both=search(net,need_both=True,two=not sc.endswith('one'))[0]==1
                stats.append((sc,seed,k,ok,len(seen),word if word else '-',net.margin,m,int(both)))
    return stats


def report(stats):
    for sc in SCHOOLS:
        for k in CODES:
            rows=[r for r in stats if r[0]==sc and r[2]==k]
            print(sc,k,'success/both/unresolved',sum(r[3]==1 for r in rows),sum(r[-1] for r in rows),
                  sum(r[3]==-1 for r in rows),'max states',max(r[4] for r in rows),
                  'fail at depths',np.bincount([len(r[5])-1 for r in rows if r[3]==0]))
    success=[r for r in stats if r[3]==1]
    if success:
        print('first closure',success[0])
        both=[r for r in success if r[-1]]
        if both:
            print('first both',both[0])
        print('smallest margin',min(r[6] for r in success),min(r[7] for r in success))


def check():
    from certain import torch,Customers
    torch.manual_seed(444)
    net=Customers().double()
    w={k:p.numpy() for k,p in net.state_dict().items()}
    gen=np.random.default_rng(383)
    for k in CODES:
        machine=Digital(w,k)
        for _ in range(40):
            h=gen.integers(-k,k+1,size=16)
            a=int(gen.integers(0,10))
            old=torch.tensor(h/k).reshape(1,1,16)
            z=torch.eye(10,dtype=torch.float64)[a].reshape(1,1,10)
            ans=net.gru(z,old)[0].detach().numpy()[0,0]
            assert np.allclose(ans,machine.advance(h/k,a),rtol=0,atol=1e-12)
            logits=net.answer(old[0].expand(16,-1),torch.arange(16,dtype=torch.float64)-7.5)
            assert np.allclose(logits.detach().numpy(),machine.logits(h),rtol=0,atol=1e-12)
    print('120 one-step and reader checks passed.')


if __name__=='__main__':
    if len(sys.argv)==1:
        check()
    else:
        stats=analyze(sys.argv[1])
        report(stats)
        if len(sys.argv)>2:
            Path(sys.argv[2]).write_text(''.join(' '.join(map(str,r))+'\n' for r in stats))
