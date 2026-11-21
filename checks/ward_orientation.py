"""Exact orientation check on the commuting SU(2) subgroup of the marked history."""
from fractions import Fraction as Q
import json


def times(p, q):
    # aI + bH, H^2=-I. Normalized real trace is the first component.
    a, b = p
    c, d = q
    return a*c - b*d, a*d + b*c


def adjoint(p):
    return p[0], -p[1]


def endpoint(exp_t):
    r = Q(exp_t)
    return 2*r/(r*r+1), (r*r-1)/(r*r+1)


def defect(z):
    # Forward and reversed temporal loops: s(z w*) and s(w z*).
    identity, h = (1, 0), (0, 1)
    forward = times(z, adjoint(h))[0] - times(identity, adjoint(h))[0]
    reversed_loop = times(h, adjoint(z))[0] - times(h, identity)[0]
    if forward != reversed_loop:
        raise ValueError("The real trace changed on loop reversal.")
    return -forward


def main():
    zp, zm = endpoint(2), endpoint(Q(1, 2))
    if times(zp, adjoint(zp)) != (1, 0) or zm != adjoint(zp):
        raise ValueError("Invalid SU(2) endpoints.")
    inverse, forward = defect(zp), defect(zm)
    if (inverse, forward) != (-Q(3, 5), Q(3, 5)):
        raise ValueError("Incorrect finite score or transport convention.")
    print(json.dumps({"check": "PASS", "inverse_push_score_per_beta": str(inverse),
                      "forward_push_score_per_beta": str(forward),
                      "source_specific_plaquette_mean": None}))


if __name__ == "__main__":
    main()
