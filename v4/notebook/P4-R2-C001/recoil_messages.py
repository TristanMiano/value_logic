"""Exact finite menu of questions on the archived recoil winding alternatives."""
import argparse
from itertools import product
from math import pi
from pathlib import Path
import tempfile

import numpy as np
from openpyxl import load_workbook

from physical_transfer import get_source,wrapped_candidates


def choices(lo,hi,ref,tol):
    low,high=ref/(1+tol),ref/(1-tol)
    return "Y" if low<=lo and hi<=high else "N" if hi<low or lo>high else "?"


def bits(n):
    return (int(n)-1).bit_length()


def main(folder):
    book=load_workbook(get_source(folder),read_only=True,data_only=True)
    rows=list(book["Figure 4"].values)
    book.close()
    t,y1,e1,y2,e2=np.array([r[:5] for r in rows[4:] if isinstance(r[0],(int,float))]).T
    branches=[wrapped_candidates(t,y,e,60) for y,e in ((y1,e1),(y2,e2))]
    turns=[tuple((np.floor(y/(2*pi))-np.floor(y[0]/(2*pi))).astype(int)) for y in (y1,y2)]
    actual=[next(i for i,(a,_) in enumerate(b) if a==z) for z,b in zip(turns,branches)]
    for title,limits,speed in [("5%",[.05],False),("five accuracies",[.005,.01,.02,.05,.1],False),
                               ("with velocity sign",[.005,.01,.02,.05,.1],True)]:
        def signature(p,m):
            (a,b),(c,d)=p,m
            r=(a+c)/(16*pi),(b+d)/(16*pi)
            ans="".join(choices(*r,3.72,u) for u in limits)
            if speed:
                ans+="Y" if a>d else "N" if b<=c else "?"
            return ans
        table=[[signature(x,y) for _,y in branches[1]] for _,x in branches[0]]
        row_classes=len(set(map(tuple,table)))
        col_classes=len(set(zip(*table)))
        signs=set(s for row in table for s in row)
        encoded={}
        for i,j in product(range(len(table)),range(len(table[0]))):
            key=branches[0][i][0][-1]+branches[1][j][0][-1]
            encoded.setdefault(key,set()).add(table[i][j])
        ac=table[actual[0]][actual[1]]
        key=sum(z[-1] for z in turns)
        print(title,"full answer classes",len(signs),"central bits",bits(len(signs)),
              "simultaneous row/col classes",row_classes,col_classes,"separate bits",bits(row_classes)+bits(col_classes))
        print("  ask one side then the other, worst fixed width",
              min(bits(row_classes)+max(bits(len(set(row))) for row in table),
                  bits(col_classes)+max(bits(len(set(col))) for col in zip(*table))))
        print("  actual signature",ac,"all signatures with its endpoint-turn sum",sorted(encoded[key]))


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache",type=Path,default=Path(tempfile.gettempdir())/"vl_w2_recoil")
    main(parser.parse_args().cache)
