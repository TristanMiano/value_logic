"""Pricing study. Pairwise uncertainty over new independent school pairs."""
import sys
from pathlib import Path
import numpy as np
from balance import value,groups,load,joint
from readout import KEYS,WIDTHS,LAWS,LIFE,ARM,LESSONS
from stone import table,grade
from economy import USES,ROLES


def evaluate(root,data):
    tests=[]
    repeated=[]
    add=lambda label,x,m:tests.append((label,x,'>',m))
    def get(name,k='score',w=112,j=1024,s='test'):
        col=LESSONS.index(name)
        a=data[w,j,s][k]
        if k=='score':
            a=a[:,-1]
        if a.ndim==4:
            a=value(a)
        return a[:,:,col].mean(1)
    alt=get('win_level')
    coin=get('coin_level')
    add('center_win',alt-get('win_center'),.01)
    add('center_coin',get('coin_center')-coin,.005)
    add('allow_win',get('win_free')-get('win_center'),.01)
    add('allow_coin',get('coin_free')-coin,.01)
    add('error_coin',get('coin_level','err')-get('coin_free','err'),.02)
    def harm(**kwargs):
        return get('win_level',**kwargs)-get('win_permute',**kwargs)
    add('irrelevant',harm(),.12)
    add('still_plays',get('win_permute','skill'),.93)
    add('small_cost',get('win_permute','skill')-get('win_level','skill'),-.03)
    add('turns',harm()-(coin-get('coin_permute')),.08)
    add('exchange',get('win_other')-get('win_permute'),.12)
    add('expression',coin-get('coin_mirror'),.008)
    add('additional_head',get('win_side')-get('win_permute'),.12)
    add('damage_width',harm()-harm(w=24),.03)
    add('damage_age',harm()-harm(j=128),.04)
    add('damage_transfer',harm(s='bigger'),.10)
    add('fixed',get('win_level','fixed')-get('win_level','fixed',w=24),.04)
    for t in ('win_level','coin_free'):
        old=get(t,w=24)
        add(t+'_short',old-get(t,'short'),.02)
        add(t+'_select',get(t,'pca')-old,.025)
    grade(root,'price',tests,KEYS)
    for (w,j,s),d in data.items():
        if s!='test':
            continue
        valid=joint(d).all(1)
        for i,t in enumerate(LESSONS):
            repeated.append((f'{w}_{j}_{t}',valid[:,i].astype(int),'>',.8,True))
    grade(root,'price_reliable',repeated,KEYS)


def describe(root,data):
    rows,students,bygroup=[],[],[]
    for (w,j,s),d in data.items():
        hdr=dict(domain=s,width=w,age=j)
        active=joint(d)
        for i,(game,arm) in enumerate(ARM):
            who=dict(hdr,game=game,arm=arm)
            own={v:d[v][...,i].mean() for v in ('skill','best','pair_own','own_top','err','level')}
            extra={v:value(d[v][:,:,i]).mean() for v in ('pca','short','fixed')}
            rows.append(dict(who,**own,**extra,full=value(d['score'][:,-1,:,i]).mean(),
                             together=active[:,:,i].all(1).mean()))
            for l in range(3):
                info=dict(who,layer=l+1)
                r={k:d[k][:,l,...,i].mean() for k in ('board','delta','board_original','delta_original')}
                r.update({k:value(d[k][:,l,i]).mean() for k in (
                           'pair','top','resampled','top2','fresh','priced')})
                y=d['score'][:,l,:,i]
                gain=value(y)
                students.append(dict(info,**r,utility=gain.mean(),
                                     gap=np.abs(gain[:,0]-gain[:,1]).mean(),
                                     success=active[:,l,i].mean()))
                for h,name in enumerate(ROLES):
                    bygroup.append(dict(info,goal=name,gain=groups(y)[...,h].mean()))
    table(root,'price_schools',rows)
    table(root,'price_layers',students)
    table(root,'price_jobs',bygroup)


if __name__=='__main__':
    root=Path(sys.argv[1])
    data={(w,j,s):load(root,KEYS,w,j,s,'monitor')
              for w in WIDTHS for j in LIFE for s in LAWS}
    describe(root,data)
    evaluate(root,data)
