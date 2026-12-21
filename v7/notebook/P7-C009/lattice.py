"""P7-C009. Check every coefficient on the lattice by integer arithmetic."""
import numpy as np


def basis(n, d, a):
    # Evaluate linear functionals on point indicators. Rows are shifted positions.
    grid = np.arange(-n-d, n+d+1)
    plus = grid-a
    minus = grid+a
    valid = lambda t: (abs(t)<=n).astype(np.int64)
    A = valid(plus)-valid(minus)
    B = plus*valid(plus)+minus*valid(minus)-2*grid*valid(grid)
    step = (grid>0).astype(np.int64)
    band = abs(grid)>n-d
    assert (A[~band]==0).all() and (B[~band]==0).all()
    assert abs(A).max()<=1 and abs(B).max()<=n+d
    assert A@step==2*a and B@step==-a*a
    return A,step,band


def main():
    shapes = [(n,d) for n in range(2,18) for d in range(1,n)] + [(28,12)]
    count = entries = 0
    for n,d in shapes:
        data = {a:basis(n,d,a) for a in range(-d,d+1)}
        for a,(A,h,band) in data.items():
            for b,(B,_,_) in data.items():
                joint = np.outer(A,B)
                assert (joint[~np.outer(band,band)]==0).all()
                assert abs(joint).max()<=1 and h@joint@h == 4*a*b
                count += 1
                entries += joint.size
    print('shift pairs',count,'corner coefficients',entries)


if __name__ == '__main__':
    main()
