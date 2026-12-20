"""Study 25. Independent reproduction and removal of the pressure to compare."""
from pathlib import Path
import time
import argparse
import numpy as np
from numba import njit,prange,set_num_threads
from fee_school import play
from island import spawn
from support import child,save_means,grade,stamp
from redenomination import cosine

ORIGINS=('none','taught','flood','bonus','cost','whole')
ENDINGS={'absent':(0.,0.,4),'thin':(0.,0.,0),'school':(.25,0.,0),'full':(0.,0.,2),
         'loss':(0.,-.75,0),'remedy':(.25,-.75,0)}
TIMES=np.array([0,25,120,600])


@njit(cache=True,parallel=True)
def branch(ancestors,seeds,rate,g,access,times):
    record=np.empty((len(seeds),len(times),4,10))
    fitness=np.empty((len(seeds),len(times)))
    for i in prange(len(seeds)):
        np.random.seed(seeds[i])
        pop=np.empty((56,4,10))
        for j in range(56):
            pop[j]=ancestors[i]
        idx=0
        for epoch in range(times[-1]+1):
            v=play(pop,0,rate,0,g,access,40,8)
            if epoch==times[idx]:
                record[i,idx]=pop[np.argmax(v)]
                fitness[i,idx]=np.mean(v)
                idx+=1
            if epoch<times[-1]:
                pop=spawn(pop,v,1)
    return record,fitness


def probe(pop,g):
    h,past,r=np.meshgrid([-.75,.75],[1.,-1.,0.],[0.,-.25,.25,-1.,1.],indexing='ij')
    true=np.stack([h*0+1,r+g,r,h],-1)
    w=np.tanh(pop[:,None,None,None,:,0])
    def step(w,rate):
        x=np.stack([h*0+1,h*0+rate,h*0,h],-1)
        return np.tanh(pop[:,None,None,None,:,1]+np.einsum('nij,nabcj->nabci',pop[:,:,2:6],w)
                       +np.einsum('nij,abcj->nabci',pop[:,:,6:],x))
    for _ in range(8):
        w=step(w,past)
    by_day={}
    for day in range(1,65):
        w=step(w,r)
        if day not in (1,64):
            continue
        s=w[...,0]
        a=w[...,1]/s.clip(1.e-10)
        b=w[...,2]/s.clip(1.e-10)
        ok=s>0
        correct=(abs(a-r-g)<.2)&ok
        claim=(abs(b-r)<.2)&ok
        consistent=(abs(a-b-g)<.2)&ok
        good=correct&claim&consistent
        gain=cosine(w,true)
        x=dict(gain=gain[...,:3],active=gain[...,3:],food=ok,
               price=correct[...,:3],paper=claim[...,:3],relative=consistent[...,:3],
               joint=good[...,:3],complete=good[...,:3].all((1,2,3)),
               value=np.where(ok,np.clip(a-b,-1.,1.),0.)[...,:3],
               premium=(ok&(a-b>.35))[...,:3],reversal=(ok&(a-b<-.35))[...,:3],
               zero=good[...,0],minus=good[...,1],
               switched=good[:,:,1,:3],prolonged=good[:,:,2,:3],
               old=correct[:,:,0,:3])
        by_day[day]={k:np.mean(v.reshape(len(pop),-1),axis=1) for k,v in x.items()}
    return by_day


def run(src,out,key,n,jobs):
    set_num_threads(jobs)
    seeds=np.array([child(key,i) for i in range(n)],np.int64)
    data={}
    rows=[]
    start=time.perf_counter()
    for name in ORIGINS:
        with np.load(src/'scratch'/('office_'+name+'.npz')) as f:
            assert len(f['seeds'])==n and f['stops'][-1]==1200
            base=f['pop'][:,-1]
            source=f['seeds']
        for t,(rate,g,access) in ENDINGS.items():
            z,v=branch(base,seeds,rate,g,access,TIMES)
            np.testing.assert_array_equal(z[:,0],base)
            stamp(out,'kin_'+name+'_'+t,pop=z,fitness=v,seed=seeds,founder=source)
            for j,age in enumerate(TIMES):
                for day,item in probe(z[:,j],g).items():
                    data[name,t,age,day]=item
                    for i,s in enumerate(seeds):
                        rows.append(dict(origin=name,market=t,age=age,day=day,seed=s,
                                  fitness=v[i,j],**{k:x[i] for k,x in item.items()}))
        print(name,round(time.perf_counter()-start,2),flush=True)
    save_means(out,'offspring',rows,('origin','market','age','day'))
    stamp(out,'offspring',**{k:[r[k] for r in rows] for k in rows[0]})
    compare(out,data,seeds)


def compare(out,data,seeds):
    def q(name,t='thin',k='joint',age=600,day=1):
        return data[name,t,age,day][k]
    tests=[]
    def add(key,x,relation,threshold):
        tests.append((key,x,relation,threshold))
    for d in (1,64):
        def r(a,t='thin',k='joint',age=600):
            return q(a,t,k,age,d)
        def over(label,x,threshold):
            add(str(d)+'_'+label,x,'>',threshold)
        def under(label,x,threshold):
            add(str(d)+'_'+label,x,'<',threshold)
        def inherit(t,age=600):
            return r('bonus',t,'value',age)-r('cost',t,'value',age)
        for a in ('none','flood'):
            over('advantage_'+a,r('taught',age=0)-r(a,age=0),.35)
            over('benefit_'+a,r('taught',k='gain',age=0)-r(a,k='gain',age=0),.035)
        over('teacher_vs_old',r('taught','school')-r('taught'),.15)
        over('remains',r('taught')-r('none'),.04)
        over('protected',inherit('absent'),.55)
        over('lost',inherit('absent')-inherit('thin'),.22)
        under('cured',inherit('school'),.18)
        over('new',r('bonus','remedy','reversal'),.66)
        over('perverse',r('bonus','remedy')-r('bonus','loss'),.17)
        over('early',inherit('thin',25),.20)
        over('spontaneous',r('none','school')-r('none'),.23)
        over('direct',r('taught','full')-r('taught'),.25)
    grade(out,'legacy',tests,seeds)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('src',type=Path)
    p.add_argument('out',type=Path)
    p.add_argument('--key',type=int,required=True)
    p.add_argument('--count',type=int,default=128)
    p.add_argument('--jobs',type=int,default=12)
    a=p.parse_args()
    run(a.src,a.out,a.key,a.count,a.jobs)
