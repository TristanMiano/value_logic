"""How many reference rates suffice when one judge may take several readings?"""
from fractions import Fraction as F
from itertools import product
from math import comb,prod


def response(x,coeff):
    k=len(coeff)-1
    return sum(c*comb(k,j)*x**j*(1-x)**(k-j) for j,c in enumerate(coeff))


def lagrange(x,nodes):
    return [prod((x-b)/(a-b) for b in nodes if a!=b) for a in nodes]


def contrast_law(x,target,nodes,coeff):
    weights=lagrange(x,nodes)
    size=sum(map(abs,weights))
    cout=(1+size)/2
    result={}
    for j,w in enumerate(weights):
        if w==0:
            continue
        p,q=response(target,coeff),response(nodes[j],coeff)
        for y,z in product((0,1),repeat=2):
            outcome=((y-F(1,2))-size*(1 if w>0 else -1)*(z-F(1,2)))/cout
            prob=abs(w)/size*(p if y else 1-p)*(q if z else 1-q)
            result[outcome]=result.get(outcome,0)+prob
    assert sum(result.values())==1 and min(result)>=-1 and max(result)<=1
    mean=sum(x*p for x,p in result.items())
    raw_diff=response(target,coeff)-response(x,coeff)
    assert mean==raw_diff/cout
    assert sum(x*y*p*q for x,p in result.items() for y,q in result.items())==mean**2
    return size,mean**2


def main():
    nodes=[F(0),F(1,2),F(1)]
    straight=[F(0),F(1,2),F(1)]
    bent=[F(0),F(17,24),F(1)]
    assert response(F(2,5),bent)==response(F(1,2),straight)==F(1,2)
    print("two worlds with the same two endpoint standards and target trade rate")
    for true,coeff in ((F(1,2),straight),(F(2,5),bent)):
        for x in (F(2,5),F(1,2)):
            print("truth",true,"new central standard",response(F(1,2),coeff),"proposed",x,
                  "interpolation norm and truthtest mean",contrast_law(x,true,nodes,coeff))
    for k in range(1,5):
        nodes=[F(i,k) for i in range(k+1)]
        count=0
        for coeff in product((F(0),F(1)),repeat=k+1):
            for x,target in product((F(1,4),F(1,2),F(3,4)),repeat=2):
                contrast_law(x,target,nodes,coeff)
                count+=1
        print("degree",k,"verified four-receipt laws",count)


if __name__=="__main__":
    main()
