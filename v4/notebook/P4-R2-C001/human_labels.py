"""Physical predicates retained by actual participants in Carr et al.'s transmission chains."""

import argparse
from collections import defaultdict
from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path
from statistics import mean
from urllib.request import urlopen
from zipfile import ZipFile

import numpy as np

REVISION="00763703808f39031b66254345a9b46ca8a92a12"
DIGEST="7b61a5ff0b4e57bfd265d9f23585b2a657bb7808e99bce5dcc5732d0db9c69b1"
CHAINS={1:"ABCD",2:"EFGH",3:"IJKL"}
FEATURES=("acute","marked sharpest","marked left","marked above","large area","unmarked order")


@dataclass(frozen=True)
class Response:
    word: str
    triangle: tuple
    chosen: tuple | None
    submitted: int | None


def load(directory):
    directory.mkdir(parents=True,exist_ok=True)
    archive=directory/"data.zip"
    if not archive.exists():
        url=f"https://codeload.github.com/jwcarr/flatlanders/zip/{REVISION}"
        with urlopen(url,timeout=60) as response:
            archive.write_bytes(response.read())
    contents={}
    digest=sha256()
    with ZipFile(archive) as source:
        files={f"data/experiment_{experiment}/{chain}/{gen}{role}":(experiment,chain,gen,role)
               for experiment,chains in CHAINS.items() for chain in chains
               for gen in range(11) for role in "ds"}
        for path,key in sorted(files.items()):
            payload=source.read(f"flatlanders-{REVISION}/{path}")
            digest.update(path.encode()+b"\0"+len(payload).to_bytes(8,"big")+payload)
            contents[key]=payload
    if digest.hexdigest()!=DIGEST:
        raise ValueError("Data-table bytes differ from the pinned source.")
    data={}
    reference=None
    for key,payload in contents.items():
        experiment,_,generation,role=key
        records=[]
        for line in payload.splitlines():
            fields=line.split(b"\t")
            def triangle(start):
                return tuple(tuple(map(int,point.split(b","))) for point in fields[start:start+3])
            chosen=triangle(5) if experiment==3 and generation else None
            submitted=None
            if generation:
                hour,minute,second=map(int,fields[4].split(b":"))
                submitted=3600*hour+60*minute+second
            records.append(Response(fields[0].decode(),triangle(1),chosen,submitted))
        if len(records)!=48 or any(not r.word for r in records):
            raise ValueError(f"Unexpected or missing entries in {key}")
        if role=="s":
            coords=[r.triangle for r in records]
            if reference is not None and coords!=reference:
                raise ValueError(f"Static triangles are not aligned in {key}")
            reference=coords
        elif generation and any(a.submitted>b.submitted for a,b in zip(records,records[1:])):
            raise ValueError(f"Dynamic observation clock wraps or is unordered in {key}")
        data[key]=records
    return data


def facts(triangle):
    (x,y),(b,c),(d,e)=triangle
    lengths=((b-d)**2+(c-e)**2,(d-x)**2+(e-y)**2,(x-b)**2+(y-c)**2)
    cross=(b-x)*(e-y)-(c-y)*(d-x)
    return np.array([2*max(lengths)<sum(lengths), lengths[0]<min(lengths[1:]),
                     2*x<b+d, 2*y<c+e, abs(cross)>2*480**2/16, cross>0],dtype=int)


def partitions(generations):
    n=len(generations[0])
    root=list(range(n))
    def representative(x):
        while root[x]!=x:
            root[x]=root[root[x]]
            x=root[x]
        return x
    for row in generations:
        first_for_word={}
        for i,r in enumerate(row):
            previous=first_for_word.setdefault(r.word,i)
            root[representative(i)]=representative(previous)
    blocks=len({representative(i) for i in range(n)})
    archive=len({tuple(r.word for r in history) for history in zip(*generations)})
    return blocks,archive


def chain_fragments(data):
    print("Experiment, chain / common, archival classes in early, late, all generations / unchanged adjacent strings")
    for experiment,chains in CHAINS.items():
        for chain in chains:
            rows=[data[experiment,chain,g,"s"] for g in range(1,11)]
            unchanged=mean(first.word==second.word for old,new in zip(rows,rows[1:])
                           for first,second in zip(old,new))
            print(experiment,chain,partitions(rows[:3]),partitions(rows[-3:]),
                  partitions(rows),round(unchanged,4))


def communication(data):
    outputs=defaultdict(list)
    for chain in CHAINS[3]:
        for g in range(1,11):
            for role in "ds":
                rows=data[3,chain,g,role]
                old=np.asarray([facts(r.triangle) for r in rows])
                chosen=np.asarray([facts(r.chosen) for r in rows])
                match=np.array([r.triangle==r.chosen for r in rows])
                wrong=~match
                # Counterfactual shuffle preserves both margins within this group.
                u,v=old[wrong].mean(axis=0),chosen[wrong].mean(axis=0)
                baseline=u*v+(1-u)*(1-v)
                outputs[chain,g,role]=len(rows),int(match.sum()),(old==chosen).sum(axis=0),wrong.sum()*baseline
    print("Actual exact-reference choices by chain, first three / last three")
    for chain in CHAINS[3]:
        numbers=[]
        for gens in (range(1,4),range(8,11)):
            hits=sum(outputs[chain,g,role][1] for g in gens for role in "ds")
            numbers.append(hits/(3*96))
        print(chain,*(f"{v:.4f}" for v in numbers))
    n=sum(v[0] for v in outputs.values())
    hits=sum(v[1] for v in outputs.values())
    same=sum((v[2] for v in outputs.values()))
    reference=sum((v[3] for v in outputs.values()))/(n-hits)
    print("All choices / exact hits / errors",n,hits,n-hits)
    for name,total,expected in zip(FEATURES,same,reference):
        wrong=(total-hits)/(n-hits)
        print(name,"all agreement / error agreement / matched-margins benchmark / excess",
              *(f"{z:.5f}" for z in (total/n,wrong,expected,wrong-expected)))
    idx=FEATURES.index("large area")
    for chain in CHAINS[3]:
        groups=[value for key,value in outputs.items() if key[0]==chain]
        errors=sum(v[0]-v[1] for v in groups)
        difference=sum(v[2][idx]-v[1]-v[3][idx] for v in groups)/errors
        print("Large-area excess on wrong choices",chain,f"{difference:.5f}")


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory",type=Path)
    data=load(parser.parse_args().directory)
    chain_fragments(data)
    communication(data)


if __name__=="__main__":
    main()
