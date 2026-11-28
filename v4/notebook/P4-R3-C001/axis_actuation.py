"""Independent periodic-control replay for the cost of a signed axis on a loop."""

import math

import numpy as np


def mean_cost(rate):
    if rate >= 0.5:
        return 1/(4*rate+2)
    a, b = 0.5-rate, 0.5+rate
    return 0.5 - (1/a-1/b)*math.sin(math.pi*a)/(4*math.pi)


def periodic_grid(rate, n=30, m=480):
    """Minimum over all closed piecewise-linear controls on a finite grid.

    We integrate the continuous loss exactly along each constant-speed arc.
    Relative orientation must finish antipodal to where it started.
    """
    theta = 2*np.pi*np.arange(m)/m
    max_step = round(rate*m/n)
    assert abs(max_step-rate*m/n) < 1e-10 and m % (2*n) == 0
    moves = []
    for step in range(-max_step,max_step+1):
        d = step-m//(2*n)
        delta = 2*np.pi*d/m
        cost = (1-np.cos(2*theta+delta)*np.sinc(delta/np.pi))/(2*n)
        moves.append((d,cost))
    starts = np.arange(m//2)
    current = np.full((len(starts),m),np.inf)
    current[starts,starts] = 0
    for _ in range(n):
        new = np.full_like(current,np.inf)
        for shift,cost in moves:
            np.minimum(new,np.roll(current+cost,shift,axis=1),out=new)
        current = new
    return float(np.min(current[starts,starts+m//2]))


if __name__ == "__main__":
    for rate in (0, 0.125, 0.25, 0.375, 0.5, 1, 2):
        true, checked = mean_cost(rate), periodic_grid(rate)
        print(f"L={rate:g}, continuous {true:.9f}, discrete path optimum {checked:.9f}")
        assert abs(true-checked) < 1e-11
