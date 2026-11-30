"""Fetch the two public Bennett et al. experiment components and verify source hashes."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
from pathlib import Path
from time import sleep
from urllib.request import urlopen


COMPONENTS={"exp1":"465wm", "exp2":"q7x4d"}


def contents(url):
    for attempt in range(3):
        try:
            with urlopen(url, timeout=20) as stream:
                return stream.read()
        except OSError:
            if attempt==2:
                raise
            sleep(1+attempt)


def fetch(directory):
    for exp,node in COMPONENTS.items():
        root=directory/exp
        root.mkdir(parents=True,exist_ok=True)
        url=f"https://api.osf.io/v2/nodes/{node}/files/osfstorage/?page%5Bsize%5D=100"
        entries=json.loads(contents(url))
        assert entries["links"]["next"] is None
        def acquire(entry):
            att=entry["attributes"]
            name=att["name"]
            if not name.endswith(".mat"):
                return
            if Path(name).name!=name:
                raise ValueError(name)
            path=root/name
            expected=att["extra"]["hashes"]["sha256"]
            data=path.read_bytes() if path.exists() else contents(entry["links"]["download"])
            if sha256(data).hexdigest()!=expected:
                raise ValueError("Source mismatch: "+name)
            if not path.exists():
                path.write_bytes(data)
        with ThreadPoolExecutor(4) as pool:
            list(pool.map(acquire,entries["data"]))
        print(exp,len(list(root.glob("*.mat"))),fingerprint(root))


def fingerprint(directory):
    text="".join(p.name+" "+sha256(p.read_bytes()).hexdigest()+"\n" for p in sorted(directory.glob("*.mat")))
    return sha256(text.encode()).hexdigest()


if __name__=="__main__":
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("directory",type=Path)
    fetch(parser.parse_args().directory)
