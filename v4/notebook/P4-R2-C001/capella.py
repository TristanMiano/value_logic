"""Read four Capella catalog tables and test what survives masking parts of the orbit."""

import argparse
import csv
from hashlib import sha256
from io import StringIO
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen

import numpy as np
from scipy.optimize import minimize_scalar
from scipy.stats import norm

# Digests include field names, units, separators and data. The server prepends
# a comment block containing the request time, which changes on every retrieval.
TABLES = {
    "cfa": ("J/ApJ/700/1349/table1", "c81b92f211703fa424e5d7fabe2908dfdb59f9e6dfd24ea8a37f2e5092dc9256"),
    "stella": ("J/A+A/531/A89/table1", "779f50d5a33e84e071bf09819ebf7206a653f57915d90a7615b93b82a46ccdcc"),
    "polar": ("J/ApJ/700/1349/table4", "e9628ae84599c5b68ca0ab2660ac5c20f430a6c0af6f17e972629c8a6bc1e74c"),
    "xy": ("J/ApJ/700/1349/table5", "3db72dd921e8fa6dab6d8a2b2618b542d320338d326c88fe90aa038bd772a9ff"),
}
PUBLISHED_PERIOD = 104.02128
SOLAR_MASS_PARAMETER = 1.3271244e20


def load_table(directory, name):
    source, expected = TABLES[name]
    filename = directory / name
    if not filename.exists():
        query = urlencode({"-source": source, "-out.all": "", "-out.max": "unlimited", "-sort": "recno"})
        with urlopen("https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?"+query, timeout=45) as response:
            raw = response.read().decode()
        canonical = "\n".join(line for line in raw.splitlines() if line.strip() and not line.startswith("#"))+"\n"
        data = canonical.encode()
        if sha256(data).hexdigest() != expected:
            raise ValueError(f"Received different catalog content for {source}")
        filename.write_bytes(data)
    data = filename.read_bytes()
    if sha256(data).hexdigest() != expected:
        raise ValueError(f"Changed local table {filename}")
    stream = StringIO(data.decode())
    names = stream.readline().strip().split("\t")
    stream.readline()
    stream.readline()
    return list(csv.DictReader(stream, fieldnames=names, delimiter="\t"))


def column(rows, key):
    return np.array([float(r[key]) for r in rows])


def fit_linear(design, response, error):
    return np.linalg.lstsq(design / error[:, None], response / error, rcond=None)[0]


def harmonics(times, period, multiple=1, constant=True):
    phase = 2*np.pi*multiple*(times-times[0])/period
    columns = [np.cos(phase), np.sin(phase)]
    if constant:
        columns.insert(0, np.ones(len(phase)))
    return np.column_stack(columns)


def velocity_orbit(rows, period):
    times = column(rows, "JD" if "JD" in rows[0] else "HJD")
    design = harmonics(times, period)
    amps = []
    chi2 = 0.
    for star in ("A", "B"):
        obs = column(rows, "RV"+star)
        err = column(rows, "e_RV"+star)
        coeff = fit_linear(design, obs, err)
        amps.append(float(np.hypot(*coeff[1:])))
        chi2 += np.sum(((design @ coeff - obs)/err)**2)
    return amps, float(chi2)


def fit_period(rows):
    def residual(period):
        return velocity_orbit(rows, period)[1]
    grid = np.linspace(102, 106, 401)
    losses = [residual(p) for p in grid]
    ix = int(np.argmin(losses))
    assert 0 < ix < len(grid)-1
    fit = minimize_scalar(residual, bounds=(grid[ix-1], grid[ix+1]), method="bounded",
                          options={"xatol": 1e-9})
    return float(fit.x)


def wilson(rows):
    # Fit v_A + q v_B = b; each date has its own underlying orbital velocity.
    va, vb = column(rows, "RVA"), column(rows, "RVB")
    ea, eb = column(rows, "e_RVA"), column(rows, "e_RVB")

    def profiled(q):
        weights = 1/(ea**2+(q*eb)**2)
        intercepts = va+q*vb
        intercept = np.average(intercepts, weights=weights)
        return np.sum(weights*(intercepts-intercept)**2)

    return minimize_scalar(profiled, bounds=(.7,1.3), method="bounded").x


def projected_mass(period_days, k_a, k_b, eccentricity=0.):
    return (period_days*86400 * ((k_a+k_b)*1000)**3 * (1-eccentricity**2)**1.5
            / (2*np.pi*SOLAR_MASS_PARAMETER))


