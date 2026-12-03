"""Replace a modular eligibility receipt with an explicit length-bounded Pell witness."""
import numpy as np

from pell_handoffs import accepts_prime, power, projective_order
from pell_work_menus import build, choices, panel
from pell_buyer import STRIKES, flexible_two
from positive_pell import primes


def bounds(d,unit,q,budgets):
    if not accepts_prime(d,unit,q):
        return [False]*len(budgets)
    t=projective_order(d,unit,q)
    assert t%2
    bits=unit[0].bit_length()
    answer=[]
    for b in budgets:
        # The positive x-coordinate of the t-th power is >= x**t and < (2*(x+1))**t.
        if t*(bits-1)>=b:
            fit=False
        elif t*(bits+1)<=b:
            fit=True
        else:
            fit=power(d,unit,t,cap=1<<b)[0] < (1<<b)
        answer.append(fit)
    return answer


def concrete_witnesses(d,unit,bits):
    """Construct the actual odd powers up to the output limit without modular-order tests."""
    x,y=unit
    xx,yy=x*x+d*y*y,2*x*y
    while x.bit_length()<=bits:
        assert x*x-d*y*y==-1
        yield x,y
        x,y=xx*x+d*yy*y,yy*x+xx*y


def group_tree(ids,cols,history):
    opts=choices(ids,cols)
    if not opts:
        members=tuple(i for i in range(ids.bit_length()) if ids>>i&1)
        history.append(members)
        return ('class',members)
    _,q,pos=opts[0]
    return q,group_tree(ids^pos,cols,history),group_tree(pos,cols,history)


def price(node,table,fee):
    if node[0]=='class':
        n=len(node[1])
        total=table[list(node[1])].sum(axis=0)
        stop=np.maximum(total[:,None]/n-STRIKES,0)
        return n,total,stop,np.zeros_like(stop)
    a,x,u,ku=price(node[1],table,fee)
    b,y,v,kv=price(node[2],table,fee)
    n=a+b
    stop=np.maximum((x+y)[:,None]/n-STRIKES,0)
    inv=(a*u+b*v)/n-fee
    buy=inv>stop+1e-13
    return n,x+y,np.where(buy,inv,stop),np.where(buy,1+(a*ku+b*kv)/n,0)


def main():
    bank,cols=panel()
    root=(1<<len(bank))-1
    old=build(root,cols,True)
    bounds_list=(256,1024,4096,16384)
    print("maximum original x-coordinate bits",max(u[0].bit_length() for d,u in bank))
    lo=np.array([[bounds(d,u,q,bounds_list) for q in cols] for d,u in bank])
    for i,budget in enumerate(bounds_list):
        bits=lo[:,:,i]
        new={q:sum(int(v)<<i for i,v in enumerate(bits[:,j])) for j,q in enumerate(cols)}
        classes=[]
        node=group_tree(root,new,classes)
        right=0
        for i in range(len(bank)):
            cur=old
            while cur[0]!='field':
                q,no,yes=cur
                cur=yes if new[q]>>i&1 else no
            right+=cur[1]==i
        print("bits, feasible offers, distinguishable suppliers, largest class, old decoder correct",
              budget,int(bits.sum()),len(classes),max(map(len,classes)),right)
        if budget==1024:
            jobs=[q for q in primes(3000) if q>521 and q%4==1]
            final=np.array([[bounds(d,u,q,[budget])[0] for q in jobs] for d,u in bank],dtype=int)
            all_jobs=list(cols)+jobs
            direct=[]
            for d,unit in bank:
                ys=[y for _,y in concrete_witnesses(d,unit,budget)]
                direct.append([any(y%q==0 for y in ys) for q in all_jobs])
            assert np.array_equal(np.array(direct),np.column_stack((bits,final)))
            print("actual witnesses checked across training and future decisions",np.array(direct).size)
            for group in classes:
                if len(group)>1:
                    ds=[bank[i][0] for i in group]
                    ys=[[y for _,y in concrete_witnesses(*bank[i],budget)] for i in group]
                    c=next(c for c in range(2,4097) if len({any(y%c==0 for y in row) for row in ys})>1)
                    sizes=[power(d,bank[i][1],projective_order(d,bank[i][1],c))[0].bit_length()
                           for i,d in zip(group,ds)]
                    print("unresolved fields; smallest separating integer and required coordinate bits",ds,c,sizes)
            print("fresh witness success share and blind return",final.mean(),
                  np.maximum(final.mean(axis=0)[:,None]-STRIKES,0).mean())
            for fee in (0,.001,.005,.01,.025):
                _,_,cash,queries=price(node,final,fee)
                print("fee, future net, average menus",fee,round(cash.mean(),7),round(queries.mean(),5))
                if fee==.005:
                    limited=flexible_two(final,new,fee)
                    print("best job-specific depth one / two constrained policies",
                          [(round(v.mean(),7),round(k.mean(),5)) for v,k in limited])


if __name__=="__main__":
    main()
