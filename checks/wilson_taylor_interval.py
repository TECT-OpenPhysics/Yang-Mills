"""Check rational endpoint envelopes; not a finite Kirk-source evaluation."""
from fractions import Fraction as Q
from math import factorial
import json


def bessel_upper():
    terms = [Q(36**j, factorial(j)*factorial(j+1)) for j in range(16)]
    upper = (sum(j * terms[j] for j in range(15)) + 30*terms[15]) / (
        6*sum(terms[:15]))
    assert Q(36, 15*17) < Q(1, 2) and upper < Q(439, 500)
    return upper


def constants():
    a = Q(439, 500)
    tau_bound = 2*Q(1, 3) + 2*Q(1, 3)*Q(1, 27)/(1-Q(1, 9))
    assert tau_bound == Q(25, 36)
    assert 1+Q(23, 2)*tau_bound**2 < Q(64, 25)**2
    assert Q(17, 4)*2+3 == Q(23, 2)
    assert 4*a*Q(64, 25) == Q(28096, 3125)
    assert 1+3*a == Q(1817, 500)
    assert 4*a*Q(64, 25)+1+3*a == Q(157809, 12500)
    assert 1-a == Q(61, 500)


def pin_sizes():
    L = 16
    assert L**3-1 == 4095 and L**2*(L-1) == 3840 and 3*L**3 == 12288
    moment = Q(1)
    for j in range(3):
        moment *= (Q(3, 2)+j)/(3+j)
    assert moment == Q(7, 32)


if __name__ == "__main__":
    upper = bessel_upper()
    constants()
    pin_sizes()
    print(json.dumps({"check": "PASS", "heat_bath_upper_exact": str(upper),
                      "signed_radius_per_pin_envelope": "1817/500",
                      "absolute_remainder_radius_per_pin_envelope": "157809/12500",
                      "actual_Kirk_remainder": None, "actual_comparison_sign": None}))
