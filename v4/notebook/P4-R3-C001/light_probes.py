"""Rank witnesses and the precision cost of one physically realizable contrast probe."""

import csv
import io
from fractions import Fraction
from itertools import combinations

import numpy as np
from sympy import Matrix

from lamp_transfer import normalize
from spectral_data import cie_table, dataset, paired_lamps


def exact_rank():
    def table(name):
        return {int(row[0]):[Fraction(v) for v in row[1:]]
                for row in csv.reader(io.StringIO(dataset(name).decode("ascii")))}
    obs = table("CIE_xyz_1931_2deg.csv")
    lamps = [table(n) for n in ("CIE_std_illum_D65.csv","CIE_std_illum_A_1nm.csv")]
    wavelengths = [420,450,500,550,600,650]
    minor = Matrix([[obs[l][k]*lamp[l][0] for l in wavelengths]
                    for lamp in lamps for k in range(3)]).det()
    assert minor < 0
    print("CIE unnormalized 6x6 minor at", wavelengths, "=", minor)


def one_probe(base, d):
    positive, negative = d>0,d<0
    assert positive.any() and negative.any()
    plus = np.min(base[negative]/-d[negative])
    minus = np.min(base[positive]/d[positive])
    return plus if plus >= minus else -minus


def main():
    exact_rank()
    eye = cie_table("CIE_xyz_1931_2deg.csv",np.arange(380,781,4))[:,1]
    gains = []
    for groups in paired_lamps():
        x,_ = normalize(groups[0],eye)
        for i,base in enumerate(x):
            for j,k in combinations([j for j in range(len(x)) if i != j],2):
                d = x[j]-x[k]
                step = one_probe(base,d)
                design = base+step*d
                assert np.min(design) >= -1e-12 and abs(design@eye-1) < 1e-11
                gains.append(1/abs(step))
    a = np.array(gains)
    print("contrast noise factors vs measuring both deployment lamps directly, n =",len(a))
    print("min, q10, q25, median, q75, q90, maximum", np.quantile(a,[0,.1,.25,.5,.75,.9,1]))
    print("factor <=1",sum(a<=1),"factor <=2",sum(a<=2))


if __name__ == "__main__":
    main()
