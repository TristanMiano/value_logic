"""Private probes, prospective tests and changes in the same individual."""
from pathlib import Path
import sys
import numpy as np
from private_prices import panel_view, N, GRID, H, ALPHA, shifts, chances
from measure import table, contrasts


def pair(x):
    return x.reshape(-1,2).mean(axis=1)


def similar(y):
    # x and -x for the two parties. The common action region is the
    # interval between their indifference prices, over a range of two.
    joint = np.sort(y[0::2]+y[1::2],axis=1)
    return joint @ (2*np.arange(N)-N+1) / N**2


def summarize(work,i,mode,ages=range(1,8)):
    run = np.load(work/f'recover_{i}_{mode}.npz')
    law = np.repeat(run['laws'],2,axis=0)
    V = run['Y']
    acts = run['actions']
    true = shifts(law @ chances())
    u,rows = {},[]
    for age in ages:
        y=V[:,age,0]
        f=panel_view(y,law)
        base=.5*abs(law-1/3).sum(axis=-1)
        gap = np.mean(np.abs(y[0::2]-y[1::2]),axis=1)
        same = similar(y)
        active=V[:,age,1]
        net = (active*(H*true-active*.5)).mean(axis=1)
        gross = .5*np.var(H*true,axis=1)
        offer = f['bid'].reshape(-1,2)
        both = np.all(offer>.001,axis=1)
        u[age] = dict(**f,base=base,similar=same,both=both,net=net)
        chosen=f['est'].argmax(axis=1)
        counts=np.bincount(chosen,minlength=3)
        p=f['price'].mean(axis=0)
        dif=(f['est'][:,0]-f['est'][:,2])
        h1=law[:,0]-law[:,2]
        rows.append(dict(i=i,variant=mode,n=len(same),age=age,mean_error=f['tv'].mean(),
             baseline=base.mean(),first=p[0],second=p[1],third=p[2],
             choose1=counts[0],choose2=counts[1],choose3=counts[2],
             bid=f['bid'].mean(),both=both.mean(),same=same.mean(),
             aligned=np.mean(same>0),gap=gap.mean(),
             weak=f['first'].mean(),strong=f['last'].mean(),
             flip=f['flip'].mean(),reverse=f['reverse'].mean(),
             decrease=f['decrease'].mean(),active=f['selected'].mean(),
             conditional=acts[:,age,1].mean(),terms=acts[:,age,0].mean(),
             added_if=acts[:,age,2].mean(),drop=acts[:,age,3].mean(),
             fresh_net=net.mean(),fresh_opt=gross.mean(),
             advantage=(base-f['tv']).mean(),
             nonzero_diff=np.mean(np.sign(dif)==np.sign(h1))))
    return rows,u


def main(work):
    u,headers,time = {},[],[]
    for mode in ['basic','founder','free']:
        for i in range(6):
            records,u[i,mode]=summarize(work,i,mode)
            headers.append(records[-1])
            time.extend(records)
    table(work,'recover_summary',headers)
    table(work,'recover_time',time)
    def k(i,key,age=7,mode='basic'):
        return u[i,mode][age][key]
    items = [
        ('all',pair(k(2,'tv')),'<',.10),
        ('one',pair(k(0,'tv')),'<',.25),
        ('two',pair(k(1,'tv')),'>',.45),
        ('mixture',pair(k(5,'base')-k(5,'tv')),'>',.03),
        ('both',k(2,'both'),'>',.75),
        ('founder',pair(k(2,'bid',mode='founder')),'<',.0001),
        ('free',pair(k(2,'bid',mode='free')),'<',.0001),
        ('same',k(2,'similar'),'>',.04),
        ('grow',pair(k(2,'bid',6)-4*k(2,'bid',2)),'>',0.),
        ('flip',pair(k(3,'flip')),'<',.40)]
    report=contrasts(work,'recover_tests',items)
    print(sum(x['cleared'] for x in report),'of',len(items))


if __name__=='__main__':
    main(Path(sys.argv[1]))
