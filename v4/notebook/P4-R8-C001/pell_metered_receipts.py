"""How does publishing the actual message length change productive identification?"""
from collections import Counter,defaultdict

from pell_work_menus import panel,build
from pell_witness_budget import concrete_witnesses


def bytes_for(x):
    return (x.bit_length()+7)//8


def group_rows(states,col):
    buckets=defaultdict(list)
    for i in states:
        buckets[col[i]].append(i)
    return list(buckets.values())


def greedy(states,cols,depth=0):
    if len(states)==1:
        return Counter({depth:1})
    groups=min((group_rows(states,c) for c in cols),
               key=lambda gs:(max(map(len,gs)),sum(len(g)**2 for g in gs)))
    assert len(groups)>1
    out=Counter()
    for part in groups:
        out.update(greedy(part,cols,depth+1))
    return out


def main():
    bank,prime=panel()
    qs=list(prime)+[65,125]
    concrete=[list(concrete_witnesses(d,u,1024)) for d,u in bank]
    ordinary=[bytes_for(w[0][0])+bytes_for(w[0][1]) for w in concrete]
    print("routine reported lengths, largest tie, uniquely identified",
          len(set(ordinary)),max(Counter(ordinary).values()),sum(v==1 for v in Counter(ordinary).values()))
    for granularity in (1,8,32,256):
        cols=[]
        for q in qs:
            reports=[]
            for w in concrete:
                actual=next(((x,y//q) for x,y in w if y%q==0),None)
                x,y=actual or w[0]
                length=bytes_for(x)+bytes_for(y)
                reports.append((actual is not None,(length-1)//granularity))
            cols.append(reports)
        if granularity==1:
            binaries={q:sum(int(bit)<<i for i,(bit,length) in enumerate(col)) for q,col in zip(qs,cols)}
            tree=build((1<<len(bank))-1,binaries,True)
            charge={q:{bit:max(l+1 for flag,l in col if flag==bit) for bit in (False,True)}
                    for q,col in zip(qs,cols)}
            def compare(node,states):
                if node[0]=='field':
                    return [0,0,0,0]
                q,no,yes=node
                col=cols[qs.index(q)]
                totals=[0,0,0,0]
                for flag,child in ((False,no),(True,yes)):
                    branch=[i for i in states if col[i][0]==flag]
                    lengths=[col[i][1]+1 for i in branch]
                    m=len(branch)
                    subtotal=[sum(lengths),m*max(lengths),m*charge[q][flag],m*256]
                    below=compare(child,branch)
                    totals=[a+b+c for a,b,c in zip(totals,subtotal,below)]
                return totals
            print("bytes per completed dialogue, raw / protected by history / menu+reply only / fixed",
                  [round(x/len(bank),4) for x in compare(tree,range(len(bank)))])
        states=range(len(bank))
        first=[group_rows(states,c) for c in cols]
        best=max(len(g) for g in first)
        depth=greedy(states,cols)
        print("bytes per price band, most classes in one offered menu, greedy depth distribution, mean",
              granularity,best,sorted(depth.items()),sum(d*m for d,m in depth.items())/len(bank))


if __name__=="__main__":
    main()
