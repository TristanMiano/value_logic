"""Analyze trained agents, reset identification and real versus virtual gates."""
from pathlib import Path
import sys
from itertools import combinations
from dock_probe import Snapshot, Task, settings, evaluate, active, CODES, delta
from ferry import BASE, worlds, recover, disagree, center, rms, cos, np
from support import table, grade, cka, meanrow


def play(w,d,c,h,alt,st):
    t=Task(w,h,CODES[c],alt)
    z=d['v'+str(st)][:,c].astype(float)
    a,b=np.array(list(combinations(range(z.shape[1]),2))).T
    ref=d['v'+str(st)][:,c^1].astype(float)
    result=dict(
        gain=np.mean([t.score(v) for v in z.swapaxes(0,1)],0),
        pair=disagree(z[:,a],z[:,b],t.idx[:,None]).mean(1),
        other=disagree(z,ref,t.idx[:,None]).mean(1),
        span=rms(center(z)).mean(1),
        corr=cos(center(z),t.v[:,None]).mean(1),
        median_error=rms(z-sum(settings(w,c))[:,None]).mean(1),
        bias_spread=z.mean(-1).std(1))
    if h==BASE and st==4096:
        for tag in ['a','b']:
            x=d[tag+str(st)][:,c]
            y=d[tag+str(st)][:,c^1]
            result[tag]=cka(x[:,a],x[:,b]).mean(1)
            result[tag+'_other']=cka(x,y).mean(1)
            result[tag+'_battery']=cka(delta(x[:,a]),delta(x[:,b])).mean(1)
            result[tag+'_battery_other']=cka(delta(x),delta(y)).mean(1)
    return result


def observ(w,d,fresh,j,sign,c,st,probes):
    t=Task(w,.85,CODES[c],True)
    net=Snapshot(d,st,c)
    z=fresh['v4096'][:,c,0].astype(float)
    r,u=settings(w,c)
    value=recover(net.v,BASE,w.idx)
    out={}
    for n,kind in probes:
        seed=[78332,j,int(sign),c,st,n,['live','shadow','mean','sensor'].index(kind)]
        est,extra=active(net,w,c,kind,n,seed,sign)
        est.update(single=u*0,oracle=u)
        scored=evaluate(net,w,c,est,t)
        for label,a in est.items():
            pred=t.opt(value+(.85-BASE)*a)
            scored[label].update(choice=t.change(pred,z),**extra)
            out[(n,kind,label)] = scored[label]
    return out


def loadblock(work,j):
    out={}
    keys=None
    for sign in [False,True]:
        mode='sign' if sign else 'learn'
        def load(h,alt):
            p=work/(mode+str(round(h*100))+('x' if alt else '')+'_'+str(j)+'.npz')
            with np.load(p) as raw:
                return dict(raw)
        d=load(BASE,False)
        f=load(.85,True)
        if keys is None:
            keys=d['keys']
        assert np.array_equal(keys,d['keys']) and np.array_equal(f['keys'],keys)
        w=worlds(keys)
        for c in range(4):
            for st in (64,1024,4096):
                out['play',mode,34,st,CODES[c]]=play(w,d,c,BASE,False,st)
            out['play',mode,85,4096,CODES[c]]=play(w,f,c,.85,True,4096)
            for st in (64,4096):
                probes=[(128,'live')]
                if st==4096:
                    probes.extend([(16,'live'),(1024,'live')])
                    if not sign:
                        probes.extend([(128,'shadow'),(128,'mean'),(128,'sensor')])
                for tag,a in observ(w,d,f,j,sign,c,st,probes).items():
                    out['probe',mode,st,CODES[c],*tag]=a
        if sign:
            for h in (.45,.49,.50,.51,.55,.66):
                other=load(h,False)
                assert np.array_equal(other['keys'],keys)
                for c in range(4):
                    out['play',mode,round(100*h),4096,CODES[c]]=play(w,other,c,h,False,4096)
    return keys,out


def summarize(work):
    blocks=[]
    keys=[]
    for j in range(0,144,24):
        k,b=loadblock(work,j)
        keys.extend(k)
        blocks.append(b)
        print(j,flush=True)
    assert keys==list(range(61700,61844))
    r,playrows,obs={},{},[]
    for tag,fields in blocks[0].items():
        row={k:np.concatenate([part[tag][k] for part in blocks]) for k in fields}
        r[tag]=row
        if tag[0]=='play':
            _,mode,h,st,c=tag
            playrows[tag]=meanrow(row,optimizer=mode,rate=h,steps=st,contract=c)
        else:
            _,mode,st,c,n,kind,label=tag
            obs.append(meanrow(row,optimizer=mode,steps=st,contract=c,
                               per_offer=n,gate=kind,method=label))
    for name,rows in [('dock_agents',list(playrows.values())),('dock_probe',obs)]:
        tags=list(dict.fromkeys(k for row in rows for k in row))
        table(work,name,[{k:row.get(k,'') for k in tags} for row in rows])
    return keys,r


def claims(work,keys,r):
    def play(field,mode='learn',h=34,c='mixed',st=4096):
        return r['play',mode,h,st,c][field]
    def pair(field,method,gate='live',sign=False,n=128,st=4096):
        return np.mean([r['probe',('sign' if sign else 'learn'),st,c,n,gate,method][field]
                        for c in CODES[:2]],axis=0)
    def sign(method,field='cos',n=128):
        return pair(field,method,sign=True,n=n)
    def close(field,h,st=4096):
        return play(field,'sign',h,'end',st)
    tests=[
        ('baseline_play', play('gain'),'>',.98),
        ('twin_menus',play('other'),'<',.05),
        ('update_recovery',pair('cos','blind'),'>',.95),
        ('update_early',pair('cos','forced',st=64),'>',.96),
        ('unseen_policy',pair('choice','single')-pair('choice','blind'),'>',.12),
        ('advantage_gate',pair('choice','blind')-pair('choice','forced'),'>',.02),
        ('excess_noise',pair('level','blind','sensor')-pair('level','forced','sensor'),'>',.15),
        ('phantom',pair('cos','blind','shadow'),'>',.95),
        ('physical',pair('slope','forced'),'>',.90),
        ('phantom_falsifier',pair('slope','forced','shadow'),'<',.10),
        ('mean_falsifier',pair('slope','forced','mean'),'<',.10),
        ('sign_sweep',sign('sweep'),'>',.88),
        ('sign_cost',sign('sweep')-sign('forced'),'>',.12),
        ('sign_pay',sign('sweep','gain')-sign('forced','gain'),'>',.12),
        ('sign_choice',sign('forced','choice')-sign('sweep','choice'),'>',.05),
        ('sign_long',sign('sweep',n=1024),'>',.97),
        ('plateau_loss',play('gain','sign',34,'flow')-close('gain',34),'>',.20),
        ('flat',close('span',34),'<',.03),
        ('contraction',close('span',34,64)-close('span',34),'>',.04),
        ('majority',close('span',55)-close('span',45),'>',.40),
        ('majority_play',close('gain',55)-close('gain',45),'>',.10),
        ('majority_recovery',close('median_error',66),'<',.10),
        ('critical',close('span',51)-close('span',49),'>',.10)]
    grade(work,'dock_tests',tests,keys)


if __name__=='__main__':
    path=Path(sys.argv[1])
    claims(path,*summarize(path))
