"""Compare free, frozen-calibration and steered rates to dated physical standards."""

from collections import Counter
from fractions import Fraction
import hashlib

import numpy as np

from metrology_archive import STANDARDS, calibrations, mjd, text


START, END = 58479, 60674  # Monthly intervals for January 2019 through December 2024.
LAST_RELEASE = 2610


def correction(cal, lo, hi):
    parts = [(max(0,min(hi,b)-max(lo,a)),v) for a,b,v in cal if a<hi and b>lo]
    assert sum(days for days,_ in parts) == hi-lo
    return sum(days*v for days,v in parts)/(hi-lo)


def losses(s,d,old):
    # d = minus the frequency offset of TAI from the standard; s = f(EAL)-f(TAI).
    return np.abs([s-d,s-old-d,-d])


def summarize(name, observations):
    if not observations:
        return
    a = np.array([r[3] for r in observations])
    print(name, 'measurements',len(a),'distinct standard names',len(set(r[0] for r in observations)),
          'mean absolute error raw/frozen/steered',np.round(a.mean(axis=0),5),
          'medians',np.round(np.median(a,axis=0),5),
          'steered closer/tied than frozen',int((a[:,2]<a[:,1]-1e-9).sum()),
          int(np.isclose(a[:,2],a[:,1],atol=1e-9,rtol=0).sum()))


def study():
    cal = calibrations()
    day = mjd(2018,12,15)
    old = correction(cal,day,day+1)
    print('fixed December 2018 correction in 1e-15',old)
    aggregate, by_period, later = [], {}, []
    shift = float((Fraction('444779044095486.3') / Fraction('444779044095485.347') - 1)*10**15)
    digest = hashlib.sha256()
    for line in text('taipsfs/fpsfs-ftai'):
        v = line.split()
        if len(v)!=4 or not v[-1].isdigit() or not 1901<=int(v[-1])<=2412:
            continue
        lo,hi = map(int,v[0].split('-'))
        s,d = correction(cal,lo,hi),float(v[1])*1e15
        aggregate.append(('BIPM',lo,hi,losses(s,d,old)))
        digest.update(f'{lo} {hi} {v[1]} {s:.9f}\n'.encode())
    assert len(aggregate)==72
    for standard in STANDARDS:
        for line in text(f'taipsfs/{standard}-ftai'):
            v = line.split()
            if len(v)<14 or v[0].startswith('#') or not v[1].isdigit():
                continue
            lo,hi = map(int,v[1:3])
            flag=v[12]
            assert flag in ('Y','N')
            # Secondary standards additionally publish the year of their frequency recommendation.
            after_flag=v[13:]
            if len(after_flag)>1 and after_flag[0].isdigit() and after_flag[1].isdigit():
                issue=int(after_flag[1])
            else:
                issue=int(after_flag[0])
            if issue>LAST_RELEASE:
                continue
            if not START<=lo<hi<=END:
                if standard=='mikes_sr+1' and v[13]=='2025' and issue<=LAST_RELEASE:
                    later.append((v[0],lo,hi,float(v[3]),flag,issue))
                continue
            s, d = correction(cal,lo,hi),float(v[3])
            key = v[0],lo,hi
            row = (v[0],lo,hi,losses(s,d,old),flag,issue,s,d,v[13])
            previous = by_period.get(key)
            if previous and previous[5] == issue:
                assert np.allclose(previous[3],row[3]) and previous[4] == flag
            if not previous or previous[5] < issue:
                by_period[key] = row
    individual = [by_period[k] for k in sorted(by_period)]
    for item,lo,hi,_,flag,issue,s,d,ref in individual:
        digest.update(f'{item} {lo} {hi} {d:.5f} {flag} {issue} {s:.9f} {ref}\n'.encode())
    for row in later:
        digest.update(f'{row}\n'.encode())
    print('semantic digest',digest.hexdigest())
    summarize('monthly BIPM evaluation',aggregate)
    for flag in ('Y','N'):
        group=[r for r in individual if r[4]==flag]
        summarize(f'individual, steering flag {flag}',group)
        if flag=='N':
            print('nonsteering records by instrument and release',Counter((r[0],r[5]) for r in group))
            assert all(r[8]=='2021' for r in group)
            translated = [(r[0],r[1],r[2],losses(r[6],r[7]+shift,old)) for r in group]
            summarize('same old physical measurements, 2025 frequency reference', translated)
            print('reference change in 1e-15',shift)
    dnew=np.array([r[3] for r in later])
    print('later MIKES on new scale',len(later),'mean signed, MAE and reconstructed old MAE',
          dnew.mean(),np.abs(dnew).mean(),np.abs(dnew-shift).mean(),
          'steer flag',set(r[4] for r in later))
    return digest.hexdigest()


if __name__=='__main__':
    study()
