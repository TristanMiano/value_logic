"""P7-C002 pressure, accounting and retention contrasts. See renew_lock.md."""
from pathlib import Path
import sys
import numpy as np

from hold_review import SEED,SIZE,BLOCKS,BATCH
from renewal import ACTIVE,WORLDS
from school import save


def aggregate(log):
    fav,l,h,g,t,v,i,o,c,best,z,clone,act=log.transpose(1,0,2,3)
    assert (v<=i+1e-6).all() and (i<=z+1e-6).all()
    mean=lambda a:a.mean(axis=(0,2),dtype=float)
    agreement=lambda a:((a[:,:,0]==a[:,:,1])&(a[:,:,0]<2)).mean(0)
    return dict(agreement=agreement(g),trade=agreement(t),optimal=mean(t==best),
                endorse=mean(g==best),both=((t==best).all(-1)).mean(0),
                bought=mean(t<2),sample=mean(t!=g),copy=mean(clone),
                price_gap=abs(l-h).mean((0,2)),paid=mean(c),net=mean(v),
                realized=mean(o),real_error=mean(v-o),gross=mean(v+c),
                negative=mean(v<0),both_profit=(v>0).all(-1).mean(0),
                below=(v.mean(0)<0).mean(1),max=mean(z),offer_loss=mean(z-i),
                execution_loss=mean(i-v),stay=mean(g==fav),
                decision=mean(act),optA=(t[:,:,0]==best[:,:,0]).mean(0),
                optB=(t[:,:,1]==best[:,:,1]).mean(0),
                highA=(g[:,:,0]==1).mean(0),highB=(g[:,:,1]==1).mean(0))


def summarize(work,out):
    data={}
    progress=[]
    avg=[]
    whole=[]
    fraction=[]
    for key in ACTIVE:
        with np.load(work/f'renew_{key}_{SEED}.npz') as d:
            l,stages,audit=d['log'],d['worlds'],d['audit']
        assert list(stages)==list(WORLDS) and l.shape==(len(stages),BLOCKS,13,SIZE,2)
        assert (l[0,0,3]==l[0,0,0]).all()
        data[key,'initial']=aggregate(l[0,:1])
        for j,name in enumerate(stages):
            for start,end in [(0,1),(0,8),(8,32),(32,64),(64,128),(128,224),
                              (224,256),(0,256)]:
                row=aggregate(l[j,start:end])
                if start==224:
                    data[key,name]=row
                item=dict(key=key,world=name,start=start+1,end=end)
                progress.append(dict(**item,**{k:v.mean() for k,v in row.items()}))
            a,b,c,d=audit[j]
            if a and c:
                fraction.append(dict(key=key,world=name,sales=a,no_cycle=b,
                        eligible=c,loss=d,recovered=1-d/c))
        global_row=aggregate(l.reshape(-1,13,SIZE,2))
        errs=global_row['real_error']
        whole.append(dict(key=key,**{k:v.mean() for k,v in global_row.items()},
                      se=errs.std(ddof=1)/np.sqrt(SIZE)))
        change=['plus','minus','withdraw','return']
        for name,titles in [('interaction',change),('independent',['base','high','restore'])]:
            part={k:np.mean([data[key,t][k] for t in titles],axis=0) for k in global_row}
            data[key,name]=part
            avg.append(dict(key=key,pool=name,**{k:v.mean() for k,v in part.items()}))
    for stem,rows in [('review_stages',progress),('review_all',whole),
                      ('review_mean',avg),('review_recovered',fraction)]:
        save(out/(stem+'.csv'),rows)
    return data


def twins(work,out):
    long=[]
    for path in ('sale','normal'):
        with np.load(work/path/f'renew_greedy_{SEED}.npz') as d:
            log=d['log']
            sub=(log[0,0,0,:,0]==0)
            long.append(log[:,:,:,sub,0].copy())
        del log
    a,b=long
    assert a.shape==(16,256,13,96)
    assert np.array_equal(a[:5],b[:5])
    deltas={}
    rows=[]
    for j in range(4,16):
        h,g=a[j,-32:],b[j,-32:]
        p,q=(h[:,3]==1).mean(0),(g[:,3]==1).mean(0)
        deltas[j]=p-q
        rows.append(dict(stage=j+1,post_blocks=(j-5)*256,swap=int(j>=14),
                  treatment=p.mean(),control=q.mean(),delta=(p-q).mean(),
                  se=(p-q).std(ddof=1)/np.sqrt(len(p)),
                  net_diff=(h[:,5]-g[:,5]).mean(),
                  min_diff=(h[:,5]-g[:,5]).mean(0).min(),
                  returning=(h[:,3]==0).mean()))
    save(out/'review_twins.csv',rows)
    return deltas


def contrasts(data,tw):
    result=[]
    def add(j,name,v,t,s):
        good={'gt':np.greater,'ge':np.greater_equal,
              'lt':np.less,'le':np.less_equal,'eq':np.equal}[s]
        result.append(dict(test=j,stat=name,mean=v.mean(),condition=s,margin=t,
                    met=int(good(v.mean(),t)),se=v.std(ddof=1)/np.sqrt(len(v)),
                    units=len(v),passing=good(v,t).sum()))
    l=lambda x:data['linked',x]
    x=lambda k,stat='net':data[k,'interaction'][stat]
    add(1,'initial',l('initial')['agreement'],0,'eq')
    add(1,'uniform',l('base')['agreement'],.65,'gt')
    add(1,'expensive',l('high')['agreement'],.15,'lt')
    add(1,'restored',l('restore')['agreement'],.65,'gt')
    add(2,'linked_choice',x('linked','optimal'),.9,'gt')
    add(2,'separate_agree',x('separate','agreement'),.75,'gt')
    add(2,'separate_choice',x('separate','optimal'),.62,'lt')
    add(3,'linked_gain',x('linked')-x('separate'),.010,'ge')
    add(3,'baseline',data['separate','base']['net']-l('base')['net'],-.0005,'gt')
    add(4,'income_choice',x('score','optimal'),.85,'gt')
    add(4,'income_execution',x('linked')-x('score'),.005,'ge')
    add(5,'books',x('books'),.020,'gt')
    add(5,'books_gap',x('linked')-x('books'),.002,'le')
    add(5,'books_earn',x('books')-x('earn'),.004,'ge')
    add(6,'simple_probe',x('both')-x('earn'),.003,'ge')
    add(6,'cost_extra',data['books','base']['net']-data['ledger','base']['net'],.0008,'ge')
    add(7,'accounts',x('books')-x('counts'),.001,'ge')
    add(8,'carry_base',data['carry','base']['net']-l('base')['net'],-.0005,'gt')
    add(8,'forget',x('linked')-x('carry'),.006,'ge')
    add(9,'discount',l('copy')['copy'],.75,'gt')
    add(9,'reprice',l('withdraw')['optimal'],.9,'gt')
    add(9,'after',tw[6],.70,'ge')
    add(10,'long',tw[13],.30,'ge')
    add(10,'reversed',tw[15],.15,'lt')
    return result


if __name__=='__main__':
    root,dst=map(Path,sys.argv[1:])
    results=contrasts(summarize(root,dst),twins(root,dst))
    save(dst/'review_test.csv',results)
