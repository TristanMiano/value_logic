"""Nested whole-material selection and a two-order episode on the SFU measurements."""
from collections import Counter

import numpy as np

from paid_lamps import FEES, PAIRS, WIDTH, bins, evaluate, plan, profiles
from lamp_transfer import normalize
from spectral_data import cie_table, paired_lamps


def options(training, target, eye):
    x, e = target
    truth = e@eye
    scored = {f:{} for f in FEES}
    for model in ("spectrum","nearest","lamp index"):
        hypotheses = profiles(training,x,eye,model)
        single, base, actual = plan(hypotheses,truth)
        menus = {"one":(single,actual,np.ones(len(single)))}
        if model=="spectrum":
            for language in ("both","band difference","analog contrast"):
                two,_,realized = plan(hypotheses,truth,language)
                menus[language] = (two,realized,np.full(len(two),2))
                menus["one or "+language] = (np.vstack([single,two]),np.vstack([actual,realized]),
                                             np.r_[np.ones(len(single)),np.full(len(two),2)])
        for name,(g,a,counts) in menus.items():
            for fee in FEES:
                result = evaluate(g,base,a,fee*counts)
                for policy,stats in result.items():
                    if policy=="no pilot" and name!="one":
                        continue
                    scored[fee][model,name,policy] = stats[0]
    return scored


def demonstration(records, eye, fee=.01):
    for j,(x,e) in enumerate(records):
        y = e@eye
        h = profiles(records[:j]+records[j+1:],x,eye,"spectrum")
        g,_,_ = plan(h,y)
        stop = np.maximum(g.max(axis=0)-fee,0).mean()
        for i,q in enumerate(PAIRS):
            early = g[:,i]+g.mean(axis=1)-fee
            pilot = int(np.argmax(early))
            if early[pilot] <= stop+1e-12 or g[:,i].max()>fee:
                continue
            distances = abs(bins(h[:,pilot])-bins(y[pilot]))
            conditional = h[distances==min(distances)].mean(axis=0)
            original = h.mean(axis=0)
            for pair in PAIRS:
                old = pair[np.argmax(original[pair])]
                new = pair[np.argmax(conditional[pair])]
                if old!=new and y[new]>y[old]:
                    print("example material, current pair, pilot, followup pair (one-based)",
                          j+1,q+1,pilot+1,pair+1,"pilot brightness",y[pilot],"source band",bins(y[pilot]),
                          "occupied band distance",min(distances),"old/new forecasts on followup",original[pair],
                          conditional[pair],"actual",y[pair],"current forecast increment",g[pilot,i],
                          "mean future increment",g.mean(axis=1)[pilot],"waiting surplus",stop)
                    return


def main():
    eye = cie_table("CIE_xyz_1931_2deg.csv",np.arange(380,781,4))[:,1]
    records = [normalize(group[0],eye) for group in paired_lamps()]
    demonstration(records,eye)
    outer,choices = [],{f:[] for f in FEES}
    for j,target in enumerate(records):
        train = records[:j]+records[j+1:]
        outer.append(options(train,target,eye))
        inner = [options(train[:k]+train[k+1:],val,eye) for k,val in enumerate(train)]
        for f in FEES:
            # Deterministic insertion order puts the simple spectrum/no-pilot first
            # for a genuine tie.
            keys = list(inner[0][f])
            losses = np.array([[z[f][key] for key in keys] for z in inner]).mean(axis=0)
            k = np.flatnonzero(losses <= losses.min()+1e-12)[0]
            choices[f].append(keys[k])
    for f in FEES:
        best = choices[f]
        print("fee",f,"nested average",np.mean([o[f][k] for o,k in zip(outer,best)]),
              "rules selected",dict(Counter(best)))
        for name in ("one","both","band difference","analog contrast","one or both",
                     "one or band difference","one or analog contrast"):
            print(name,"joint buyer",np.mean([o[f]["spectrum",name,"joint buyer"] for o in outer]))


if __name__ == "__main__":
    main()
