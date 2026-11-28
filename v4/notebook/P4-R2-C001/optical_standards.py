"""Numerical reconstructions of changes to the realization of the metre."""
from decimal import Decimal as D, getcontext
from itertools import combinations

getcontext().prec = 40
C0 = D(299792458)
FI = D("473612214.830")  # MHz, iodine-127 i, 1983 adjusted conditions
FM = D("88376181.627")  # MHz, methane 1972
BEAT = D("96.0399")     # MHz, iodine-129 k minus iodine-127 i
FM_MHZ_TO_SPEED = D("1e-9")
PPB = D("1e9")


def ppb(ratio):
    return (ratio-1)*PPB


def emit(label, *values):
    print(label, " ".join(f"{v:.6f}" for v in values))


def wavelength_speed(fm, frequency=FI):
    return D(fm)*FM_MHZ_TO_SPEED*frequency


def cover(values, radii, retain):
    parts = []
    for group in combinations(range(len(values)),retain):
        left = max(values[j]-radii[j] for j in group)
        right = min(values[j]+radii[j] for j in group)
        if left <= right:
            parts.append((left,right))
    merged = []
    for left,right in sorted(parts):
        if merged and left <= merged[-1][1]:
            merged[-1] = (merged[-1][0],max(right,merged[-1][1]))
        else:
            merged.append((left,right))
    return merged


def historical():
    values = list(map(D,("632991399.0","632991399.8","632991400.0","632991398.0")))
    radii = list(map(D,(".8",".9","1.2","3")))
    weights = [1/r**2 for r in radii]
    for tag,v in (("printed",values[:-1]+[D("632993398.0")]),("original",values)):
        co = sum(x*w for x,w in zip(v,weights))/sum(weights)
        emit(tag+" inverse-variance wavelength/speed/ppb",co,wavelength_speed(co),
             ppb(wavelength_speed(co)/C0))
        for num in (3,4):
            for lo,hi in cover(v,radii,num):
                emit(tag+f" retained {num} wavelength/relative bounds",
                     lo,hi,ppb(wavelength_speed(lo,FI-D(".074"))/C0),
                     ppb(wavelength_speed(hi,FI+D(".074"))/C0))
    methane = wavelength_speed("3392231376",FM)
    emit("1972 methane c and new-over-old length in ppb",methane,ppb(methane/C0))
    for ref,m,i in (("center","3392231370","632991396"),
                    ("peak","3392231413","632991404")):
        cm,ci = wavelength_speed(m,FM),wavelength_speed(i)
        emit("BIPM "+ref+" two c/relative offsets/visible vs IR ppb",
             cm,ci,ppb(cm/C0),ppb(ci/C0),ppb(ci/cm))
    # Direct iodine/methane phase-speed ratio cancels the old length standard.
    ratio = D("5.359049258")
    def color(vi,beat,vm,lr):
        return (vi+beat)/(vm*lr)
    emit("clock and interferometer ratio, two-color ppb",
         (FI+BEAT)/FM,ratio,ppb(color(FI,BEAT,FM,ratio)))
    # Treat span of clustered observed ratios as a specified sensitivity case.
    # Enlarge by 2e-10 fraction on either end, conserving both clusters.
    low_lr = D("5.3590492555")*(1-D("2e-10"))
    high_lr = D("5.3590492604")*(1+D("2e-10"))
    low = color(FI-D(".074"),BEAT-D(".0098"),FM+D(".050"),high_lr)
    high = color(FI+D(".074"),BEAT+D(".0098"),FM-D(".050"),low_lr)
    emit("two-color sensitivity box ppb",ppb(low),ppb(high))
    emit("wrong iodine isotope/component retained at the iodine frequency",
         ppb(color(FI,D(0),FM,ratio)))
    # Independent 2007 measurement on old i component and 2003 f to i table.
    comb = D("473612214712.96")  # kHz
    f = D("473612353604")
    old_from_f = f - D("138892")
    emit("new f read as old i ppb / after translation ppb / kHz residual",
         ppb(f/comb),ppb(old_from_f/comb),old_from_f-comb)
    emit("1983 i minus 2007 i kHz",1000*FI-comb)
    # NIST published two corrections, both included in the final comb mean.
    raw = comb - D("7.25") + D(".493")
    emit("direct comb, original/improved difference from old i reference (kHz)",
         raw-old_from_f,comb-old_from_f)
    assert ppb(low) > -5 and ppb(high)<5


if __name__=="__main__":
    historical()
