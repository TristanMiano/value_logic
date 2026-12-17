"""Repeated-fit research tables, one row of test evidence per independent block."""
import sys
from pathlib import Path
import numpy as np
from book import table,grade,interval
from banks import path,inspect,JOBS,NEW
from tutors import NAMES,TIMES,WIDTHS,ROLES
from scarce import RULES,SIZES
from trials import decide,ALLOWED

KEYS=tuple(range(101,153))
NS=(8,12)
CELLS=len(NS)*len(WIDTHS)*len(TIMES)*3*len(NAMES)


def stack(dirs,stem,prefix=''):
    frame={}
    for d in dirs:
        with np.load(d/(stem+'.npz')) as f:
            row={k[len(prefix):]:f[k] for k in f if k.startswith(prefix)}
        if not frame:
            frame={k:[] for k in row}
        assert frame.keys()==row.keys()
        for k,v in row.items():
            frame[k].append(v)
    return {k:np.stack(v).astype(float) for k,v in frame.items()}


def jobs(a,fresh):
    return a[...,NEW if fresh else ~NEW].mean(-1)


def profiles(work,n,w,keys,out,tests,partial):
    dirs=[path(work,n,i) for i in keys]
    for role in ROLES[1:]:
        full=role=='b'
        selected=dirs if full else [d for d,i in zip(dirs,keys) if i<=116]
        frame=stack(selected,f'profile{w}_{role}')
        for t in (0,*TIMES) if full else TIMES:
            for area in ('usual','further') if full else ('usual',):
                p=f'{t}_{area}_'
                h={k[len(p):]:v for k,v in frame.items() if k.startswith(p)}
                assert h['board'].shape==(len(selected),3,len(NAMES))
                if full:
                    goals=h['task'].mean(3)
                    value=jobs(goals,True)
                    learned=jobs(goals,False)
                    held=h['task'][:,:,:,1]
                    shape=h['competence'].mean(1)
                    # Every aggregate must reproduce per-client values.
                    assert np.allclose(goals.mean(-1),h['net'],atol=1.e-6)
                    assert np.allclose(h['by_goal'].mean(-1),h['agree'],atol=1.e-6)
                for j in range(3):
                    for u,name in enumerate(NAMES):
                        label=dict(n=n,width=w,step=t,layer=j+1,teacher=name)
                        idx=np.s_[:,j,u]
                        fields=('board','move','agree','important','net','change','rms')
                        z={k:h[k][idx].mean() for k in fields}
                        flags=h['passed'][idx]
                        if not full:
                            out['variation'].append(dict(**label,only=role,blocks=len(flags),
                                                         passed=flags.mean(),**z))
                            continue
                        extras=('other_board','other_move','scrambled','different','next_student',
                                'own_new','independent_utility','raw_swap','calibrated',
                                'swap_match','mapped_match','effective_rank')
                        z.update({k:h[k][idx].mean() for k in extras})
                        val=value[idx]
                        z.update(competence=shape[:,u].mean(),output=h['output'][:,u].mean(),
                                 new=val.mean(),old=learned[idx].mean(),sd_new=val.std(ddof=1),
                                 fit_b=held[idx].mean(),minimum_pair_net=h['net'][idx].min(),
                                 worst_agreement=h['agree'][idx].min())
                        row=dict(**label,**z,cleared=int(flags.sum()))
                        if area=='usual' and t:
                            ci=interval(flags,CELLS,True)
                            row.update(blocks=len(flags),lower=ci['lower'],upper=ci['upper'],
                                       certified=int(ci['lower']>.8))
                            out['profiles'].append(row)
                        elif area=='further' and t:
                            out['shift'].append(row)
                        elif area=='usual' and u==0:
                            # Exact shared initialization with no rewards yet.
                            assert np.allclose(h['net'][:,j],h['net'][:,j,:1],atol=1.e-5)
                            row['teacher']='all'
                            out['zero'].append(row)
                if not full or t!=TIMES[-1]:
                    continue
                for u,name in enumerate(NAMES):
                    for j,goal in enumerate(JOBS):
                        ids=np.s_[:,2,u,:,j]
                        x=h['task'][ids]
                        out['nets_goals'].append(dict(n=n,width=w,area=area,teacher=name,
                            goal=goal,fresh=int(NEW[j]),fraction=x.mean(),sd=x.mean(1).std(ddof=1),
                            gap=np.abs(x[:,0]-x[:,1]).mean(),agreement=h['by_goal'][:,2,u,j].mean(),
                            gain=h['raw'][ids].mean(),available=h['oracle'][:,j].mean(),
                            direct=frame[area+'_direct'][:,j].mean()))
                for u,name in enumerate(NAMES):
                    # Paired vector for the predeclared final-layer contrasts.
                    partial[n,w,area,name,'ridge']=value[:,2,u]
                    partial[n,w,area,name,'all']=h['net'][:,2,u]
                    partial[n,w,area,name,'raw_swap']=h['raw_swap'][:,2,u]


