"""How much does it buy to probe a preference for the obsolete service?"""
from crowd import *


def bundle(n,t,idx,runs=1024):
    frames=[]
    for i,(mode,tau) in enumerate([('full',None),('seed',None),('full',.05)]):
        # Same independent stream of worlds. Paired across each intervention.
        d=crowd(211000+idx,n,runs,t,mode=mode,do=(0,tau) if tau else None)
        d['t']=t
        d['branch']=['main','fixed_review','home'][i]
        frames.append(d)
    return pd.concat(frames)


def compare(data):
    rows=[]
    for n,panel in data.groupby('n'):
        for t,p in panel.groupby('t'):
            sets={k:g.set_index('world').sort_index() for k,g in p.groupby('branch')}
            a,b,c=(sets[name] for name in ('main','fixed_review','home'))
            assert (a.x0==.05).all() and (a.a0==.0045).all()
            assert (a.x1==c.x1).all()
            # Recovery guarantee at date 1600. Charge .40 on authorizing
            # a program using home records on 95% of all subsequent births.
            act=c.keep-.40
            stop=a.keep
            v=(a.c0-a.a0)/(1-a.x0) # one zero bidder, expected response
            # An alternative: one high-price newborn's parent was inactive.
            S,U=constants()
            p_high=(17+S)*.0455/(17+U*.0045+S*.0455)
            pub=t*(1-p_high)
            res=pd.DataFrame(dict(world=a.index,n=n,t=t,win=stop,
                no_review=b.keep,full=c.keep,down=a['empty'],near=a.x100,
                suppression=stop-b.keep,home=act,review=(1-v)*act+v*stop,
                record=pub*act+(1-pub)*stop))
            rows.append(res)
    return pd.concat(rows)


def score(d):
    def by(n,t):
        return d[(d.n==n)&(d.t==t)].set_index('world').sort_index()
    q=[]
    for n,y in [(32000,.42),(512000,.84)]:
        a,b=by(n,.12),by(n,.6)
        q.append((f'more_{n}',a.win-b.win,y))
        q.append((f'rescue_{n}',b.full-b.win,.57))
        z=(a+b)/2
        for alternative in ['win','home']:
            q.append((f'judge_{alternative}_{n}',z.review-z[alternative],.02))
        q.append((f'ancestry_{n}',z.review-z.record,.015))
    a=by(32000,.6)
    q.extend([('residual',a.win,.14),('dormant',a.suppression,.12),
              ('small',by(2000,.6).win-by(512000,.6).win,.12),
              ('reverse',by(512000,.12).win-by(2000,.12).win,.42)])
    assert all(len(v)==1024 for l,v,k in q)
    return report(q)


def main(root):
    root=Path(root)
    root.mkdir(exist_ok=True,parents=True)
    arr=[]
    for i,n in enumerate((2000,32000,512000)):
        for j,t in enumerate((.12,.6)):
            arr.append(bundle(n,t,i*2+j))
            print(n,t,flush=True)
    data=pd.concat(arr)
    data.to_csv(root/'rescue_full.csv',index=False,lineterminator='\n',float_format='%.10g')
    d=compare(data)
    d.groupby(['n','t']).mean().drop(columns='world').to_csv(root/'diagnose.csv',lineterminator='\n',float_format='%.10g')
    d[['world','n','t','win','no_review','full','down','near']].to_csv(root/'responses.csv',
                                        index=False,lineterminator='\n',float_format='%.10g')
    result=score(d)
    result.to_csv(root/'test_recovery.csv',index=False,lineterminator='\n',float_format='%.10g')
    print(result.round(4).to_string(index=False))


if __name__=='__main__':
    main(sys.argv[1])
