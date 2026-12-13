"""Post-test scales from the analytic price curve and martingale variance."""
from revision import np, CASES, Curve, T, CUT, FILE, world
from scipy.special import dawsn
from scipy.interpolate import CubicSpline
from scipy.integrate import cumulative_simpson, quad


def variance(c,p):
    y = c.b
    integrand = np.exp(y*y/2)*(2*np.sqrt(2)*dawsn(y/np.sqrt(2)))**2
    inner = cumulative_simpson(integrand, x=y, initial=0)
    G = cumulative_simpson(2*np.exp(-y*y/2)*inner,x=y,initial=0)
    b = c.bound(world(p,c.a))
    return CubicSpline(c.b,G)(b)/np.interp(b,c.b,c.F)**3


def derivatives(c,h):
    b = c.bound(h)
    D = np.sqrt(2)*dawsn(b/np.sqrt(2))
    F = np.interp(b,c.b,c.F)
    Lp = (D-b*(1-b*D))/D**2
    db = -c.k/(h*h*Lp*F)
    slope = b*b/F
    curv = db*(2*b*F-b*b*2*D)/F**2
    freq_slope = -db*2*D/F**2
    assert (curv<0).all()
    return slope, curv, freq_slope


def evaluate():
    with np.load(FILE,allow_pickle=False) as z:
        data,p = z['rows'],z['p']
    for i,(k,a) in enumerate(CASES):
        c = Curve(k,a)
        _,nu = c.evaluate(world(p,a))
        v = variance(c,p)
        print("K",k,"free",a)
        for counts,L in [(data[:,:,i,0,:,1].sum(2),np.log(T)),
                         (data[:,:,i,0,1,1],np.log(T/CUT))]:
            stat = (counts-L*nu)/np.sqrt(L*v)
            print("log volume",L,"standardized deviation mean, sd",stat.mean(),stat.std())
        if a:
            continue
        h0 = np.array([.375])
        slope,d2,r = derivatives(c,h0)
        sig = np.sqrt(variance(c,np.array([.25]))[0])
        b = c.bound(.375)
        def D(t):
            return quad(lambda s:np.exp(.5*(s*s-t*t)),0,t)[0]
        def Gp(t):
            return 2*quad(lambda s:np.exp(.5*(s*s-t*t))*4*D(s)**2,0,t)[0]
        assert abs(sig**2-quad(Gp,0,b)[0]/np.interp(b,c.b,c.F)**3)<1e-6
        print("p=.25 frequency",c.evaluate(.375)[1],"count sd / sqrt(L)",sig,
              "inverse sd * sqrt(L)", 2*sig/r[0])
        # Curvature coordinate. Compare no disclosure, equal bins and
        # high-resolution price. Equal bins give upper bounds on the optimum.
        h = np.linspace(.275,.475,65537)
        first,second,_ = derivatives(c,h)
        f = c.evaluate(h)[0]
        assert abs(np.diff(f)/np.diff(h)-.5*(first[1:]+first[:-1])).max()<1e-4
        entropy = np.log(.2)+np.trapezoid(.5*np.log(-second/2),h)/.2
        constant = np.exp(2*entropy)/(2*np.pi*np.e)
        low = np.trapezoid(f,h)/.2
        print("high rate coefficient",constant,"baseline",low)
        for bits in (0,1,2,4):
            mid = .275+.2*(np.arange(1<<bits)+.5)/(1<<bits)
            fhat = c.evaluate(mid)[0].mean()
            print("bits",bits,"equal bin excess",fhat-low,"scaled",(fhat-low)*4**bits)


if __name__=="__main__":
    evaluate()
