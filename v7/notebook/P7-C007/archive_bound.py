"""Independent price bound. No dynamic solver or numerical package required."""
import csv
from itertools import product
from pathlib import Path
from fractions import Fraction


def read(folder,name):
    with (folder/(name+'.csv')).open(encoding='utf-8') as f:
        return list(csv.DictReader(f))


def compare(folder):
    def rates(row,prefix):
        v = [int(row[prefix+str(i)]) for i in range(5)]
        assert all(0<=x<=scale for x in v)
        return v

    scale = 10**6
    rows = read(folder,'profiles')
    menu = {int(x['code']):rates(x,'v') for x in read(folder,'messages')}
    assert set(menu).issubset(set(range(32)))
    n = len(rows)
    y = [rates(r,'y') for r in rows]
    z = [menu[int(r['code'])] for r in rows]
    # Half unit per rounded coordinate for the true rate and for the forecast.
    error = sum((abs(a-b)+1)**2 for v,w in zip(y,z) for a,b in zip(v,w))
    worst = Fraction(error,2*n*5*scale**2)
    lows = []
    for bits in product((0,1),repeat=4):
        tab = [0,*bits]
        field = 'p'+''.join(map(str,tab))
        pi = [int(x[field]) for x in rows]
        assert sorted(pi)==list(range(n))
        total = 0
        for i,j in enumerate(pi):
            diff = [(a-b)*(1-2*k) for a,b,k in zip(y[i],y[j],tab)]
            # All possible unrounded differences in integer units are within 1.
            total += min(sum(max(0,s*d-1)**2 for d in diff) for s in (1,-1))
        lows.append(Fraction(total,8*n*5*scale**2))
    assert min(lows)-worst>Fraction(1,10**6)
    print(n,len(menu),'profile upper',float(worst),'scale lower',float(min(lows)))


if __name__ == '__main__':
    compare(Path(__file__).with_name('tables'))
