"""Sufficient robustness tests for possible error in every job payoff under the fixed games."""
from votes import *


def audit(src):
    d=np.load(src/'families.npz')
    keys=d['keys']
    g=dict(zip(LABELS,d['g'].astype(float)))
    rows=[]
    for h in (2,12):
        data=pd.concat([r for i in range(0,len(keys),256)
                for r in compare_grids({k:v[i:i+256] for k,v in g.items()},'duty',8,h)])
        for tag,q in data.groupby('rule'):
            for xi in (1.e-10,1.e-9,1.e-8,1.e-7,1.e-6,1.e-5):
                robust=q.near>2.*h*xi
                cert=robust&(abs(q.net-1.e-5)>2.*xi)
                rows.append(dict(rule=tag,jobs=h,xi=xi,plans=robust.mean(),purchase=cert.mean(),
                             yes=(cert&q.offer).mean(),no=(cert&~q.offer).mean()))
    return pd.DataFrame(rows)


if __name__=='__main__':
    src,out=map(Path,sys.argv[1:])
    x=audit(src)
    x.to_csv(out/'sensitivity.csv',index=False,lineterminator='\n',float_format='%.12g')
    print(x[x.rule=='over'].round(9).to_string(index=False))
