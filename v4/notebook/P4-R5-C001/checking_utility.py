"""Exact exercise, preference-anchor and physical-query comparison in two indistinguishable files."""

from fractions import Fraction as F
from itertools import product
import json
from math import comb
from pathlib import Path


def main():
    fee=F(15,100)
    worlds=[(F(3,5),F(1,2),F(6,25)),(F(3,4),F(2,5),F(12,125))]
    prices=[]
    for utility,marginal,joint in worlds:
        prices.append([utility*marginal,2*utility*marginal+(1-2*utility)*joint])
        assert max(F(0),2*marginal-1)<=joint<=marginal
    assert prices[0]==prices[1]
    a,b=(x[2] for x in worlds)
    baseline=max(0,(a+b)/2-fee)
    perfect=(max(0,a-fee)+max(0,b-fee))/2-baseline
    assert perfect==F(27,1000)
    out={}
    for n in range(7):
        gain=F(0)
        for k in range(n+1):
            pa=comb(n,k)*a**k*(1-a)**(n-k)
            pb=comb(n,k)*b**k*(1-b)**(n-k)
            gain+=max(F(0),pa*(a-fee)+pb*(b-fee))/2
        # Entire joint outcomes supply a stronger free physical control.
        full=F(0)
        laws=[(1-2*m+j,m-j,m-j,j) for _,m,j in worlds]
        for trace in product(range(4),repeat=n):
            pa=pb=F(1)
            for idx in trace:
                pa*=laws[0][idx]
                pb*=laws[1][idx]
            full+=max(F(0),pa*(a-fee)+pb*(b-fee))/2
        out[n]=dict(joint_predicate=str(gain-baseline),both_raw_bits=str(full-baseline))
    assert out[1]["both_raw_bits"]==out[2]["both_raw_bits"]=="0"
    assert F(out[3]["joint_predicate"])>0
    def future_values(first,second):
        # Observe the prior judge before an independent uniformly priced new ticket.
        value=sum((x-y)**2/(x+y) for x,y in zip(first,second) if x+y)*(a-b)**2/16
        classification=F(1,2)+sum(abs(x-y) for x,y in zip(first,second))/4
        fixed=sum(max(F(0),x*(a-fee)+y*(b-fee)) for x,y in zip(first,second))/2-baseline
        return dict(random_fee=str(value),fixed_fee=str(fixed),type_accuracy=str(classification))
    instruments={"perfect_preference":([F(1),F(0)],[F(0),F(1)]),
                 "physical_conjunction":([a,1-a],[b,1-b]),
                 "both_physical_bits":laws,
                 "balanced_survey":([F(7,10),F(3,10)],[F(3,10),F(7,10)]),
                 "rare_disclosure":([F(3,10),F(7,10)],[F(0),F(1)])}
    additional={key:future_values(*instrument) for key,instrument in instruments.items()}
    assert F(additional["rare_disclosure"]["random_fee"])>F(additional["balanced_survey"]["random_fee"])
    assert F(additional["rare_disclosure"]["fixed_fee"])<F(additional["balanced_survey"]["fixed_fee"])
    # Sources with equal-mean posteriors at one midpoint or its enclosing
    # quotes tie on the whole sampled grid while attaining the h/4 error.
    h=F(1,10)
    midpoint=F(1,2)
    def call(post,cost):
        return sum(max(F(0),x-cost) for x in post)/len(post)
    concentrated=[midpoint]
    spread=[midpoint-h/2,midpoint+h/2]
    for i in range(-4,6):
        strike=midpoint-h/2+i*h
        assert call(spread,strike)==call(concentrated,strike)
    grid_gap=call(spread,midpoint)-call(concentrated,midpoint)
    assert grid_gap==h/4
    # A source-identification action reaches the universal downstream error bound.
    physical_gap=a-b
    signal=F(1,2)+h/(2*physical_gap)
    induced=[b+physical_gap*(1-signal),b+physical_gap*signal]
    assert induced[1]-induced[0]==h and (signal-F(1,2))==h/(2*physical_gap)
    for i in range(-2,4):
        strike=induced[0]+i*h
        assert call(induced,strike)==call([(a+b)/2],strike)
    data=dict(finite_grid=dict(spacing=str(h),missed_advantage=str(grid_gap),
                               source_identification_gain=str(signal-F(1,2))),verification_contracts=additional,normalized_quotes=list(map(str,prices[0])),uncalibrated_net=str(baseline),
              calibrated_gain=str(perfect),verification_value=out)
    Path("checking_utility.json").write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8",newline="\n")


if __name__=="__main__":
    main()
