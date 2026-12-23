"""Separate scalar contract enumeration and reconstruction of donor contrasts. Codex (GPT-6)."""
import argparse
import csv
from itertools import product
import math
from pathlib import Path

import numpy as np

from deed import MARGINS, N, evaluate, offer


def check_rights():
    for jobs in (1,8):
        fractions = [sum(x)/jobs for x in product((0,1), repeat=jobs)]
        for fee,cost in ((.15,.02),(.18,.02),(.045,.02),(.15,.0001),(.30,2.)):
            for est in (.7,.5,.3,.05,-.12):
                true = .425
                scored = offer(np.array([est]), np.array([true]), jobs, fee, cost)
                # Every nondecreasing permission rule is a threshold in the count.
                prices = [0.,est/2-fee] + [
                    sum((est*f-fee)*(round(f*jobs)>=k) for f in fractions)/len(fractions)-cost
                    for k in range(jobs+2)]
                order = [0,1] + list(range(jobs+3,1,-1))
                winner = max(order, key=lambda k: round(prices[k],12))
                permitted = [winner==1 or (winner>1 and round(f*jobs)>=winner-2)
                             for f in fractions]
                actual = sum((true*f-fee)*g for f,g in zip(fractions,permitted))/len(fractions)
                expected = actual - cost*(winner>1)
                assert abs(scored['realised'][0]-expected)<1e-12
                assert scored['inspect'][0] == (winner>1)
                assert scored['release'][0] == bool(permitted[0])
    # A random opposing occupation gives exact changes after averaging the three shifts.
    for state,lesson,bare in product(range(4), repeat=3):
        in_old = int(lesson==state)-int(bare==state)
        shifted = sum(int((lesson+x)%4==state)-int((bare+x)%4==state) for x in (1,2,3))
        assert shifted==-in_old


def check_outputs(folder, replay=False):
    def read(name):
        with (folder/name).open(encoding="utf8") as f:
            return list(csv.DictReader(f))
    original = read("deed_pairs.csv")
    scores = read("deed_bounds.csv")
    conditions = read("offers.csv")
    keys = read("deed.csv")
    assert len(scores)==6 and len(original)==N
    offices = {r['case']:r for r in keys}
    arms = {(r['case'],r['menu']):r for r in conditions}
    for arm,block in offices.items():
        for name in ('substitute','solo','cheap_audit'):
            assert not float(arms[arm,name]['release'])
        assert float(arms[arm,'preservation']['release'])==1.
        assert abs(float(block['exact_child']) + 3*float(block['exact_old']))<3e-7
    predicted = [
        float(arms['A','many']['always'])-float(arms['A','single']['always']),
        float(arms['A','single']['inspect'])-float(arms['A','many']['inspect']),
        float(offices['A']['joint']),float(offices['A']['roles'])-float(offices['A']['aligned']),
        float(arms['T','opaque']['always'])-float(arms['C','opaque']['always']),
        float(arms['T','opaque']['always'])-float(arms['V','opaque']['always'])]
    for row,shift,(label,goal,width) in zip(scores,predicted,MARGINS):
        assert row['test']==label
        measured = [int(r[label])/100 for r in original]
        assert max(map(abs, measured))<=1.
        mean = sum(measured)/N
        assert abs(shift-mean)<=1e-7 and abs(float(row['mean'])-mean)<=1e-7
        lower = mean-width*math.sqrt(math.log(120)/(2*N))
        assert abs(lower-float(row['lower']))<=1e-7
        assert int(lower>goal)==int(row['cleared'])
    if replay:
        a,b,c = evaluate()
        for left,right in [(a,keys),(b,conditions)]:
            for r,s in zip(left,right):
                for k,v in r.items():
                    if isinstance(v,str):
                        assert v == s[k]
                    else:
                        assert abs(v-float(s[k]))<=1e-7
        np.testing.assert_array_equal(np.rint(c*100),[[int(v) for v in r.values()] for r in original])


if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('out',type=Path)
    parser.add_argument('--replay',action='store_true')
    options = parser.parse_args()
    check_rights()
    check_outputs(options.out, options.replay)
    print('Price menus, role effect and all six bounds OK')
