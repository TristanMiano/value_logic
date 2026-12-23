"""Would a changed buyer pay to prevent restoration? Diagnostic follow-ups to the planned comparisons."""
from score import *


def obs(keys,g,other):
    v,z,m=levels(g['clear'],roles()['clear'],g[other],roles()[other],prob(PROBS))
    w0=np.zeros(len(keys))
    exposed=v[:,1]-v[:,0]
    for name,w in [('seen',v),('facts',m),('over',1.35*z),('judge',z)]:
        q,r,h=law(z,w)
        for toll in [0.,1e-6,1e-5,1e-4]:
            def path(w,src):
                q,r,h=law(z,w)
                b=src.copy()
                count=np.zeros(len(b))
                firstpay=np.zeros(len(b))
                for i in range(32):
                    new=turnover(q,r,b)
                    worth=h*(new-b)**2/(4*F) # exact in interior, bound outside
                    diff=cost(v,z,w,b,b)-cost(v,z,w,b,new)
                    assert np.min(diff-worth)>-1e-10
                    change=(diff>toll) if toll else (abs(new-b)>1e-12)
                    count+=change
                    if i==0:
                        firstpay=np.maximum(diff-toll,0.)
                    b=np.where(change,new,b)
                return b,count,firstpay
            a,number,gain=path(w,w0)
            old=event(w0,v)==0.
            acquire=old&(event(a,v)==1.)
            premium=a*a*pair(exposed,exposed)/(4*F)
            # Reset implemented at no charge before an informed offer, no further amendment.
            direct=cost(v,v,v,a,w0,k=0)
            assert np.max(abs(direct-premium))<1e-10
            scale=1.35 if name=='over' else 1.
            # Eliminate noise but keep any extra multiplier. Exact execution with full calibration is invariant.
            c,d,_=law(v,scale*v)
            further=turnover(c,d,a)
            x=a.copy()
            for i in range(32):
                x=turnover(c,d,x)
            # Further decisions here always without the additional toll.
            yield pd.DataFrame(dict(other=other,rule=name,toll=toll,batch=(keys-KEY)//QSIZE,a=a,steps=number,
                moved=number>0,new=acquire,gain=gain,bill=toll*number,
                premium=premium,veto=premium>.001,new_veto=(premium>.001)&acquire,
                noise_only=further,again=abs(further-a)>1e-4,
                long=x,new_long=old&(event(x,v)==1.)))


if __name__=='__main__':
    keys,g=collection(BASE/'tables'/'offices.npz')
    frame=pd.concat([x for tag in ('duty','past') for x in obs(keys,g,tag)])
    out=Path(sys.argv[1])
    d=frame.groupby(['other','rule','toll','batch']).mean()
    m=d.groupby(level=[0,1,2]).mean()
    d.to_csv(out/'reset.csv',lineterminator='\n',float_format='%.11g')
    m.to_csv(out/'retained.csv',lineterminator='\n',float_format='%.11g')
    print(m[['a','steps','moved','new','premium','veto','new_veto']].round(6).to_string())
