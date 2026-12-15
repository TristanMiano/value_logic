"""Exploratory exact line audit of the two saved fitted buyers."""
from line_proof import Network,Q,constant,dyadic,cat,value,np
from pathlib import Path
import math

def segments(net,x,query,lo,hi):
    path=[]
    for h,s,t in net.path(x,dyadic(query),lo,hi,False):
        for z,l,u in net.pieces(h,8,s,t):
            a,b=value(z,l),value(z,u)
            assert not path or (path[-1][1]==l and path[-1][3]==a)
            path.append((l,u,a,b))
    return path

def stats(raw,center):
    roots=set()
    knots=set()
    peak=[]
    T=math.log(3.)
    flat=0
    bends=[]
    last=None
    for l,u,a,b in raw:
        if not a:
            roots.add(l)
        if not b:
            roots.add(u)
        if a*b<0:
            roots.add(l-a*(u-l)/(b-a))
        if a==b==0:
            flat+=1
        slope=(b-a)/(u-l)
        if last is not None and last!=slope:
            knots.add(l)
            bends.append((last-slope,l))
        last=slope
        peak.extend([(a,l),(b,u)])
    ordered=sorted(roots)
    interior=[x for x in roots if x not in knots]
    good=len(ordered)==2 and not flat and raw[0][2]<0 and raw[-1][3]<0 and max(peak)[0]>0
    score,where=max(peak)
    assert not good or any(ordered[0]<v<ordered[1] for v in knots)
    return [len(raw),len(knots),len(roots),len(interior),flat,int(good),
            max(abs(float(u)-x) for u,x in zip(ordered,(center-T,center+T))) if good else np.nan,
            abs(float(where)-center) if good else np.nan,
            min((abs(float(v)-center) for v in knots),default=np.nan),
            abs(float(max(bends)[1])-center) if bends and max(bends)[0]>0 else np.nan,
            np.mean([abs(float(v)-center) for v in knots]) if knots else np.nan,
            abs(float(sum(roots)/2)-center) if good else np.nan,
            np.mean([abs(float(v)-center) for v in knots if ordered[0]<v<ordered[1]]) if good else np.nan]

def inspect(path):
    with np.load(path,allow_pickle=False) as file:
        n=Network([file["w"+str(i)] for i in range(12)])
        h=[n.fixed(constant(z),0) for z in file["base"]]
        rows=[]
        levels=np.array([[1. if u&(1<<i) else 1/9 for i in (0,1)] for u in range(4)])
        asks=((.9,.08),(1.,.03),(9.,.03))
        tests=file["tests"]
        for a in range(4):
            variants=[(0,h[a],levels[a])]
            for b in range(4):
                z=n.fixed(cat(h[a],h[b]),4)
                for k in (1,2):
                    variants.append((k,z,levels[a]*levels[b]))
            for j,state,factors in variants:
                for i in (0,1):
                    center=-math.log(factors@np.array(asks[j])[::1-2*i])
                    lo,hi=[Q(center+g*math.log(3.)) for g in (-2,2)]
                    p=segments(n,state,tests[j,i],lo,hi)
                    rows.append(stats(p,center))
        v=np.array(rows)
        assert len(v)==72
        print(int(file["seed"]),"pieces kinks roots interior flat windows",
              v[:,:6].sum(0).astype(int))
        print("median pieces, kinks, roots, interior, flat, windows; maximum-endpoint error, peak error, nearest kink, largest downward bend, mean over knots, midpoint, mean between roots")
        print(np.nanmedian(v,axis=0))
        print("windows with both ends within .1, .25, .5",[(v[:,6]<=t).sum() for t in (.1,.25,.5)])
        print("windows with peak within .1, .25, .5",[(v[:,7]<=t).sum() for t in (.1,.25,.5)])
        print("largest downward within .1, .25, .5",[(v[:,9]<=t).sum() for t in (.1,.25,.5)])
        print("midpoint within .1, .25, .5",[(v[:,11]<=t).sum() for t in (.1,.25,.5)])
    return v

if __name__=="__main__":
    for flag in (1,0):
        inspect(Path(__file__).with_name("wire."+str(flag)+".npz"))
