"""Audit U.S. Census ACS technical paper 78's worked occupation conversion."""

from collections import Counter, deque
from fractions import Fraction as F
from io import BytesIO
import re

import networkx as nx
import openpyxl

from bridge_audits import cheapest_audit,conditional_bounds
from source_cache import read_source

ROOT = "https://www2.census.gov/programs-surveys/demo/tables/industry-occupation/time-series/tp78/"
UNIT = 10000  # four-decimal conversion rates applied to integer survey estimates


def code(x):
    return ",".join(s.strip().zfill(4) for s in str(x).split(","))


def number(x):
    return F(str(x).replace(",","").strip())


def read_example():
    data=read_source("table-h1_h2.xlsx",ROOT+"table-h1_h2.xlsx",
                     "9a0da311e25bdb311614c824222b1a575d297d2139f1f4f686d82ee5636b183d")
    formula=openpyxl.load_workbook(BytesIO(data),read_only=True,data_only=False)
    cached=openpyxl.load_workbook(BytesIO(data),read_only=True,data_only=True)
    text=list(formula["Example 2017"].values)
    rows=list(cached["Example 2017"].values)
    params=list(cached["Template_Back_DO NOT EDIT"].values)
    table,oldname,newname=Counter(),{},{}
    cached_columns=Counter()
    oldtot={}
    original_total=number(rows[14][2])
    reported=number(rows[14][7])
    for row in rows[15:]:
        if row[1] is not None:
            oldtot[code(row[1])]=number(row[2])
            oldname[code(row[1])]=row[0].strip()
    assert sum(oldtot.values())==original_total
    for line,row in zip(text[15:],rows[15:]):
        if row[6] is None or line[7] is None:
            continue
        new=code(row[6])
        newname[new]=row[5].strip()
        amount=0
        # Parse the published sum of count-times-rate terms; never evaluate a
        # spreadsheet formula. Accept only the two exact cell-reference forms.
        for term in line[7].removeprefix("=").split("+"):
            parts=term.replace("$","").split("*")
            assert len(parts)==2
            oldrow,rate_row=None,None
            for part in parts:
                a=re.fullmatch(r"C(\d+)",part)
                b=re.fullmatch(r"'Template_Back_DO NOT EDIT'!E(\d+)",part)
                if a:
                    oldrow=rows[int(a.group(1))-1]
                elif b:
                    rate_row=params[int(b.group(1))-1]
                else:
                    raise ValueError(term)
            old=code(oldrow[1])
            weight=number(oldrow[2])*number(rate_row[4])*UNIT
            assert weight.denominator==1 and weight>=0
            if weight:
                table[old,new]+=int(weight)
            amount+=weight
        assert abs(float(amount/UNIT)-float(number(row[7]))) < 2e-7
        cached_columns[new] += round(number(row[7])*UNIT)
    assert abs(float(F(sum(table.values()),UNIT)-reported)) < 2e-7
    return table,oldname,newname,oldtot,original_total,cached_columns


def components(table):
    graph=nx.Graph()
    for old,new in table:
        graph.add_edge(("old",old),("new",new))
    result=[]
    for nodes in nx.connected_components(graph):
        sub={e:v for e,v in table.items() if ("old",e[0]) in nodes}
        result.append((len(sub)-len(nodes)+1,sub))
    return sorted(result,key=lambda c:(-c[0],-len(c[1])))


def reconstruct_forest(support,row_totals,col_totals):
    """Receives only the permitted pairs and two lists of totals."""
    g=nx.Graph()
    for o,n in support:
        g.add_edge(("old",o),("new",n))
    remaining={**{("old",o):v for o,v in row_totals.items()},
               **{("new",n):v for n,v in col_totals.items()}}
    leaves=deque(n for n in g if g.degree(n)==1)
    result={}
    while leaves:
        u=leaves.popleft()
        if g.degree(u)!=1:
            continue
        v=next(iter(g[u]))
        old,new=(u,v) if u[0]=="old" else (v,u)
        assert 0<=remaining[u]<=remaining[v]
        result[old[1],new[1]]=remaining[u]
        remaining[v]-=remaining[u]
        remaining[u]=0
        g.remove_edge(u,v)
        if g.degree(v)==1:
            leaves.append(v)
    assert g.number_of_edges()==0 and not any(remaining.values())
    return result


