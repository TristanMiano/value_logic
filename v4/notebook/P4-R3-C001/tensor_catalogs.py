"""Use versioned US-attributed ComCat XMLs, excluding republished GCMT solutions."""
from math import log10
from xml.etree import ElementTree

import numpy as np

from source_cache import read_source
from source_tensors import BOXES, files, frame, size

PRODUCTS = {
    "M201103110546A": ("official20110311054624120_30","pde20110311054624120_29_C_WCMT",1415324634480,
                       "af03ee00066516c1d8436322e4517662d6f0154379bd31c8176e9e7274dbdb46"),
    "S201103110615A": ("usp000hvpa","pde20110311061540280_42_C_UCMT",1415324634720,
                       "081900a985358597258e3136510cf6aac319cd358ec736d1d4c052064c9876fe"),
    "C201204110838A": ("official20120411083836720_20","pde20120411083836720_20_C_WCMT",1415324847888,
                       "333ff24cd1535ea21c3bd6e4f0c29bd3b39c30156ad62cb344829a8366120e7c"),
    "C201204111043A": ("usp000jhjb","pde20120411104310850_25_C_WCMT",1415324848136,
                       "8c105fbcde3728ae1a8f8d867d7f2de71bd69af36777abeb4843b73427adde8b"),
    "C202302060117A": ("us6000jllz","us_6000jllz_mww",1681594773040,
                       "b08a69a0a077ac52590e8c30aca7d5b35d3ff25d9933f5a994ff98a8ba11e7bb"),
    "C202302061024A": ("us6000jlqa","us_6000jlqa_mww",1681594776040,
                       "adec01969b2e5554d59cd0c6bfeff1398e508f8172884cfae4be04fa02ea53bb"),
}


def tensor(event):
    data_id, product, version, digest = PRODUCTS[event.identifier]
    url = f"https://earthquake.usgs.gov/product/moment-tensor/{product}/us/{version}/quakeml.xml"
    doc = ElementTree.fromstring(read_source(data_id+".xml",url,digest))
    mt, = doc.findall(".//{*}momentTensor")
    origin = next(x for x in doc.findall(".//{*}origin") if x.get("publicID")==mt.findtext("{*}derivedOriginID"))
    def number(node, name):
        return float(node.findtext("{*}"+name+"/{*}value"))
    rot = frame(number(origin,"latitude"),number(origin,"longitude"))
    t = mt.find("{*}tensor")
    rr,tt,pp,rt,rp,tp = [number(t,x)*1e-20 for x in ("Mrr","Mtt","Mpp","Mrt","Mrp","Mtp")]
    raw = np.array([[rr,rt,rp],[rt,tt,tp],[rp,tp,pp]])
    projected = raw - np.trace(raw)/3*np.eye(3)
    return rot @ projected @ rot.T, number(mt,"scalarMoment")*1e-20


def analyze():
    events = files()
    for yr,s,n,w,east in BOXES:
        group = sorted([e for e in events if e.date.startswith(yr) and s<=e.lat<=n and w<=e.lon<=east],
                       key=lambda e:-size(e.spectrum))
        alt = []
        for e in group[:2]:
            other, reported = tensor(e)
            alt.append(other)
            d = (e.spectrum[-1]-e.spectrum[0])/2
            fitted, us = size(e.earth), size(other)
            us_eigs = np.linalg.eigvalsh(other)
            us_d = (us_eigs[-1]-us_eigs[0])/2
            print(e.identifier, "F/D same GCMT, same US",
                  round(fitted/d,6),round(us/us_d,6),"US-F / GCMT-D",round(us/d,6),
                  "magnitude difference",round(2*log10(us/d)/3,6),
                  "signed-angle cosine",round(np.sum(e.earth*other)/(2*fitted*us),6),
                  "US reported scalar / own projected F",round(reported/us,6))
        print(yr,"pair coherence GCMT / US / top-two substituted in original group",
              round(size(group[0].earth+group[1].earth)/sum(size(e.earth) for e in group[:2]),6),
              round(size(sum(alt))/sum(size(x) for x in alt),6),
              round(size(sum(alt)+sum(e.earth for e in group[2:]))/
                    (sum(size(x) for x in alt)+sum(size(e.earth) for e in group[2:])),6))


if __name__ == "__main__":
    analyze()
