"""Use a single prospective, one-job quote to recover both twelve-vote paths."""
from standby import *
from fractions import Fraction as Q


def segment(x,omit=None,H=12):
    # x=16 times the center of the least-squares prediction on the two scores.
    lo=Q(0)
    hi=Q(16)
    grid=[a for a in range(17) if a!=omit]
    past={a:() for a in grid}
    for time in range(H):
        paths=[(a,)+past[a] for a in grid]
        for a in grid:
            items=[]
            for p in paths:
                # Each candidate loss times 27 in units of squared grid steps,
                # removing a common term, is intercept plus slope times x.
                intercept=27*sum(z*z for z in p)-40*a*sum(p)
                slope=-14*sum(p)
                items.append((intercept+slope*x,p,intercept,slope))
            _,best,f,g=min(items)
            past[a]=best
            for _,p,s,t in items:
                if g==t:assert f<=s
                elif g>t: hi=min(hi,Q(s-f,g-t))
                else:lo=max(lo,Q(s-f,g-t))
    assert lo<=x<=hi
    return past[0],lo,hi


def diagnose(src,out):
    g,u,_=np.load(src/'families.npz')['g'].astype(float)
    v,z,m=levels(g,roles()['clear'],u,roles()['duty'],prob(PROBS))
    w=1.35*z
    full,index=list(trajectory(z,w,np.arange(17),16))[-1]
    smaller,_=list(trajectory(z,w,np.delete(np.arange(17),10),16))[-1]
    # The optimum b=(7/27)*r of the single unconstrained voter at a=0.
    b,_,n=law(z,w,0.)
    r=b*27/7
    assert r.min()>0 and r.max()<1
    unused=(index&(1<<10))==0
    predicted=np.zeros(len(r))
    seen=np.zeros(len(r),dtype=bool)
    rows=[]
    for i in np.argsort(r):
        if seen[i]:continue
        x=Q(float(16*r[i]))
        a,lower,upper=segment(x)
        d,left,right=segment(x,10)
        L=max(left,lower)/16
        R=min(right,upper)/16
        keep=(r>float(L))&(r<float(R))
        assert keep[i] and not seen[keep].any()
        seen|=keep
        assert np.all(unused[keep]==(10 not in a))
        # Average difference in the founder's original normalized squared loss.
        def error(p):return np.mean((np.array(p)/16-b[keep,None])**2,1)
        predicted[keep]=(error(a)-error(d))*n[keep]/(4*F)
        rows.append(dict(left=str(L),right=str(R),low=float(L),high=float(R),cases=keep.sum(),
              before=' '.join(map(str,a)),after=' '.join(map(str,d)),unused=10 not in a,
              gain=predicted[keep].mean()))
    diff=abs(predicted-(smaller-full))
    assert seen.all() and diff.max()<1.e-12
    frame=pd.DataFrame(rows)
    print('bounds',len(frame),'error',diff.max(),'range',r.min(),r.max())
    print(frame.sort_values('cases',ascending=False).head(6).to_string(index=False))
    frame.to_csv(out/'limits.csv',index=False,lineterminator='\n',float_format='%.14g')


if __name__=='__main__':
    diagnose(Path(sys.argv[1]),Path(sys.argv[2]))