def analysis():
    table,ot,nt,oldtot,raw,cached=read_example()
    parts=components(table)
    print("positive source cells / old-new reported categories / components",len(table),
          len({o for o,n in table}),len({n for o,n in table}),len(parts))
    print("actual old total estimate",raw,"total from the published formulas",float(F(sum(table.values()),UNIT)))
    print("component count by cycle rank",dict(sorted(Counter(k for k,_ in parts).items())))
    totals=Counter()
    for (o,_),v in table.items():
        totals[o]+=v
    corrections={o:F(totals[o],UNIT)/v for o,v in oldtot.items() if totals[o]!=v*UNIT}
    print("nonunit printed conversion-row sums",corrections)
    restored={o:int(v*UNIT*corrections.get(o,1)) for o,v in oldtot.items()}
    assert reconstruct_forest(list(table),restored,cached)==table
    scope=Counter((len({o for o,n in sub})>1,len({n for o,n in sub})>1) for _,sub in parts)
    print("components by multiple-old / multiple-new",dict(scope))
    attrs={o for o,t in ot.items() if re.search(r"\ball other\b",t,re.I)}
    records=[]
    for rank,sub in parts:
        old={o for o,n in sub}
        for t in sorted({n for o,n in sub}):
            den=sum(v for (o,n),v in sub.items() if n==t)
            actual=sum(v for (o,n),v in sub.items() if n==t and o in attrs)
            lo,hi=conditional_bounds(sub,t,attrs)
            assert lo<=actual<=hi
            if any(o in attrs for o,n in sub if n==t) and any(o not in attrs for o,n in sub if n==t):
                records.append((F(hi-lo,den),t,lo,hi,actual,den,rank,sub))
    print("all-other title predicate:",len(attrs),"old codes;",len(records),"mixed neighborhoods,",
          sum(r[0]>0 for r in records),"with ambiguous proportions")
    for width,t,lo,hi,actual,den,rank,sub in sorted(records,key=lambda v:(-v[0],v[1]))[:6]:
        fee,cut=cheapest_audit(sub,t,attrs,{e:1 for e in sub})
        print(t,nt[t],"old residual fraction min / recorded / max",
              (round(lo/den,6),round(actual/den,6),round(hi/den,6)),
              "from",round(den/UNIT,4),"converted jobs, component rank",rank,"paid cells",fee,cut)
    for rank,sub in parts[:4]:
        print("component rank",rank,len(sub),"edges; old and new codes",
              sorted({o for o,n in sub}), sorted({n for o,n in sub}))
    # Counterfactual addition to the PUBLISHED support, not a claim that the
    # bureau used this edge: allow old web developers to become QA analysts.
    old_component=next(sub for _,sub in parts if ("1107","1022") in sub)
    changed={**old_component,("1030","1022"):0}
    for t in ("1022","1032"):
        lo,hi=conditional_bounds(changed,t,attrs)
        print("revised support",t,"historical all-other contribution",float(F(lo,UNIT)),float(F(hi,UNIT)))
    # A strictly positive table on this enlarged support has the same margins.
    internal=changed.copy()
    for e,s in ((("1030","1022"),1),(("1030","1032"),-1),(("1107","1022"),-1),
                (("1107","1032"),1)):
        internal[e]+=s*UNIT
    print("least unit-cost audit on enlarged support",
          cheapest_audit(internal,"1022",attrs,{e:1 for e in internal}))


if __name__=="__main__":
    analysis()
