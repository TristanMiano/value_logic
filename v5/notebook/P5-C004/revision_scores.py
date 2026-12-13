from revision import Curve, CASES, METHODS, FILE, T, CUT, np, log, world, PIECES
from scipy.stats import t


def ci(x):
    a = x.mean()
    e = t.ppf(.975,len(x)-1)*x.std(ddof=1)/np.sqrt(len(x))
    return "%.6f [%.6f, %.6f]"%(a,a-e,a+e)


def report():
    with np.load(FILE,allow_pickle=False) as z:
        assert z['T']==T and z['cut']==CUT
        assert tuple(z['methods'])==METHODS and np.allclose(z['cases'],CASES)
        rows = z['rows']
        p = z['p']
    for i,(k,a) in enumerate(CASES):
        print("K =",k,"free",a)
        curve = Curve(k,a)
        h = world(p,a)
        theoretical,counts = curve.evaluate(h)
        average = lambda y:np.trapezoid(y,curve.p)/.4
        common,cr = curve.evaluate(curve.average)
        print("prior prices adaptive, common, calendar, free; annualized counts adaptive and common",
              average(curve.evaluate(curve.h)[0]),common,curve.average*curve.ratio,
              curve.average,average(curve.evaluate(curve.h)[1]),cr)
        price = rows[:,:,i,:,:,0]+k*rows[:,:,i,:,:,1]
        for y,logt,r in [(price.sum(-1),log(T),rows[:,:,i].sum(3)),
                         (price[...,1],log(T/CUT),rows[:,:,i,: ,1,:])]:
            bill = y/logt
            print("length in natural log",logt,"bills",bill.mean((0,1)).round(6))
            gain = (bill[:,:,2]-bill[:,:,0]).mean(1)
            print("calendar saving",ci(gain),"fraction",gain.mean()/(
                curve.average*curve.ratio-average(curve.evaluate(curve.h)[0])))
            print("vs common",ci((bill[:,:,1]-bill[:,:,0]).mean(1)))
            J = r[:,:,0,1]
            rate = J/logt
            print("mean J, mean rate, corr prediction",
                  J.mean(),rate.mean(),np.corrcoef(counts.ravel(),rate.ravel())[0,1])
            if a==0.:
                n = T if logt==log(T) else T-CUT
                guess = curve.inverse(rate)
                checked = r[:,:,0,2]/(2*n)
                print("inverse MAE",ci(abs(p-guess).mean(1)),"checks",ci(abs(p-checked).mean(1)))
                # Calibrate with an intercept and slope on the observed
                # frequency, giving equal weight to all first-half cases.
                cut = PIECES//2
                coeff = np.polyfit(rate[:cut].ravel(),p[:cut].ravel(),1)
                calibrated = np.polyval(coeff,rate[cut:]).clip(.05,.45)
                print("held-out calibration",ci(abs(p[cut:]-calibrated).mean(1)),
                      "vs mean",ci(abs(p[cut:]-.25).mean(1)))
        if a:
            for group in np.arange(.05,.45,.05):
                keep = (p>=group)&(p<group+.05)
                print(group,"late rate / forecast",rate[keep].mean(),counts[keep].mean())


if __name__=="__main__":
    report()
