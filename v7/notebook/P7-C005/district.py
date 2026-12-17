"""Reciprocal authority and negotiated succession under disclosed salaries."""
import numpy as np
from numba import njit
from pathlib import Path
from collections import defaultdict
import sys,time
from divided import SALARY as H, K, NAMES, DESIGN
from book import grade,table

RULES=('public','public_fixed','public_split','public_rare','common_fixed','common','public_unseen','public_tied')
TRIALS=(.0001,.0005,.001,.002)
IDS=tuple(range(821,965))
HEADS=('trade','other','either','joint','upper','implement','pay','own','protect',
       'material','agree','renew','both','eligible','bundle','reluctant','contested',
       'gain','signed','change','waive','limited','waiver','settled','switch',
       'positive','excess','better','reach','expense','saved','charge','matched','replace','refuse','mandate_only','extra','hard','simple','frozen')


@njit(cache=True)
def cap(a):
    return min(H,max(-H,a))


@njit(cache=True)
def bid(a,b,x,y,p):
    return (p*(2*a-x)*x+(1.-p)*(2*b-y)*y)/(4*H)


@njit(cache=True)
def bargain(a,b,c,d,p,fallback=0.):
    # First entry in each pair is a live appointment, second is mandated.
    t=a-c
    u=b-d
    x=cap(c)
    y=cap(d)
    zero=bid(a,b,fallback,0.,p)
    other=bid(c,d,fallback,0.,p)
    if p*t*(x-fallback)+(1.-p)*u*y>=0.:
        return x,y,bid(c,d,x,y,p)-other
    x=cap(a)
    y=cap(b)
    if p*t*(x-fallback)+(1.-p)*u*y<=0.:
        return x,y,bid(a,b,x,y,p)-zero
    if max(abs(a),abs(b),abs(c),abs(d))<=H:
        k=-(p*t*(c-fallback)+(1.-p)*u*d)/(p*t*t+(1.-p)*u*u)
    else:
        lo,hi=0.,1.
        for it in range(58):
            k=(lo+hi)/2.
            if p*t*(cap(c+k*t)-fallback)+(1.-p)*u*cap(d+k*u)<0.:
                lo=k
            else:
                hi=k
    x=cap(c+k*t)
    y=cap(d+k*u)
    return x,y,min(bid(a,b,x,y,p)-zero,bid(c,d,x,y,p)-other)


