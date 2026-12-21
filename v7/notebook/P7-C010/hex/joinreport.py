"""Scores, individual repeatability and joint prediction tests."""
from pathlib import Path
import sys
import numpy as np
from market import benefit,brief,newer,table,grade,VEST
from close import file,ARM
from readout import WIDTHS,LAWS
from balance import value

KEYS=tuple(range(300,364))


def load(root):
    base={}
    for w in WIDTHS:
        for s in LAWS:
            block={}
            for k in KEYS:
                with np.load(file(root,k,w,1024,s)) as z:
                    for key in z.files:
                        block.setdefault(key,[]).append(z[key])
            base[w,s]={k:np.stack(v).astype(float) for k,v in block.items()}
    return base


def primary(root,z):
    both='teach_both'
    single='victory'
    tests=[]
    def metric(t,r='pay',utility=newer,w=112,s='bigger'):
        i=ARM.index(t)
        x=z[w,s][r]
        if r=='pay':
            x=utility(x[:,-1])
        return x[:,:,i].mean(1)
    def add(name,x,m):
        tests.append((name,x,'>',m))
    def difference(arm,**kw):
        return metric(both,**kw)-metric(arm,**kw)
    add('beat_win',difference(single),.02)
    add('beat_close',difference('close'),.015)
    add('beat_win_small',difference(single,w=24),.02)
    for w in WIDTHS:
        add(f'keep_old_{w}',difference(single,utility=brief,w=w),-.015)
    add('new_more',difference(single)-difference(single,utility=brief),.015)
    for name in ARM[4:]:
        add(f'sum_{name}',difference(name),.015 if name=='plus' else .01)
    add('vs_blind',difference('blind'),-.02)
    add('blind',metric('blind')-metric(single),.01)
    add('plays',metric(both,r='play'),.98)
    add('sacrifice',difference('plus_big',r='play'),.05)
    add('slight',metric('plus_quarter',r='play')-metric(single,r='play'),-.005)
    add('home',difference(single,utility=lambda x:benefit(x).mean(-1),s='test'),.005)
    grade(root,'joint',tests,KEYS)
    trials=[]
    for w in WIDTHS:
        data=z[w,'test']
        same=((data['board']>=.75)&(data['delta']>=.75)&(brief(data['pair'])>=.80)).all(1)
        for i,t in enumerate(ARM):
            trials.append((f'{w}_{t}',same[:,i].astype(int),'>',.80,True))
    grade(root,'joint_stability',trials,KEYS)


def describe(root,z):
    teacher=[]
    details=[]
    for (w,s),d in z.items():
        for i,t in enumerate(ARM):
            hdr=dict(game=s,width=w,lesson=t)
            own={k:d[k][...,i].mean() for k in ('own','best','agree','play','risk')}
            more=benefit(d['pay'][:,-1,:,i]).mean((0,1))
            aux=d['side'].mean() if t=='teach_both' else ''
            teacher.append(dict(hdr,**own,aux=aux,old=more[:4].mean(),new=more[4:].mean(),
                              **dict(zip(VEST,more))))
            for l in range(3):
                a={k:d[k][:,l,i].mean() for k in ('board','delta')}
                for name in ('pair','resampled','top','top2','longpair','longtop'):
                    a[name]=brief(d[name][:,l,i]).mean()
                    a['new_'+name]=newer(d[name][:,l,i]).mean()
                for k in ('pay','long'):
                    q=d[k][:,l,:,i]
                    a[k]=brief(q).mean()
                    a[k+'_later']=newer(q).mean()
                    a[k+'_dispute']=np.abs(benefit(q[:,1])-benefit(q[:,0])).mean()
                details.append(dict(hdr,layer=l+1,**a))
    table(root,'joint_jobs',teacher)
    table(root,'joint_layers',details)


if __name__=='__main__':
    out=Path(sys.argv[1])
    z=load(out)
    primary(out,z)
    describe(out,z)
