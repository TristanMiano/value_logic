"""Can a menu of written, bounded proofs still attain the optimal binary code length?"""
from collections import Counter
from pell_work_menus import panel,build
from pell_witness_budget import concrete_witnesses


def main():
    bank,old_cols=panel()
    qs=list(old_cols)+[65,125]
    cols={q:0 for q in qs}
    for i,(d,u) in enumerate(bank):
        ys=[y for _,y in concrete_witnesses(d,u,1024)]
        for q in qs:
            if any(y%q==0 for y in ys):
                cols[q]|=1<<i
    for optimum_mean in (True,False):
        try:
            tree=build((1<<len(bank))-1,cols,optimum_mean)
        except AssertionError:
            print("no feasible tree at cap ten for optimal mean flag",optimum_mean)
            continue
        leaves=Counter()
        for i,(d,u) in enumerate(bank):
            cur=tree
            depth=0
            while cur[0]!='field':
                q,no,yes=cur
                cur=yes if cols[q]>>i&1 else no
                depth+=1
            assert cur[1]==i
            leaves[depth]+=1
        print("optimal mean flag, actual leaf depths",optimum_mean,sorted(leaves.items()))
        if optimum_mean:
            break


if __name__=='__main__':
    main()
