"""Held-out next-day use of an every-other-day temperature archive."""
import argparse
from collections import defaultdict
from datetime import date
from hashlib import sha256
from pathlib import Path

import numpy as np

from station_analysis import load_panel


def calendar(x):
    return date(x//10000, x//100%100, x%100).toordinal()


def main(directory):
    rows = load_panel(directory)[0]
    by_station = defaultdict(dict)
    training = defaultdict(list)
    cutoff = calendar(20200101)
    for row in rows:
        day = calendar(row.date)
        month = row.date//100%100
        by_station[row.station][day] = (month,row.middle,row.average)
        if day < cutoff and day%2==0:
            training[row.station,month].append((row.middle,row.average))
    reference = {key:np.median(pairs,axis=0) for key,pairs in training.items()}
    train, test = [],[]
    even_transitions = defaultdict(list)
    for station, days in by_station.items():
        signs = {}
        for day,(month,old,new) in days.items():
            mo,mn = reference[station,month]
            signs[day] = (month,1 if old>mo else -1,1 if new>mn else -1)
        for day,(month,old,new) in signs.items():
            if day%2:
                continue
            if day+2 in signs and day+2<cutoff:
                even_transitions[station,month].append(new*signs[day+2][2])
            if day+1 not in signs or day<cutoff<=day+1:
                continue
            next_old,next_new = signs[day+1][1:]
            rec = (station,month,day,new,next_old,next_new)
            (train if day<cutoff else test).append(rec)
    mag = {key:np.sqrt(max(0,np.mean(v))) for key,v in even_transitions.items()}
    perm = lambda rec: sha256(f"cadence-37/{rec[0]}/{rec[2]}".encode()).digest()
    ordered = defaultdict(list)
    conditional = defaultdict(list)
    for rec in train:
        station,month,day,x,y,_ = rec
        ordered[station].append(rec)
        conditional[station,month,x].append(1*(y==1))
    # Take a deterministic spread of dates without looking at their outcomes.
    ordered = {s:sorted(recs,key=perm) for s,recs in ordered.items()}
    signed = {}
    for m in (1,4,16):
        pooled = 0.
        for station,recs in ordered.items():
            score = 0.
            for _,month,day,x,y,_ in recs[:m]:
                # Clip the *working* magnitude for a finite calibration stake.
                score += x*y*np.arctanh(min(.95,mag[station,month]))
            signed[station,m] = np.tanh(score)
            pooled += score
        signed["pooled",m] = np.tanh(pooled)
    results = defaultdict(list)
    same, raw, flips = [],[],[]
    for station,month,day,x,y,y_new in test:
        r = mag[station,month]
        same.append(x==y)
        raw.append(x==y_new)
        flips.append(y!=y_new)
        answers = {
            "undecided":.5, "persistent sign assumed":(1+r*x)/2,
            "opposite sign assumed":(1-r*x)/2
        }
        for m in (1,4,16):
            for rule,s in (("station",station),("pooled","pooled")):
                answers[f"{rule}-{m}"] = (1+signed[s,m]*r*x)/2
        counts = conditional[station,month,x]
        answers["all odd direct"] = (sum(counts)+1)/(len(counts)+2)
        for method,p in answers.items():
            dy,dp = y/2,p-.5
            results[method].append(dy*dp-dp*dp/2)
    print("station-months, even pairs, labeled training pairs, held out",
          len(mag),sum(map(len,even_transitions.values())),len(train),len(test))
    print("agreement new today vs old tomorrow, vs new tomorrow, definitions differ",
          np.mean(same),np.mean(raw),np.mean(flips))
    print("positive squared-lag fits",sum(r>0 for r in mag.values()),"of",len(mag))
    for name,values in results.items():
        fee = 0.
        if name=="all odd direct":
            fee = .025*len(train)
        elif "-" in name:
            fee = .025*len(ordered)*int(name.split("-")[-1])
        print(f"{name:24s} gross/1000={1000*np.mean(values):.3f} "
              f"net/1000={1000*(np.mean(values)-fee/len(test)):.3f}")


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory",type=Path)
    main(parser.parse_args().directory)
