"""What one paid clock comparison can establish for choosing or blending instruments."""

from math import asin, cos, exp, log, pi, sin, sqrt

from scipy.integrate import quad
from scipy.special import ndtr


def main():
    # An admissible school gives one side independent N(0,1/4) errors, the
    # other N(0,7/4), or the reverse. A same-side contrast has these variances.
    low, high = .5,3.5
    crossing = sqrt(low*high*log(high/low)/(high-low))
    a,b = (2*ndtr(crossing/sqrt(var))-1 for var in (low, high))
    tv = a-b
    def density(x,var):
        return exp(-x*x/(2*var))/sqrt(2*pi*var)
    def second(x):
        p,q=density(x,low),density(x,high)
        return (p-q)**2/(p+q) if p+q else 0.
    # Symmetry removes the 1/2 from the equal-prior mixture.
    full = quad(second,0,100,epsabs=1e-12)[0]
    binary = (a-b)**2/2 * (1/(a+b) + 1/(2-a-b))
    print('variance threshold reading',crossing,'total variation',tv)
    print('gain selecting one instrument',.75*tv)
    print('gain optimally blending, full reading / sign of favored world',
          .28125*full,.28125*binary)
    assert 0 < binary < full < 1

    # Paired old readings are A-C and B-C. Their orthonormal sum/difference are
    # independent Gaussian coordinates within each world. In polar coordinates
    # s = radius**2/2 absorbs the radial Jacobian for both normal densities.
    eigen = [(2-1.75,2+1.75),(2-.25,2+.25)]
    constants = [1/(2*pi*sqrt(x*y)) for x,y in eigen]
    def angle(theta, square):
        h = [cos(theta)**2/x + sin(theta)**2/y for x,y in eigen]
        def radial(s):
            f,g = (c*exp(-s*t) for c,t in zip(constants,h))
            if square:
                return .5*(f-g)**2/(f+g) if f+g else 0.
            return max(f-g,0)
        cut = log(constants[0]/constants[1])/(h[0]-h[1]) if h[0]!=h[1] else -1
        points = [cut] if 0 < cut < 220 else None
        return quad(radial,0,220,points=points,epsabs=2e-12)[0]
    joint_tv, joint_square = [4*quad(lambda t:angle(t, second_moment),0,pi/2,epsabs=1e-9)[0]
                               for second_moment in (False,True)]
    sign_prob = [.5+asin(r/2)/pi for r in (1.75,.25)]
    sign_tv = sign_prob[0]-sign_prob[1]
    print('joint older contrasts: single/mixture gain', .75*joint_tv,.28125*joint_square)
    print('same sign indicator from both old contrasts: single gain',.75*sign_tv)
    assert joint_tv > tv and joint_square > full


if __name__=='__main__':
    main()
