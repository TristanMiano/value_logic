"""Apply frozen tests to two added histories. See sectors_plan.md."""
from pathlib import Path
from zipfile import ZipFile
import gzip
import io
import sys
import urllib.request
import numpy as np
import pandas as pd
from audience import active, check, branch, curve, integrate, pieces, common_scores, unit
from renewals import deals, summaries, evaluate
from rentals import digest, cities, daily, frame
from school import save

FILES={
    "road":("https://archive.ics.uci.edu/static/public/492/metro+interstate+traffic+volume.zip",
            "Metro_Interstate_Traffic_Volume.csv.gz",
            "749c90d720360a4215bb15345526073c079ba4cc95e3fa558796d083f85fce9e"),
    "power":("https://archive.ics.uci.edu/static/public/849/power+consumption+of+tetouan+city.zip",
             "Tetuan City power consumption.csv",
             "ca8b2f30cf07dd872cb7f2aa45dac110ee38dbe5fc5910a6ff4bcc530dae3a40")
}


def readfile(tmp,key):
    url,item,checksum=FILES[key]
    path=tmp/(key+".zip")
    if path.exists():
        blob=path.read_bytes()
    else:
        with urllib.request.urlopen(url,timeout=90) as r:
            blob=r.read()
    with ZipFile(io.BytesIO(blob)) as z:
        raw=z.read(item)
    if item.endswith(".gz"):
        raw=gzip.decompress(raw)
    if digest(raw)!=checksum:
        raise ValueError("Unrecognized data for "+key)
    if not path.exists():
        path.write_bytes(blob)
    return pd.read_csv(io.BytesIO(raw),keep_default_na=False)


def readhours(tmp,key):
    f=readfile(tmp,key)
    if key=="power":
        stamp=pd.to_datetime(f.DateTime,format="%m/%d/%Y %H:%M")
        assert stamp.is_unique
        assert set(stamp.dt.minute)==set(range(0,60,10))
        zones=[t for t in f if t.startswith("Zone ")]
        assert len(zones)==3
        by=f[zones].sum(1).groupby(stamp.dt.floor("h"))
        x=by.mean()[by.size()==6]
        holiday=np.zeros(len(x),dtype=int)
    else:
        stamp=pd.to_datetime(f.date_time)
        by=f.traffic_volume.groupby(stamp)
        assert by.nunique().max()==1
        x=by.mean()
        assert set(stamp[f.holiday!="None"].dt.hour)=={0}
        holiday=x.index.normalize().isin(stamp[f.holiday!="None"]).astype(int)
    return pd.DataFrame(dict(day=x.index.normalize(),hour=x.index.hour,rentals=x.to_numpy(),
              open=1,holiday=holiday,temperature=0.,humidity=0.,wind=0.))


def data(tmp):
    panels=cities(tmp)
    for key in FILES:
        panels[key]=frame(daily(readhours(tmp,key)))
    return panels


def tests(r):
    main,control,competitor,imported=(r[k] for k in
        ("am","public_joint","contrast","imported"))
    one=main["jump_mid"]>0 and main["jump_quiet"]<0 and (
        (main["midday"]+main["quiet"])/2-main["center"]>=.02)
    two=(min(main["midday"],main["quiet"])>.04 and main["center"]<.02 and
        main["arms"]==2 and main["later_share"]>=.20)
    three=(main["pair_only"]>=.30 and min(main["mid_net"],main["quiet_net"])>0.)
    four=(main["value"]>=.003 and main["value"]>max(main["universal"],control["value"]))
    five=(main["later_share"]>=competitor["later_share"] and main["mean_benefit"]>0
        and main["mean_benefit"]>=.75*competitor["mean_benefit"])
    six=(imported["mean_benefit"]-imported["stale_mean"]>=.005
        and imported["later_share"]>=.15)
    return "".join("Y" if q else "N" for q in (one,two,three,four,five,six))


def run(tmp,out):
    panels=data(tmp)
    market=[]
    prices=[]
    memberships=[]
    coverage=[]
    for site,df in panels.items():
        s=common_scores(df)
        assert len(df)-s.b>=75
        print(site,len(df),list(map(str,df.index[[0,s.a,s.b,-1]].date)))
        guest=common_scores(df,panels["dc" if site!="dc" else "seoul"])
        evaluations={}
        for tag in (*s.names,"imported"):
            model,key=(guest,"contrast") if tag=="imported" else (s,tag)
            info=branch(model,key)
            row=check(site,model,key)
            row["question"]=tag
            c,d=evaluate(info)
            # Keep the same score / threshold. Only the response changes.
            from bulletin import trial
            o=trial(model,key)
            stale=curve(model.y[model.b:],o["base"][model.b:],
                     o["cut"][model.b:,1]).mean(0)/unit(info)
            row.update(stale_mean=integrate(stale),n=len(d))
            main=summaries(info)
            assert row.keys().isdisjoint(main)
            assert np.isclose(row["quiet"],row["c0"])
            assert np.isclose(row["center"],row["c0"]+row["c1"]/2+row["c2"]/4)
            evaluations[tag]=dict(row,**main)
            market.append(evaluations[tag])
            for f in (.02,.04,.08):
                st=main if f==.04 else summaries(info,f)
                dates=deals(info,fee=f)
                pp=pieces(d.mean(0),f)
                assert len(pp)<=2
                a=(pp+[(0.,0.),(0.,0.)])[:2]
                prices.append(dict(site=site,question=tag,
                      start1=a[0][0],end1=a[0][1],start2=a[1][0],end2=a[1][1],
                      later=active(d.mean(0),f),**st))
                if f==.04:
                    memberships.extend([dict(site=site,question=tag,**p) for p in dates])
        got=tests(evaluations)
        print(site,got)
        coverage.append(dict(site=site,scope="new" if site in FILES else "development",tests=got))
    save(out/"sectors.csv",market)
    save(out/"interests.csv",prices)
    save(out/"renewals.csv",memberships)
    save(out/"sector_checks.csv",coverage)


if __name__=="__main__":
    run(*map(Path,sys.argv[1:]))
