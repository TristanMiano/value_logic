"""Follow-up on background income, vertical and peer copying."""
from contest import *


def battle(keys):
    s,t,S,T=index()
    rows=[]
    for seed in keys:
        for k in (10.,17.,30.,60.):
            for l in (0.,.06):
                for r in (.025,.055):
                    ys=contest(seed,S,T,r,k,refresh=l)
                    for g in (0,10,100,300,599):
                        act,empty,stable,children=ys[g]
                        rows.append(dict(seed=seed,k=k,l=l,r=r,g=g,ready=act,empty=empty,
                              stable=stable,children=children))
    return pd.DataFrame(rows)


def prize(d,k,l=0.,r=.025,g=599):
    return d[(d.k==k)&(d.l==l)&(d.r==r)&(d.g==g)].set_index('seed').stable.sort_index()


def main(folder):
    folder=Path(folder)
    folder.mkdir(exist_ok=True,parents=True)
    arms={f'{k}_{a}':dict(k=float(k),r=.025,arrival=a)
          for k in [10,17,30,60] for a in [0,1]}
    data=history(range(114500,114596),arms)
    games=battle(range(114800,115056))
    data.to_csv(folder/'change.csv',lineterminator='\n',float_format='%.10g',index=False)
    games.to_csv(folder/'play.csv',lineterminator='\n',float_format='%.10g',index=False)
    data.groupby(['arm','start']).mean().drop(columns='seed').to_csv(folder/'wind.csv',lineterminator='\n',float_format='%.10g')
    games.groupby(['k','l','r','g']).mean().drop(columns='seed').to_csv(folder/'battle.csv',lineterminator='\n',float_format='%.10g')
    games[games.g==599].to_csv(folder/'settle.csv',index=False,lineterminator='\n',float_format='%.10g')
    last=data[data.start==700]
    last.to_csv(folder/'wind_end.csv',lineterminator='\n',float_format='%.10g',index=False)
    def x(k,a=0,col='w'):
        return last[last.arm==f'{k}_{a}'].set_index('seed')[col].sort_index()
    tests=[('cold',.10-prize(games,17.),0.),
        ('rich',prize(games,60.),.90),
        ('restore',prize(games,60.)-prize(games,60.,l=.06),.50),
        ('risk',prize(games,17.,r=.055),.90),
        ('w',x(60)-x(10),.25),
        ('pay',x(10,0,'pay')-x(60,0,'pay'),.35),
        ('youth',x(10,0,'p')-x(60,0,'p'),.10),
        ('adult',x(60,0,'adult')-x(10,0,'adult'),.04),
        ('peer',x(60)-x(60,1),.075),
        ('peer_pays',x(30,1,'pay')-x(30,0,'pay'),.05),
        ('spread',(x(60)-x(60,1))-(x(10)-x(10,1)),.06)]
    results=report(tests)
    results.to_csv(folder/'front.csv',index=False,lineterminator='\n',float_format='%.10g')
    print(results.round(5).to_string(index=False))


if __name__=='__main__':
    main(sys.argv[1])
