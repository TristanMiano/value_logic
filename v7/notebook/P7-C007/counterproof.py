"""Exact two-position memory and update verification. Python standard library."""
from fractions import Fraction
from itertools import product
from pathlib import Path
import json
import sys

from barriers import pair,bounds,include,require,prefer,curve,update


def check_both(data):
    bit = list(product((-1,1),repeat=2))
    genes = data['genes']
    require(len(genes)==4 and all(len(row)==10 for row in genes))
    g = [[pair(w) for w in row] for row in genes]
    boxes = [bounds(l,h) for l,h in zip(data['lower'],data['upper'])]
    require(len(boxes)==4)
    radius,center,band = [Fraction(data[k]) for k in ('radius','center','band')]
    require(radius>=0 and 0<=band<1)
    initial = [(curve(row[0][0])[0],curve(row[0][1])[1]) for row in g]
    for k,(a,b) in enumerate(bit):
        prompt = list(map(pair,[1,a,b,'13/20']))
        w = initial
        for _ in range(6):
            w = update(g,w,prompt)
        include(w,boxes[k])
        prefer(boxes[k],a,1)
        prefer(boxes[k],b,2)
        for r,s in product((-1,0,1),repeat=2):
            small = [1,r or -band,s or -band,center-radius]
            large = [1,r or band,s or band,center+radius]
            z = bit.index((r or a,s or b))
            include(update(g,boxes[k],bounds(small,large)),boxes[z])
    return True


if __name__ == '__main__':
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('pair.json')
    record = json.loads(path.read_text(encoding='utf-8'))
    check_both(record)
    print('verified all four starts, eight price comparisons and 36 transitions')
