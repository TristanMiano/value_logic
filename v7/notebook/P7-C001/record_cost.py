"""What a personal pilot can add over a fixed or transferable service."""
from pathlib import Path
import sys
import numpy as np
from sponsor7 import (LENSES,PRICES,CASES,UNITS,COUNT,COST,P,N,unpack,
                      pick,observations,se,premium,save)


def report(work,out):
    rows=[]
    for lens in LENSES:
        u,a=unpack(work,lens,0)
        v,b=unpack(work,lens,1)
        coeffs=dict(sponsor=np.full(len(v),-COST),owner=premium(u,P)-COST)
        nobs=len(CASES)*N+UNITS.sum()
        for price in PRICES:
            for who,coeff in coeffs.items():
                value=observations(b)*coeff-price*UNITS[:,None]
                value-=value[:1].copy()
                own=pick(a,coeff,price,"personal")
                other=pick(a,coeff,price,"others")
                fixed=value.mean(1).argmax()
                static=((observations(a)*coeff-price*UNITS[:,None]).mean(1)).argmax()
                i=np.arange(len(v))
                personal=value[own,i]
                # Net gains do not yet include any charge for pilot or archive access.
                for name,q in (("selected",value[static]),("retrospective",value[fixed]),
                               ("archive",value[other,i]),("direct",np.maximum(coeff,0)*N-coeff*observations(b)[0])):
                    margin=personal-q
                    j=static if name=="selected" else fixed
                    rows.append(dict(lens=lens,price=price,who=who,rival=name,
                        kind=CASES[j][0] if name in ("selected","retrospective") else "",
                        mode=CASES[j][1] if name in ("selected","retrospective") else "",
                        personal=personal.mean(),average=q.mean(),gap=margin.mean(),
                        se=se(margin),wins=(margin>0).sum(),losses=(margin<0).sum(),
                        price_limit=margin.mean()/nobs,budget=nobs))
    save(out/"record_cost.csv",rows)


if __name__=="__main__":
    report(Path(sys.argv[1]),Path(sys.argv[2]))
