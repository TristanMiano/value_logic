"""Counterfactual tool contracts through several changing report interfaces."""
from itertools import product
from math import ceil

import sympy as sp

Q = sp.Rational


def diagonal(p):
    return sp.diag(*p)


def controlled():
    n = 3
    a0 = sp.Matrix([[16,3,2],[3,14,4],[1,3,14]])/20
    a1 = sp.Matrix([[2,14,3],[15,2,4],[3,4,13]])/20
    b0 = sp.Matrix([[3,2,15],[15,4,3],[2,14,2]])/20
    b1 = sp.Matrix([[2,13,2],[14,3,3],[4,4,15]])/20
    sources = [a0*sp.diag(Q(1,2),Q(1,3),Q(1,6)),a1*sp.diag(Q(1,5),Q(3,5),Q(1,5))]
    outputs = [b0,b1]
    actions = {"a":sp.Matrix([[2,7,1],[1,2,7],[7,1,2]])/10,
               "b":sp.Matrix([[8,1,1],[2,5,3],[2,1,7]])/10}
    refs = [r*b.T for r,b in zip(sources,outputs)]
    step = {(i,j,k):sources[i]*p*outputs[j].T*refs[j].inv()
            for i,j in product(range(2),repeat=2) for k,p in actions.items()}
    bridge = sources[1]*outputs[0].T*refs[0].inv()
    def physical(word):
        p = sp.eye(n)
        for letter in word:
            p *= actions[letter]
        return p.trace()/n
    count = 0
    for length in range(1,7):
        for letters in product(actions,repeat=length):
            # x and y work orders each end in their owning school.
            chart, mat = 0, sp.eye(n)
            for letter in letters:
                target = int(letter=="b")
                mat *= step[chart,target,letter]
                chart = target
            if chart:
                mat *= bridge
            assert mat.trace()/n == physical(letters)
            count += 1
    print(count,"action words with different report alphabets verified")
    for w in ("ab","aabb","abab"):
        print(w,"return",physical(w),float(physical(w)))
    p = actions["a"]
    reversal = sp.eye(n)[[0,2,1],:]
    assert reversal*p*reversal.T == p.T
    print("uncoupled oriented wheels", (p*p).trace()/n,(p*p.T).trace()/n)

    # The third judge sees the pre-operation setting. Both candidate judges
    # approve half the actual intake. Only a linked receipt identifies where.
    identity = sp.eye(n)
    intake_weights = sp.Matrix([Q(1,2),Q(1,3),Q(1,6)])
    policies = [sp.Matrix([1,4,4])/5, sp.Matrix([4,1,1])/5]
    values, receipts = [], []
    for approval in policies:
        assert intake_weights.dot(approval) == Q(1,2)
        joint = sources[0]*diagonal(approval)*outputs[0].T
        gate = joint*refs[0].inv()
        observed = gate*step[0,0,"a"] + (identity-gate)*step[0,0,"b"]
        physical_policy = diagonal(approval)*actions["a"] + (identity-diagonal(approval))*actions["b"]
        value = physical_policy.trace()/n
        assert observed.trace()/n == value
        values.append(value)
        receipts.append(list(joint)+list(refs[0]-joint))
    assert values[0] < Q(43,100) < values[1]
    gain = information(*values,*receipts)
    print("linked approval values", *values, "uses to cover .001 at uniform prices",
          ceil(Q(1,1000)/gain))


def information(v1,v2,p,q):
    return (v1-v2)**2*sum((x-y)**2/(x+y) for x,y in zip(p,q) if x+y)/16


def intake():
    a = sp.Matrix([[7,3],[3,7]])/10
    b = sp.Matrix([[8,2],[2,8]])/10
    p = sp.Matrix([[85,15],[30,70]])/100
    reference = sp.Matrix([1,1])/2
    enrolled = sp.Matrix([4,1])/5
    s = sp.Matrix([[19,1],[1,19]])/20
    other_ref, other_start = s.inv()*reference, s.inv()*enrolled
    a2 = a*s
    b2 = (diagonal(other_ref).inv()*s.inv()*diagonal(reference)*b.T).T
    p2 = (diagonal(other_start).inv()*s.inv()*diagonal(enrolled)*p*
          diagonal(reference).inv()*s*diagonal(other_ref))
    configs = [(a,b,p,reference,enrolled),(a2,b2,p2,other_ref,other_start)]
    observed, withheld, values = [],[],[]
    for a,b,p,ref,enr in configs:
        assert min(p)>=0 and p*sp.ones(2,1)==sp.ones(2,1)
        assert min(a)>=0 and min(b)>=0 and all(sum(a[:,i])==sum(b[:,i])==1 for i in range(2))
        refpair = a*diagonal(ref)*b.T
        action = a*diagonal(enr)*p*b.T
        matched = a*diagonal(enr)*b.T
        observed.append((refpair,action,a*enr))
        withheld.append(matched)
        values.append(p.trace()/2)
        assert (matched.inv()*action).trace()/2 == values[-1]
        # Two other no-action intakes can substitute for withholding at the
        # current owner. Neither intake has the same population as this owner.
        lo,hi = [ref + t*(enr-ref) for t in (Q(1,3),Q(4,3))]
        starts = (a*lo).row_join(a*hi)
        weights = starts.inv()*a*enr
        synth = sum((w*a*diagonal(m)*b.T for w,m in zip(weights,(lo,hi))),sp.zeros(2))
        assert weights==sp.Matrix([1,2])/3 and synth==matched
        naive = (refpair.inv()*action).trace()/2
        print("physical return, unmatched-intake estimate",values[-1],naive)
    assert observed[0] == observed[1] and withheld[0] != withheld[1]
    gain = information(*values,*withheld)
    direct = information(*values,sp.Matrix([values[0],1-values[0]]),
                         sp.Matrix([values[1],1-values[1]]))
    print("per later job from one matched no-action pair",float(gain),
          "uses to cover a .001 fee",ceil(Q(1,1000)/gain))
    print("direct reuse test",float(direct),"uses",ceil(Q(1,1000)/direct))


if __name__ == "__main__":
    controlled()
    intake()
