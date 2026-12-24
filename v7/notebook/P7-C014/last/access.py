"""Replay alternative notices over all fitted ears. Favor inaction at ties."""
import sys
import numpy as np
import pandas as pd
from limit import HERE, LOUD, RIGHT, CHARGE, scores


def menu(e,p,fee):
    a = 1.4*(1-e)+(1.2+.8*LOUD**2)*e
    d = .2*(1-2*e)
    D = a+.2*(1-e)+32*e
    h = d/D
    # Values are gain, response at dear fee, response at cheap fee, signed price, route.
    answers = [(0.,0,0,0,'leave'), (d*d/(16*(D-1))-fee,0,0,0,'work')]
    for price in (0.,RIGHT):
        dear,cheap = ((.041,.0015) if price else (CHARGE,CHARGE))
        for x in [h,4*cheap,4*dear]:
            u,v = int(x>4*dear),int(x>4*cheap)
            value = (2*d*x-D*x*x)/16-price-(1-p)*u*dear-p*v*cheap
            answers.append((value,u,v,x/4,'limited' if price else 'general'))
    win = max(answers,key=lambda z:z[0])
    if not p:
        assert abs(win[0]-scores(e,fee)['after'])<1.e-12
    return win


def replay(fee):
    panel = pd.read_csv(HERE/'lessons'/'teachers.csv')
    for (w,method),fit in panel.groupby(['width','teacher']):
        z = []
        for r in fit.itertuples():
            for a,b in [(r.dark,r.light),(1-r.dark,1-r.light)]:
                if a+b==0:
                    continue
                e = b/(a+b)
                menu(e,0.,fee)
                x,i,j,t,kind = menu(e,.1,fee)
                y,u,v,s,other = menu(e,.2,fee)
                assert i<=j and u<=v
                assert kind!='limited' or i==0
                assert other!='limited' or u==0
                assert j-i>=v-u
                assert .00015*(v-u)-1e-12<=x-y<=.00015*(j-i)+1e-12
                row = [i+.1*(j-i),i+.2*(j-i),u+.2*(v-u),.1*(j-i),.2*(v-u),
                       int(t>.001),int(s>.001),x-y]
                z.append(np.array(row)*(a+b)/2)
        names = 'old surprise announced challenge_old challenge_new desire_old desire_new middle_price'
        yield dict(fee=fee,width=w,method=method,**dict(zip(names.split(),np.sum(z,axis=0)/len(fit))))


if __name__=='__main__':
    t = pd.DataFrame(row for fee in [0.,.0034,.004] for row in replay(fee))
    print(t.to_string(index=False))
    t.to_csv(sys.argv[1],index=False,lineterminator='\n')