def rules(work,n,w,keys,out,cube):
    dirs=[path(work,n,i) for i in keys]
    g=stack(dirs,f'probe{w}')
    for area in ('usual','further'):
        for s in SIZES:
            for r in RULES:
                k=f'{area}_{s}_{r}'
                x=g[k]
                names=NAMES if x.shape[1]>1 else ('direct',)
                for u,name in enumerate(names):
                    v=x[:,u]
                    fresh=jobs(v,True)
                    agreement=g[k+'_agree'][:,u].mean() if len(names)>1 and r not in ('ensemble','calibrate') else ''
                    # Only save full secondary menu for ordinary horizon.
                    if area=='usual' or s==256:
                        out['scarce'].append(dict(n=n,width=w,area=area,examples=s,
                            reader=r,teacher=name,avg=v.mean(),old=jobs(v,False).mean(),
                            new=fresh.mean(),sd_new=fresh.std(ddof=1),agreement=agreement))
                    if s==256 and r=='ridge':
                        assert np.allclose(fresh,cube[n,w,area,name,'ridge'],atol=.001)
                    cube[n,w,area,name,r,s]=fresh
                    cube[n,w,area,name,r,s,'all']=v.mean(-1)


def selection(work,n,w,keys,out,cube):
    chosen=[decide(work,n,i,w) for i in keys]
    for label in chosen[0][2]:
        outcome={k:np.stack([z[2][label][k] for z in chosen]) for k in chosen[0][2][label]}
        metric=outcome['replay'].mean(1)
        cube[n,w,'choice',label]=metric
        out['try'].append(dict(n=n,width=w,strategy=label,mean=metric.mean(),
                 sd=metric.std(ddof=1),new=jobs(outcome['replay'],True).mean(),
                 seller=outcome['sale'].mean(),personal=outcome['match'].mean(),
                 further=outcome['further'].mean()))
        for u in ALLOWED:
            out['choose'].append(dict(n=n,width=w,teacher=NAMES[u],strategy=label,
                mean_score=np.mean([a[0][u] for a in chosen]),
                admitted=np.mean([u in a[1] for a in chosen]),
                chosen=np.mean(outcome['id']==u)))


def verdict(n,x,tests):
    def add(tag,v,cut=0):
        tests.append((f'n{n}_'+tag,v,'>',cut))
    def p(name,reg='ridge',s=256,w=32,area='usual'):
        return x[n,w,area,name,reg,s]
    a='one_of_two'
    q=p(a)
    for name in ('same','negated','fixed','related','victories','mixed','blur'):
        add('over_'+name,q-p(name),0 if name in ('mixed','blur') else .025)
    add('future',p(a,area='further')-p('negated',area='further'),.025)
    add('both',p('dual')-q,.01)
    add('rotate',q-p('one_of_many'),-.03)
    add('joint',p('joint')-p('one_of_many'),.04)
    add('tactical',p('joint')-p('direct','compact'),.02)
    add('beat',q-p('direct','compact'))
    add('narrow',q-p(a,w=96))
    add('rescue',p(a,'strong',w=96)-p(a,w=96),.03)
    add('few',p('joint','strong',16)-p('direct','compact',16))
    add('options',p('count')-p('win'),.035)
    for name in ('broad','space','process','blind','broken'):
        add('count_'+name,p('count')-p(name))
    add('over_count',q-p('count'))
    add('cost',q-p(a,'swap'),.20)
    for reg in ('ridge','self','strong'):
        add('transport_'+reg,p(a,'peer')-p(a,reg))
    def s(key):
        return x[n,32,'choice',key]
    add('screen_random',s('stable')-s('random'))
    add('screen_broad',s('stable')-s('broad'))
    add('screen_common',s('stable_all')-s('broad_all'))


def main(work,pilot=False):
    keys=KEYS if not pilot else (0,1)
    from collections import defaultdict
    out=defaultdict(list)
    tests=[]
    x={}
    for n in NS:
        for i in keys:
            out['inspection'].append(inspect(work,n,i))
        for w in WIDTHS:
            print(n,w,flush=True)
            profiles(work,n,w,keys,out,tests,x)
            rules(work,n,w,keys,out,x)
            selection(work,n,w,keys,out,x)
        verdict(n,x,tests)
    tag='pilot_n_' if pilot else 'n_'
    assert len(out['profiles'])==CELLS
    assert len(tests)==60
    for key,val in out.items():
        table(work,tag+key,val)
    grade(work,tag+'tests',tests,keys)


if __name__=='__main__':
    main(Path(sys.argv[1]),'pilot' in sys.argv)
