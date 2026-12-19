"""Block-level tables and checks for plan 12. Run with the GPU environment for imports."""
from pathlib import Path
import argparse
import numpy as np
from teach import STEPS,BASIC,ROLES,scheme
from pupils import FAMILIES,START,PORTS
from extract import load
from support import table,grade,interval
from forecast_school import FORMS,SIZES,WIDTHS,TARGET,PRIMARY,tests
STYLE = scheme(FORMS,BASIC)
GS = ('board','move','decisions','high','disagree')
EXTRA = ('independent','same_fit','different','rotated','costly')
PLAIN = ('raw','tactic','affine','common','slant')
NAMES = ('home','far','adapt')
N_METRICS = len(FAMILIES)


def fetch(root,n,w,role,ids):
    hold = []
    for i in ids:
        with np.load(load(root,n,i,w,role)) as f:
            assert f['forms'].tolist()==list(FORMS) and f['items'].tolist()==list(BASIC)
            assert (int(f['size']),int(f['width']),int(f['trial']),str(f['role']))==(n,w,i,role)
            row = {k:f[k] for k in f.files if k not in ('forms','items','size','trial','width','role')}
            if hold:
                assert set(row)==set(hold[0])
            hold.append(row)
    out = {k:np.stack([p[k] for p in hold]) for k in hold[0]}
    assert all(np.isfinite(a).all() for a in out.values())
    return out


def categories(a):
    return np.stack([a[...,j:k].mean(-1) for j,k in zip(START,START[1:])],-1)


def valid(x,step):
    b,m,d = [x[f'g{step}_{k}'] for k in GS[:3]]
    return (b>=.75)&(m>=.75)&(d>=.80)


def measure(x,step):
    g,h = f'g{step}_',f'm{step}_'
    cols = {col:x[g+col] for col in GS}
    ok = valid(x,step)
    cols['passage'] = ok
    scores = categories(x[g+'gain'])
    cols.update({name:scores[...,j] for j,name in enumerate(FAMILIES)})
    final = {k:v[:,[2,5]].mean(1) for k,v in cols.items()}
    final['all'] = ok.all(1)
    for key in ('board','move','decisions'):
        final['min_'+key] = cols[key].min(1)
    if step==2048:
        for k in EXTRA:
            final[k] = x[g+k][:,[2,5]].mean(1)
        for which in NAMES:
            full = x['q_'+which].mean(1)
            final[which+'_agree'] = x['q_'+which+'_agree'].mean(1)
            final.update({which+'_'+name:full[...,j] for j,name in enumerate(FAMILIES)})
        plus = x[g+'rebound'][:,[2,5]].mean(1)
        final.update({'reg_'+name:plus[...,j] for j,name in enumerate(FAMILIES)})
    final.update({k:x[h+k] for k in ('switch','match','flip')})
    for k,name,port in [('left','own',0),('right','reverse',1),('net','neutral',2),
                        ('direction','signed',3),('net','tomorrow',4),
                        ('net','two',5),('net','price_now',7)]:
        final[name] = x[h+k][...,port]
    return cols,final


def record(root,dest,ids,extra):
    duties,alltests,rows,terms,arms,controls,short,cf = [],[],[],[],[],[],[],[]
    for n in SIZES:
        bank = {}
        for w in WIDTHS:
            base = dict(size=n,width=w)
            x = fetch(root,n,w,'b',ids)
            def add(data,fields):
                for idx,(style,topic) in enumerate(STYLE):
                    data.append(dict(**base,style=style,topic=topic,
                                     **{k:v[:,idx].mean(dtype=float) for k,v in fields.items()}))
            for s in STEPS:
                cols,final = measure(x,s)
                if s==2048:
                    bank[w,s] = final
                    add(rows,final)
                    for idx,(style,topic) in enumerate(STYLE):
                        tag = f'{n}_{w}_{style}_{topic}'
                        duties.append((tag,final['all'][:,idx],'>',.8,True))
                for k,(style,topic) in enumerate(STYLE):
                    info = dict(**base,style=style,topic=topic,step=s)
                    short.append(dict(**info,**{key:final[key][:,k].mean(dtype=float) for key in [
                        'all','min_board','min_move','min_decisions','own','reverse',
                        'neutral','signed','tomorrow','switch',*FAMILIES]}))
                    if s==2048:
                        for j in range(3):
                            terms.append(dict(**info,layer=j+1,
                                **{key:t[:,[j,j+3],k].mean(dtype=float) for key,t in cols.items()},
                                positive=cols['passage'][:,j,k].mean(),
                                negative=cols['passage'][:,j+3,k].mean(),
                                both=cols['passage'][:,[j,j+3],k].all(1).mean()))
                        if w==TARGET and style==PRIMARY:
                            for prompt,idx in [('pos',2),('neg',5)]:
                                score = x['g2048_gain'][:,idx,k].mean(axis=0,dtype=float)
                                cf.append(dict(**info,prompt=prompt,**{f'y{t}':z for t,z in enumerate(score)}))
            for key in PLAIN:
                measures = {}
                for group,summary in [('gain',x['ctrl_'+key+'_gain'])]:
                    measures.update({name:summary[:,j] for j,name in enumerate(FAMILIES)})
                for k,group in enumerate(NAMES):
                    summary = x['ctrl_'+key+'_shift']
                    measures.update({group+'_'+name:summary[:,k*N_METRICS+j] for j,name in enumerate(FAMILIES)})
                measures.update({name:x['ctrl_'+key+'_primary'][:,j] for j,name in enumerate(GS[:3])})
                controls.append(dict(**base,topic=key,**{k:v.mean(dtype=float) for k,v in measures.items()}))
                bank[w,key] = measures
            # Paired perturbations, retaining the all-changed comparison on the same subset.
            for role in ROLES[1:]:
                if role=='b':
                    data = {k:t[:extra] for k,t in x.items()}
                else:
                    data = fetch(root,n,w,role,ids[:extra])
                valid_all = valid(data,2048)
                for k,(style,topic) in enumerate(STYLE):
                    arms.append(dict(**base,form=style,topic=topic,pair=role,
                                     passes=valid_all[:,:,k].all(1).mean(),
                                     **{key:data['g2048_'+key][:,:,k].min(1).mean() for key in GS[:3]}))
            print(n,w,flush=True)
        def call(style,topic,w,s,name):
            if topic in PLAIN:
                return bank[w,topic][name].astype(float)
            return bank[w,s][name][:,STYLE.index((style,topic))].astype(float)
        alltests.extend(tests(n,call))
    assert len(alltests)==66 and len(duties)==228
    for tag,data in [('teachers',rows),('course',short),('all_layers',terms),('perturb',arms),
                     ('plain',controls),('clients',cf)]:
        table(dest,tag,data)
    grade(dest,'reliability',duties,ids)
    grade(dest,'transfer',alltests,ids)


if __name__=='__main__':
    p = argparse.ArgumentParser()
    p.add_argument('root',type=Path)
    p.add_argument('dest',type=Path)
    p.add_argument('--first',type=int,default=100)
    p.add_argument('--last',type=int,default=180)
    p.add_argument('--extra',type=int,default=8)
    a = p.parse_args()
    record(a.root,a.dest,list(range(a.first,a.last)),a.extra)
