"""M4 inputs. Use a cache OUTSIDE the repository. P5-C002, Codex (GPT-6)."""
import csv
import hashlib
import io
import os
from pathlib import Path
import shutil
import subprocess
from urllib.parse import quote

import numpy as np


REV = "6c1067e5a57161249b17289a565178dc7a3fb3ca"
BASE = "https://raw.githubusercontent.com/Mcompetitions/M4-methods/"+REV+"/"
ORDER = "251 039 227 118 237 070 231 030 082 211 091 241".split()
BLOBS = {
    "Dataset/M4-info.csv": "d0986ff35cf03e736efdd6bf1ed46b74d9e52280",
    "Dataset/Test/Yearly-test.csv": "b569724085746120559790ebe26ce05b83b698a1",
    "Dataset/Train/Yearly-train.csv": "639f4aa455f07fe83776ba2459be782730b45ed6",
    "Point Forecasts/submission-030.rar": "c16c10327d491d85a88fc5954684b1dd83bd666a",
    "Point Forecasts/submission-039.rar": "11fd835e5c492e052b8081d28de2758417d3e10d",
    "Point Forecasts/submission-070.rar": "05df6eb42854ef9a362adef4e1ee68181e028808",
    "Point Forecasts/submission-082.rar": "0dbeffbda145529b1dd2bd0f7b4120ebef3da2f0",
    "Point Forecasts/submission-091.rar": "d3fc21d3f3d149eda824fee41985fc09ee1a63a4",
    "Point Forecasts/submission-118.rar": "6dd646d81ada6a3fc04a9469429eee1009422c63",
    "Point Forecasts/submission-211.rar": "604ca24c91bca52063664146d7d088058dd7e43f",
    "Point Forecasts/submission-227.rar": "a7fb53b30e546b1ae8b312ded2dd12660b50b548",
    "Point Forecasts/submission-231.rar": "c9722f6fbafb659c4298c868c782ba0864579c1e",
    "Point Forecasts/submission-237.rar": "34a9912d906fe2b72468af66beb6435bb57bb0e4",
    "Point Forecasts/submission-241.rar": "163d438f4579cb93eacf89dbda5b3d013f13cb5f",
    "Point Forecasts/submission-251.rar": "04f9eb78178b0db8bb038dd779575a3275dc93e0",
}


def blob(cache,path):
    """Verify every archived input by Git object identity before reading."""
    dest = Path(cache)/path.split("/")[-1]
    def checked(data):
        tag = b"blob "+str(len(data)).encode()+b"\x00"
        assert hashlib.sha1(tag+data).hexdigest()==BLOBS[path], path
        return data
    if dest.exists():
        return checked(dest.read_bytes())
    import requests
    from requests.adapters import HTTPAdapter
    from urllib3.util.retry import Retry
    sess = requests.Session()
    sess.mount("https://", HTTPAdapter(max_retries=Retry(
        total=3,backoff_factor=.5,status_forcelist=(429,500,502,503,504))))
    res = sess.get(BASE+quote(path),timeout=60)
    res.raise_for_status()
    data = checked(res.content)
    dest.parent.mkdir(exist_ok=True,parents=True)
    with dest.open("xb") as f:
        f.write(data)
    return data


def series(data):
    result = {}
    for row in csv.reader(io.StringIO(data.decode("utf-8-sig"))):
        if not row or not row[0].startswith("Y") or not row[0][1:].isdigit():
            continue
        idx = int(row[0][1:])
        assert idx not in result
        while row and row[-1].strip() in ("","NA","NaN"):
            row.pop()
        result[idx] = np.array([float(v) if v.strip() not in ("","NA") else np.nan
                                for v in row[1:]])
    assert set(result)==set(range(1,23001)),len(result)
    return [result[j] for j in range(1,23001)]


def table(cache):
    out = []
    print("Loading annual M4 data",REV)
    for i in ORDER:
        file = "submission-"+i+".rar"
        data = blob(cache,"Point Forecasts/"+file)
        tar = os.getenv("M4_BSDTAR") or shutil.which("bsdtar") or "tar"
        csvdata = subprocess.check_output([tar,"-xOf",str((Path(cache)/file).resolve())])
        col = series(csvdata)
        out.append([v[[0,5]] for v in col])
        print(i,"rows",len(col),"bytes",len(data),flush=True)
    train = series(blob(cache,"Dataset/Train/Yearly-train.csv"))
    actuals = series(blob(cache,"Dataset/Test/Yearly-test.csv"))
    truth = np.array([v[[0,5]] for v in actuals])
    pred = np.stack(out,axis=2)
    last = np.array([v[-1] for v in train])
    scale = np.array([max(1e-8,np.abs(np.diff(v)).mean()) for v in train])
    momentum = np.array([[v[-1]-v[-2],(v[-1]-v[-4])/3] for v in train])
    use = np.isfinite(np.column_stack([last,truth,pred.reshape(len(truth),-1)])).all(1)
    assert np.isfinite(scale[use]).all() and np.isfinite(momentum[use]).all()
    order = np.random.default_rng(58175).permutation(np.flatnonzero(use))
    tr = order[:int(.6*len(order))]
    test = order[len(tr):]
    print("use/training/evaluation",len(order),len(tr),len(test))
    return dict(pred=pred, last=last, truth=truth, momentum=momentum, scale=scale, tr=tr,
                test=test)


if __name__=="__main__":
    import sys
    vals = table(sys.argv[1])
    if len(sys.argv)>2:
        np.savez_compressed(sys.argv[2],**vals)