@njit(cache=True)
def ballots(people,values,fees):
    out=np.zeros((len(fees),2,40))
    size=people.shape[1]
    for i in range(size):
        for j in range(size):
            for pair in (0,1):
                a,b=people[pair,i]
                c,d=people[1-pair,j]
                # In a suspended office ask about installing the officer
                # from the other district versus the automatic cash rule.
                cross=bid(0.,b,0.,cap(d),0.)
                other=bid(0.,d,0.,cap(b),0.)
                own=bid(0.,b,0.,cap(b),0.)
                rev=bid(0.,d,0.,cap(d),0.)
                _,y,price=bargain(0.,b,0.,d,0.)
                x,s,maxpay=bargain(a,b,c,d,.5)
                l,_,active=bargain(a,0.,c,0.,.5)
                # Public return at the respective clients, using a common
                # price premium in *each* of their independent accounts
                u=values[pair]
                v=values[1-pair]
                offer=bid(u,0.,x,s,.5)
                counter=bid(v,0.,x,s,.5)
                material=min(offer,counter)
                u0,v0,material_max=bargain(u,0.,v,0.,.5)
                # Free service-maximizing common alternative, plus the
                # option to preserve it at every live job exactly.
                rx,ry,revision=bargain(a,b,c,d,.5,u0)
                assert revision>=price*.5-1.e-10
                assert abs(revision-min(bid(a,b,rx,ry,.5)-bid(a,b,u0,0.,.5),
                                 bid(c,d,rx,ry,.5)-bid(c,d,u0,0.,.5)))<1.e-9
                repeat=min(bid(u,0.,rx,ry,.5),bid(v,0.,rx,ry,.5))
                assert material_max>=repeat-1.e-10
                # Value of the optional term alone relative to the same
                # contract that turns off this power under mandate
                wa=bid(0.,b,0.,s,.5)
                wb=bid(0.,d,0.,s,.5)
                waiver=min(wa,wb)
                assert min(price,active,maxpay)>=-1.e-10
                assert maxpay+1.e-10>=active
                assert price<=min(own,rev)+1.e-10
                assert price>=min(cross,other)-1.e-10
                assert abs(material_max-bid(u,0.,u0,v0,.5))<1.e-9 or abs(material_max-bid(v,0.,u0,v0,.5))<1.e-9
                assert abs(maxpay-min(bid(a,b,x,s,.5),bid(c,d,x,s,.5)))<1.e-9
                for r in range(len(fees)):
                    f=fees[r]
                    z=out[r,pair]
                    z[0]+=cross>f
                    z[1]+=other>f
                    z[2]+=max(cross,other)>f
                    z[3]+=min(cross,other)>f
                    z[4]+=price>f
                    z[5]+=maxpay>f
                    z[6]+=price
                    z[7]+=own>f
                    z[8]+=min(own,rev)>f
                    z[9]+=material>f
                    z[10]+=material_max>f
                    z[11]+=material_max
                    z[12]+=maxpay
                    z[13]+=active>f
                    z[14]+=maxpay>f>=active
                    paid=maxpay>f
                    z[15]+=paid and waiver< -1.e-12
                    z[16]+=paid and min(wa,wb)<-1.e-12 and max(wa,wb)>1.e-12
                    z[17]+=maxpay-active
                    z[18]+=paid and abs(s)>.01
                    z[19]+=paid and max(wa,wb)>1.e-12
                    z[20]+=paid and waiver>1.e-12
                    z[21]+=paid and material<=f
                    z[22]+=waiver if paid else 0.
                    z[23]+=paid and material>f
                    z[24]+=paid and min(wa,wb)<-1.e-12 and abs(s)>.01
                    z[25]+=price>f and y>0.
                    z[26]+=maxpay>f and maxpay-active>f
                    z[27]+=material_max-max(0.,material-f) if paid else material_max
                    z[28]+=offer-f if paid else 0.
                    z[29]+=s*s/(8*H) if paid else 0.
                    z[30]+=s*s/(8*H) if paid and waiver< -1.e-12 else 0.
                    z[31]+=-(y*y/(4*H)+f) if price>f else 0.
                    z[32]+=-(cap(d)**2/(4*H)+f) if cross>f else 0.
                    z[33]+=revision>f
                    z[34]+=material_max-repeat+f if revision>f else 0.
                    z[35]+=.5*price>f
                    z[36]+=revision
                    z[37]+=revision>f and abs(ry)>.01
                    z[38]+=revision>f and abs(rx-u0)>.01
                    z[39]+=revision>f and abs(ry)>.01 and abs(rx-u0)<1.e-9
    return out/(size*size)


def analyze(weights,v,ids):
    data=[]
    for k in ids:
        j=NAMES.index(k)
        h=weights[:,j,-1]
        gate=h[:,:,-1]
        # Perfect forecasts always. The prospective jobs pay the same
        # tuition in expectation at the two offered propensities.
        old=gate*h[:,:,K+1]*.8
        now=old+gate*h[:,:,K+3]*.8
        actual=v[1,:,:,0].mean(-1)*.8
        if DESIGN[j][0]==0:
            now=now+actual[:,None]
        assert DESIGN[j][4]==0
        data.append(ballots(np.stack([now,old],2),actual,np.array(TRIALS)))
    return np.array(data)


def run(work,n,i):
    d=work/'district_final'/str(n)
    d.mkdir(exist_ok=True,parents=True)
    file=d/f'{i}.npz'
    if file.exists():
        return
    with np.load(work/'divided'/str(n)/f'{i}.npz') as z:
        a=analyze(z['weights'],z['rates'],RULES)
    with open(file.with_suffix('.part'),'wb') as f:
        np.savez_compressed(f,stats=a,heads=HEADS,rules=RULES)
    file.with_suffix('.part').replace(file)


if __name__=='__main__':
    path=Path(sys.argv[1])
    start=time.perf_counter()
    for k in map(int,sys.argv[2:]):
        run(path,8+4*(k//1000),k%1000)
    print(len(sys.argv)-2,'blocks',round(time.perf_counter()-start,2))
