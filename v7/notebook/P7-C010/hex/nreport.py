"""Summarize all new training fee interventions."""
from pathlib import Path
import sys
import numpy as np
from noise import OPTIONS,KEYS,filename,table,grade


def read(root):
    pack={}
    for key in KEYS:
        with np.load(filename(root,key)) as f:
            for name in f.files:
                pack.setdefault(name,[]).append(f[name])
    return {k:np.stack(v).astype(float) for k,v in pack.items()}


def test(root,z):
    def val(arm,tag='pay',l=2):
        p=z[tag]
        if p.ndim==4:
            p=p[:,l]
        return p[...,OPTIONS.index(arm)].mean(1)
    a=val('honest')
    b=val('plain')
    c=val('new')
    tests=[('fixed',a-b,'>',.12),('random',a-c,'>',.12),('bound_low',c-b,'>',-.035),
           ('bound_high',c-b,'<',.035),('batch',val('sixteen')-c,'>',.06),
           ('expectation',val('zero')-c,'>',.10),('project',val('ignore')-b,'>',.10),
           ('split',val('independent')-b,'<',.08),
           ('leaky',val('leaky_bad')-b,'>',.025),
           ('interaction',val('leaky_bad')-b-val('leaky_good')+a,'>',.02),
           ('middle',val('honest','positive',1)-val('plain','positive',1),'>',.15),
           ('plays',val('honest','own')-val('plain','own'),'<',.02)]
    grade(root,'noise',tests,KEYS)
    passed=((z['board']>=.75)&(z['delta']>=.75)&(z['pair']>=.8))
    grade(root,'noise_stability',[(name,passed[:,:,i].all(1).astype(int),'>',.8,True)
                               for i,name in enumerate(OPTIONS)],KEYS)
    rows=[]
    units=[]
    for i,name in enumerate(OPTIONS):
        for l in range(3):
            a=z['pay'][:,l,:,i]
            data={k:(v[:,l,...,i] if k not in ('own','best','vote')
                         else v[...,i]).mean() for k,v in z.items()}
            rows.append(dict(treatment=name,layer=l+1,**data,pass_pair=passed[:,l,i].mean(),
                     gap=np.abs(a[:,0]-a[:,1]).mean(),
                     p10=np.quantile(a,.1),p90=np.quantile(a,.9)))
    table(root,'noise_layers',rows)


if __name__=='__main__':
    root=Path(sys.argv[1])
    test(root,read(root))
