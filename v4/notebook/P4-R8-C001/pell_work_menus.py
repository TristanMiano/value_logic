"""Productive two-job menus identify a persistent mathematical supplier."""

from collections import Counter
from functools import cache
from math import floor, log2
import argparse

from positive_pell import field_bank, primes
from pell_handoffs import accepts_prime


def panel(limit=521):
    bank=field_bank()
    offered=[p for p in primes(limit) if p%4==1]
    columns={p:sum(int(accepts_prime(d,u,p))<<i for i,(d,u) in enumerate(bank)) for p in offered}
    return bank,columns


def choices(states, columns):
    size=states.bit_count()
    return sorted((max(n,size-n),q,yes) for q,col in columns.items()
                  if 0<(n:=(yes:=states&col).bit_count())<size)


def build(states,columns,optimal_mean):
    """Balance the levels of a binary decision tree, backtracking only when necessary."""
    lower=floor(log2(states.bit_count()))
    @cache
    def visit(subset,depth):
        count=subset.bit_count()
        if count==1:
            return ('field',subset.bit_length()-1) if depth>=lower or not optimal_mean else None
        if depth>lower:
            return None
        child_min=2**max(0,lower-depth-1) if optimal_mean else 1
        child_max=2**(lower-depth)
        for _,q,yes in choices(subset,columns):
            no=subset^yes
            if min(no.bit_count(),yes.bit_count())<child_min or max(no.bit_count(),yes.bit_count())>child_max:
                continue
            left=visit(no,depth+1)
            if left is not None:
                right=visit(yes,depth+1)
                if right is not None:
                    return (q,left,right)
        return None
    result=visit(states,0)
    assert result
    return result


def replay(tree,bank):
    depths=Counter()
    for i,(d,unit) in enumerate(bank):
        node=tree
        history=[]
        while node[0]!='field':
            q,base,edit=node
            answer=accepts_prime(d,unit,q)
            history.append((q,'edit' if answer else 'base'))
            node=edit if answer else base
        assert node[1]==i
        depths[len(history)]+=1
        if d==2:
            print('field two paid choices',history)
    return depths


def fixed_depth(states,columns,limit):
    """Test a prechosen prime list by the remaining binary capacity of every prefix."""
    entries=list(columns.items())
    counts=Counter()
    def visit(groups,first,left):
        counts[limit-left]+=1
        if left==0:
            return []
        bound=1<<(left-1)
        for j in range(first,len(entries)-left+1):
            q,col=entries[j]
            new=[]
            for g in groups:
                yes=g&col
                no=g^yes
                if max(yes.bit_count(),no.bit_count())>bound:
                    break
                if yes:new.append(yes)
                if no:new.append(no)
            else:
                # Larger groups invalidate the next prefix first.
                new.sort(key=int.bit_count,reverse=True)
                suffix=visit(new,j+1,left-1)
                if suffix is not None:
                    return [q]+suffix
        return None
    result=visit([states],0,limit)
    print('fixed schedule size',limit,'result',result,'unpruned prefixes by length',sorted(counts.items()))
    return result


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--fixed-depth',type=int,choices=(10,11,12))
    args=parser.parse_args()
    bank,cols=panel()
    states=(1<<len(bank))-1
    for optimal in (False,True):
        tree=build(states,cols,optimal)
        depths=replay(tree,bank)
        print('require optimal mean',optimal,'depth counts',dict(sorted(depths.items())),
              'mean',sum(k*v for k,v in depths.items())/len(bank))
    groups=[states]
    selected=[]
    while groups:
        q=max(cols,key=lambda p:sum((g & cols[p]).bit_count()*(g & ~cols[p]).bit_count() for g in groups))
        selected.append(q)
        groups=[s for g in groups for s in (g & cols[q], g & ~cols[q]) if s.bit_count()>1]
    print('fixed greedy separating schedule',len(selected),selected)
    if args.fixed_depth:
        fixed_depth(states,cols,args.fixed_depth)


if __name__=='__main__':
    main()
