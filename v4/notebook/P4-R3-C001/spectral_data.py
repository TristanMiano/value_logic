"""Primary measurement inputs for W3. Cache original bytes outside the checkout."""

import gzip
import hashlib
import io
import re
import tempfile
import urllib.request
from pathlib import Path

import numpy as np


CIE = "https://files.cie.co.at/Publications-datasets/"
SOURCES = {
    "CIE_xyz_1931_2deg.csv": (CIE, "fa663e3535a7e0763a745993a1f0a192eb0275ac46ad2d1befd7626841e713c1"),
    "CIE_std_illum_D65.csv": (CIE, "e76f210bffff3d552ef7113025da5f325d5dfec200dd4b878b1a2f3a507032cb"),
    "CIE_std_illum_A_1nm.csv": (CIE, "61ef23fe146b8b665c74706717ab28cec7db6c9022993490bdc71991f43cb59b"),
    "munsell380_800_1.asc.gz": ("https://cs.uef.fi/pub/color/spectra/mspec/",
                               "e9125e8c984f024c0fb5242e9af9768b15a768714654ca853fd810b87bad88ed"),
    "fl_db.gz": ("https://www2.cs.sfu.ca/~colour/data/fluorescent_surface_spectra/",
                 "e8ef11ed5a35f07608fbc86fbd5edf522793c582bd8af1c852b7a38c53fa5124"),
}


def dataset(name):
    root, expected = SOURCES[name]
    cache = Path(tempfile.gettempdir()) / "value_logic_w3_c001"
    cache.mkdir(exist_ok=True)
    path = cache / name
    if path.exists():
        data = path.read_bytes()
    else:
        with urllib.request.urlopen(root + name, timeout=45) as response:
            data = response.read()
    if hashlib.sha256(data).hexdigest() != expected:
        raise ValueError(f"source bytes differ from the recorded version: {name}")
    if not path.exists():
        path.write_bytes(data)
    return data


def cie_table(name, grid):
    a = np.loadtxt(io.BytesIO(dataset(name)), delimiter=",")
    idx = np.searchsorted(a[:, 0], grid)
    assert np.array_equal(a[idx, 0], grid)
    return a[idx, 1:]


def munsell(grid):
    # Hiltunen's file orders 421 consecutive 1 nm measurements per chip.
    data = gzip.decompress(dataset("munsell380_800_1.asc.gz"))
    r = np.loadtxt(io.BytesIO(data)).reshape(1269, 421)
    assert grid.min() >= 380 and grid.max() <= 800
    return r[:, grid - 380]


def paired_lamps():
    text = gzip.decompress(dataset("fl_db.gz")).decode("ascii")
    surfaces = []
    for block in re.split(r"(?m)^#!\s*eof[ \t]*\r?$", text):
        # Ignore fully commented historical specimens. Two spellings of the
        # terminator occur. Keep the distinct older records in a separate group.
        parts = re.split(r"(?m)^# Older data[^\n]*", block)
        groups = []
        for part in parts:
            values = [float(line) for line in part.splitlines()
                      if line.strip() and not line.startswith("#")]
            if values:
                groups.append(np.array(values).reshape(-1, 2, 101))
        if groups:
            assert len(groups[0]) == 11
            if len(groups) > 1:
                assert len(groups) == 2 and len(groups[1]) == 19
            surfaces.append(tuple(groups))
    assert len(surfaces) == 11 and sum(len(s) == 2 for s in surfaces) == 6
    return surfaces
