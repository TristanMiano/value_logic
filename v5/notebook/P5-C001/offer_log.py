"""Paired synthetic decisions for Theorem 12, P5-C001, Codex (GPT-6.3 Astra).
Run without arguments for the table. NumPy 2.2.5. No data files or network.
"""
import numpy as np


def quantile(s, f, purchases, width, cost_width):
    cells = max(1, int(round(2/cost_width)))
    bands = max(1, int(round(.5/width)))
    cell = np.minimum(((s+1)*cells/2).astype(int), cells-1)
    band = np.minimum((2*f*bands).astype(int), bands-1)
    # After this step, no offer can be matched to a purchase.
    counts = np.bincount(cell*bands+band, minlength=cells*bands).reshape(cells,bands)
    yes = np.bincount(cell[purchases], minlength=cells)
    cdf = counts.cumsum(axis=1)
    k = (cdf < yes[:,None]).sum(axis=1)
    i = np.arange(cells)
    extra = np.divide(cdf[i,k]-yes, counts[i,k], out=np.zeros(cells),
                      where=counts[i,k]>0)
    fee = np.where(yes>0, (k+1-extra)*.5/bands, 0.)
    # One cell whose predicted willingness to pay is highest.
    return (2*fee.argmax()+1)/cells-1


def study(n, reps=160):
    rng = np.random.default_rng(209737+n)
    errors = np.zeros((reps, 3, 5))
    for row in errors:
        center = rng.uniform(-.15,.15)
        s = rng.uniform(-1,1,n)
        f = rng.uniform(0,.5,n)
        w = s-center
        g0 = np.maximum(.8-abs(w),0)/8
        # True physical shift is .06. Alpha=1/4. Use the same offers and
        # direct-count benchmark for all rules, including the rare-error case.
        h = .06
        truth = center+h
        direct = 2*rng.binomial(n,(1+truth)/2)/n-1
        g = g0+.75*np.maximum(h/.75-w,0)+.25*np.maximum(-w,0)-np.maximum(h-w,0)
        lapse = rng.uniform(size=n) < .0001
        for j,sale in enumerate((f <= g, f <= g0, (f <= g) | lapse)):
            scores = np.where(sale,f,-1.)
            best = int(np.argmax(scores))
            chunks = scores.reshape(-1,2048)
            ranks = chunks.argmax(axis=1) + np.arange(n//2048)*2048
            estimates = np.where(sale[ranks],s[ranks],0.)
            guesses = [s[best] if sale.any() else 0., np.median(estimates)]
            for width in [.125,.5]:
                b = 2.5*max(n**(-.5),(width/n)**(1/3))
                guesses.append(quantile(s,f,sale,width,b))
            # Same number of direct observations of the site (separate benchmark).
            guesses.append(direct)
            row[j] = abs(np.array(guesses)-truth)
    for j,name in enumerate(("optimal","old","lapse")):
        data=errors[:,j]
        print(f"{n:7} {name:7}", " ".join(f"{v:.5f}" for v in data.mean(axis=0)),
              "largest SE",f"{np.max(data.std(axis=0,ddof=1))/np.sqrt(reps):.5f}")


if __name__=="__main__":
    print("n, rule, greatest paid quote, median of blocks, 4 bands, no quotes, direct site count")
    for n in (2048, 16384, 131072):
        study(n)