def folded_inclination(cosine):
    return float(np.degrees(np.arccos(cosine)))


def scalar_separations(rows, period):
    # Circular orbit. No position angle, radius scale, phase origin or
    # direction of revolution enters the ratio of the two fitted axes.
    design = harmonics(column(rows, "HJD"), period, multiple=2)
    radii, errors = column(rows, "rho"), column(rows, "e_rho")
    center, a, b = fit_linear(design, radii**2-errors**2, 2*radii*errors)
    contrast = np.hypot(a,b)
    cosine = np.sqrt((center-contrast)/(center+contrast))
    return folded_inclination(cosine)


def sky_vectors(rows, period):
    design = harmonics(column(rows, "HJD"), period, constant=False)
    maps = [fit_linear(design, column(rows,k), column(rows,"e_"+k)) for k in ("DelX","DelY")]
    axes = np.linalg.svd(np.array(maps), compute_uv=False)
    return folded_inclination(axes[1]/axes[0])


def unordered_upper_mass(rows, projected, error_multiples, max_eccentricity=0.):
    radii, err = column(rows,"rho"), column(rows,"e_rho")
    smallest_upper = np.min(radii+error_multiples*err)
    largest_lower = np.max(radii-error_multiples*err)
    ratio = (1+max_eccentricity)*smallest_upper/((1-max_eccentricity)*largest_lower)
    if ratio >= 1:
        return np.inf
    return projected/(1-ratio**2)**1.5


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    directory = parser.parse_args().directory
    directory.mkdir(parents=True, exist_ok=True)
    tables = {name: load_table(directory,name) for name in TABLES}
    projected = {}
    print("Spectra / dates / fitted period / K_A / K_B / q from dates / q without dates / projected mass")
    for key in ("cfa","stella"):
        rows = tables[key]
        p = fit_period(rows)
        (ka,kb), _ = velocity_orbit(rows,p)
        projected[key] = projected_mass(p,ka,kb)
        print(key,len(rows),*(f"{x:.6f}" for x in (p,ka,kb,ka/kb,wilson(rows),projected[key])))
    print("Sky data / visits / acute inclination / paired CfA total mass / paired STELLA total mass")
    polar = [r for r in tables["polar"] if r["rho"].strip() and r["e_rho"].strip()]
    for label, rows, method in (
            ("all separations",polar,scalar_separations),
            ("first polar series",[r for r in polar if int(r["Ref"])==41],scalar_separations),
            ("last polar series",[r for r in polar if int(r["Ref"])==44],scalar_separations),
            ("Cartesian offsets",tables["xy"],sky_vectors)):
        inc = method(rows,PUBLISHED_PERIOD)
        factor = np.sin(np.radians(inc))**3
        print(label, len(rows), *(f"{x:.5f}" for x in (inc,projected["cfa"]/factor,projected["stella"]/factor)))
    fit = projected_mass(104.02128,25.9611,26.860,.00089)
    full = fit / np.sin(np.radians(137.156))**3
    assert abs(full-(2.5687+2.4828)) < .001
    print(f"Published 2015 fit, projected {fit:.5f}, combined {full:.5f}")
    print("Only unordered separations, mass upper bound conditional on each error box")
    for label, rows in (("all",polar),("most recent polar series",[r for r in polar if int(r["Ref"])==44])):
        print(label, *(f"{unordered_upper_mass(rows,fit,k):.5f}" for k in (0,1,3,5)))
    # If the 70 radial errors and four orbital-parameter errors have standard
    # normal marginal tails, this simultaneous box has at least 95% coverage.
    # No independence is required. The catalog does not establish those tails.
    k = norm.isf(.05/(2*(len(polar)+4)))
    p_hi = 104.02128+k*.00016
    a_hi, b_hi = 25.9611+k*.0044, 26.860+k*.017
    e_hi = .00089+k*.00011
    projected_hi = projected_mass(p_hi,a_hi,b_hi)
    print(f"Joint idealized envelope: k={k:.5f}, H_upper={projected_hi:.5f}, "
          f"M_upper={unordered_upper_mass(polar,projected_hi,k,e_hi):.5f}")
    for inc in (42.,43.,44.,90.):
        print(f"Same spectroscopic orbit, inclination {inc:g}, total {fit/np.sin(np.radians(inc))**3:.5f}")


if __name__ == "__main__":
    main()
