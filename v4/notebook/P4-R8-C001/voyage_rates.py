"""Reprice Cook's reported positions on two successive portions of the third voyage.

Numbers are transcribed from volume I (1784), pp. 19–20, 143–144, 418–419.
Angles are integer arcseconds until the final conversion. No fitted parameters.
"""

from fractions import Fraction
from math import asin, cos, degrees, radians, sin


def dms(degrees_, minutes, seconds=0):
    return 3600 * degrees_ + 60 * minutes + seconds


def surface_minutes(angle, latitude):
    return 120 * degrees(asin(cos(radians(latitude)) * sin(radians(angle / 3600) / 2)))


def compare(name, reference, inherited, updated, latitude):
    old, new = inherited - reference, updated - reference
    crossing = Fraction(inherited + updated, 2) - reference
    print(name, "signed residuals, arcminutes", old / 60, new / 60,
          "switch reference east by", float(crossing / 60),
          "surface arcminutes", *(round(surface_minutes(abs(k), latitude), 4) for k in (old, new)))
    assert abs(new) < abs(old)
    return old, new


def main():
    cove = compare("Meretoto / Ship Cove", dms(174, 25, 15), dms(175, 26, 30),
                   dms(174, 56, 12), -(41 + 6 / 60))
    annamooka = compare("Annamooka", dms(184, 55, 18) + dms(0, 16),
                        dms(186, 12, 27), dms(184, 37), -(20 + 15 / 60))
    assert cove == (3675, 1857)
    assert annamooka == (3669, -2058)

    direct, before, after = dms(16, 37, 10), dms(16, 33, 30), dms(16, 28)
    printed, watch = dms(16, 30, 40), dms(16, 31)
    simple = Fraction(direct + before + after, 3)
    print("Santa Cruz westings, seconds from the watch: direct, printed mean, simple mean",
          direct - watch, printed - watch, simple - watch)
    print("equal-weight minus reported mean, seconds", simple - printed)
    assert simple - printed == Fraction(400, 3)


if __name__ == "__main__":
    main()
