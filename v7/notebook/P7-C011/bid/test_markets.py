"""Assessment of the public market predictions on new terms and new families."""
from seasons import *
KEYS=np.arange(119201,119361)


def intervals(attempts):
    rows=[]
    m=len(attempts)
    for name,x,target in attempts:
        v=np.asarray(x,dtype=float)
        assert np.isfinite(v).all()
        N=v.size
        mean=v.mean()
        sd=v.std(ddof=1)
        if name.startswith('share_'):
            k=int(v.sum())
            assert np.isin(v,[0,1]).all()
            lo,hi=(betadist.ppf(.025/m,k,N-k+1) if k else 0.,
                   betadist.isf(.025/m,k+1,N-k) if k<N else 1.)
        else:
            radius=student.isf(.025/m,N-1)*sd/np.sqrt(N)
            lo,hi=mean-radius,mean+radius
        rows.append((name,N,mean,sd,lo,hi,target,int(lo>target)))
    return pd.DataFrame(rows,columns='name n mean sd low high target clear'.split())


def tests(t):
    divide={k:v.sort_values('key').set_index('key') for k,v in t.groupby(['mode','inherit','rate'])}
    assert all(np.array_equal(v.index.to_numpy(),KEYS) for v in divide.values())
    def pair(m,inh=0):
        return (divide[m,inh,u] for u in ['global','local','equal'])
    g,l,e=pair('none')
    a,b=divide['none',0,'above'],divide['none',0,'below']
    r,s,h=pair('rush')
    q,w,f=pair('smart')
    c,v,y=pair('choice')
    p,j,o=pair('brief')
    u,i,z=pair('choice',1)
    k,m,n=pair('rush',1)
    return intervals([
        ('direct',g.direct,.002),
        ('giveup',-g.appointment,.08),
        ('rival',g.other,.012),
        ('local_edge',g.above,.0075),
        ('global_edge',g.below,.009),
        ('step',.03-g.delta,0.),
        ('near',(l.birth-l.local).abs()*(-1.),-.012),
        ('roots',a.birth-b.birth,.048),
        ('above',a.birth,.022),
        ('below',-b.birth,.015),
        ('space',l.birth-g.birth,.165),
        ('business',g.cash-l.cash,.036),
        ('customer',l.help-g.help,.065),
        ('diversity',e.sd-l.sd,.070),
        ('early',q.first_judge,.045),
        ('share_gained',q.first_judge>0,.56),
        ('share_remain',c.first_judge>0,.46),
        ('mixed',c.first_judge-c.first_shift,.145),
        ('turn',q.first_judge-r.first_judge,.15),
        ('reverse',r.birth-g.birth,.17),
        ('defense',s.birth-l.birth,.11),
        ('loss',r.birth-r.retire,.23),
        ('alt',s.birth-j.birth,.063),
        ('late',v.retire-c.retire,.22),
        ('temporary',v.birth-j.birth,.055),
        ('active',v.bought,.32),
        ('collapse',v.birth-i.birth,.60),
        ('compete',i.cash-v.cash,.081),
        ('reach',v.help-i.help,.20),
        ('negative',-z.retire,.45),
        ('forced',-m.retire,.40),
        ('spread',i.pcost-v.pcost,.06),
        ('open',v.birth-y.birth,.17),
        ('review',w.higher-s.higher,.062),
        ('pressure',r.birth-q.birth,.081)
    ])


def calculate(keys):
    return studied(keys,full=True)


def save(t,folder):
    folder=Path(folder)
    folder.mkdir(exist_ok=True,parents=True)
    rows=[]
    for period in [0,3,15,47,95,151,191]:
        x=pd.DataFrame([v[period] for v in t.paths],columns=COLS)
        x[['rate','mode','inherit']]=t[['rate','mode','inherit']]
        x=x.groupby(['rate','mode','inherit']).mean().reset_index()
        x['generation']=period+1
        rows.append(x)
    u=t.drop(columns=['paths','last'])
    tbs={'cases':u,'means':u.drop(columns='key').groupby(['rate','mode','inherit']).mean().reset_index(),
         'time':pd.concat(rows,ignore_index=True),'tests':tests(t)}
    for k,d in tbs.items():
        d.to_csv(folder/(k+'.csv'),index=False,lineterminator='\n',float_format='%.11g')
    print(tbs['tests'].query('clear==0').to_string(index=False))


if __name__=='__main__':
    # Bounded memory independent per-market computations. Caches already compiled by the pilot.
    u=calculate(KEYS)
    dest=Path(sys.argv[1])
    dest.mkdir(exist_ok=True,parents=True)
    np.savez_compressed(dest/'history.npz',paths=np.stack(u.paths),last=np.stack(u['last']))
    save(u,dest)
