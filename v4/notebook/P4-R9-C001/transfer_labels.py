"""Carry a particular inexpensive two-word exchange to four new physical decisions."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
import runpy
from statistics import mean

from labels import cohorts, trained_decoder, change


PANELS=("E1","D1","E6","D6","B6","I6")


def screening(training, evaluated):
    common=None
    for counts, _, n in training:
        terms={w for w,c in counts.items() if 20*c.total()>=4*n}
        common=terms if common is None else common&terms
    if not common or len(common)<2:
        return None
    scores=[]
    for pair in combinations(sorted(common),2):
        losses=[-change(counts,actions,pair)[0]/(4*n) for counts,actions,n in training[:evaluated]]
        scores.append((round(max(losses),12),round(mean(losses),12),pair))
    return min(scores)[2]


def transfer(responses,terms):
    groups={panel:cohorts(responses,terms,panel[0].encode(),int(panel[1:]))[0]
            for panel in PANELS}
    languages=sorted({lang for lang,_ in groups["E1"]})
    choices=Counter()
    combined=defaultdict(lambda:defaultdict(Counter))
    for lang in languages:
        data={}
        for name in PANELS:
            for half in (0,1):
                g=groups[name][lang,half]
                if g:
                    c,a=trained_decoder(g)
                    data[name,half]=(c,a,len(g))
        if len(data)!=2*len(PANELS):
            continue
        pairs={}
        for half in (0,1):
            for tag,source,evaluated in (("one",("E1",),1),("matched",("E1","D1"),1),
                                         ("two",("E1","D1"),2)):
                pair=screening([data[p,half] for p in source],evaluated)
                pairs[tag,half]=pair
                choices[tag]+=pair is not None
        if not all(pairs.values()):
            continue
        for (count,half),swap in pairs.items():
            for name in PANELS:
                _,acts,_=data[name,half]
                held,_,n=data[name,1-half]
                delta,tokens=change(held,acts,swap)
                a,b=(set(acts.get(w,range(4))) for w in swap)
                movement=tokens*(1-len(a&b)/max(len(a),len(b)))
                entry=combined[count,lang][name]
                entry.update({"total":4*n,"loss":-delta,"mass":tokens,"movement":movement})
    print("eligible folds for each screen (all target panels observed)",choices)
    for count in ("one","matched","two"):
        sample=[row for (k,l),row in combined.items() if k==count]
        print("screen panels",count,"paired languages",len(sample))
        for name in PANELS:
            print(" ",name,"mean loss / token mass",*(round(mean(v[name][key]/v[name]["total"]
                                                   for v in sample),6) for key in ("loss","mass")))
        for targets in (("E6","D6"),("E6","D6","B6","I6")):
            tested=[v for v in sample if all(v[t]["mass"]>=.2*v[t]["total"] for t in targets)]
            low=sum(all(abs(v[t]["loss"])<=.01*v[t]["total"]+1e-9 for t in targets) for v in tested)
            same=sum(all(v[t]["movement"]<=.01*v[t]["total"]+1e-9 for t in targets) for v in tested)
            print("  targets",targets,"frequently used on all",len(tested),"also within .01 on all",low,
                  "action-law distance within .01 on all",same)


def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("archive",type=Path)
    reader=Path(__file__).resolve().parents[1]/"P4-R7-C001"/"color_data.py"
    transfer(*runpy.run_path(str(reader))["read"](parser.parse_args().archive))


if __name__=="__main__":
    main()
