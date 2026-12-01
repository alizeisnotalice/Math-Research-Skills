#!/usr/bin/env python3
"""Check scalar and numerical constants in the frozen V22 proof exactly."""

import argparse
from fractions import Fraction
import json
from math import isqrt, prod
from pathlib import Path
import sys


intervals = Path(__file__).resolve().parents[2] / "math-l03-rational-and-interval-certificates/scripts"
sys.path.insert(0, str(intervals))
from rational_log_bounds import integer_log_bounds, log2_bounds, log_unit_bounds


BASE_PRIMES = (2, 3, 5, 7, 11, 13, 17, 37, 41, 2399)
GAMMA = BASE_PRIMES + (19, 23)
E_DENOMINATOR = 25920000
E_NUMERATOR = 1081567619
K = 56 * 331**43


def primes_up_to(limit):
    primes = []
    for n in range(2, limit + 1):
        if all(n % p for p in primes if p <= isqrt(n)):
            primes.append(n)
    return primes


def valuation(n, p):
    n = abs(n)
    depth = 0
    while n % p == 0:
        n //= p
        depth += 1
    return depth


def rational_valuation(value, p):
    return valuation(value.numerator, p) - valuation(value.denominator, p)


def mod_unit(value, p, modulus):
    unit = value * Fraction(p) ** (-rational_valuation(value, p))
    return unit.numerator * pow(unit.denominator, -1, modulus) % modulus


def scalar_r(s):
    return (2401 + 2400*s) * (343 + 375*s) * (1+s)


def scalar_checks():
    p = 331
    r_values = [scalar_r(2**20*x*x % p) % p for x in range(p)]
    shifted = [(E_DENOMINATOR*r+E_NUMERATOR) % p for r in r_values]
    r0 = scalar_r(0)
    den_unit8 = E_DENOMINATOR//2**9
    ratio_unit8 = (r0 * den_unit8 * pow(E_NUMERATOR, -1, 8)) % 8
    # For integral X, s is zero modulo 8, so r_s has the same odd residue as r0.
    # The numerator of r_s-e_s after multiplying by 2^9 is constant modulo 8.
    return {
        "scalar_range":r0==823543 and r0>Fraction(E_NUMERATOR,E_DENOMINATOR),
        "scalar_source_factorizations":E_NUMERATOR==11*47*1019*2053 and E_DENOMINATOR==2**9*3**4*5**4,
        "scalar_anchor_integral_residues":all(r_values) and all(shifted) and E_DENOMINATOR % p != 0,
        "scalar_anchor_negative_x_valuation":(2400*375) % p != 0 and E_DENOMINATOR % p != 0,
        "scalar_anchor_v331_K":valuation(K,p)==43,
        "integer_input_v2_R":valuation(E_DENOMINATOR,2)==9 and E_NUMERATOR % 2==1
             and r0%2==1 and valuation(K,2)==3,
        "integer_input_odd_unit_R":ratio_unit8==5 and mod_unit(Fraction(K),2,8)==5,
        "integer_input_shift_unit":(9792//64)%8==1 and 9792%64==0 and 2**(12-6)%8==0,
        "scalar_real_margin":9793*10**4//4==24482500 and 71**4>24482500 and K>200,
    }


def effective_checks():
    terms = 20
    log_two = log_unit_bounds(Fraction(2), terms)

    def ln(n):
        return integer_log_bounds(n, terms, log_two)

    j = prod(GAMMA)
    e_j = prod(Fraction(p+1,p) for p in GAMMA)
    c = Fraction(74712001,10**6)*2**68*3**16*5**16*7**4*j*j*e_j
    p_s = 47*1019*2053
    anchor = 331**97
    small_e = prod(Fraction(p+1,p) for p in primes_up_to(1000) if p not in GAMMA)
    alpha = Fraction(1,3)-Fraction(5,36036)
    score = 2**21*(1-Fraction(4050,36036)*log_two[1])
    right = 1000*(54+Fraction(5,6)*810*log_two[1])
    return {
        "log_two_upper":log_two[1]<Fraction(7,10),
        "gamma_product":j==811898089212210,
        "height_coefficient_exact":c==9042188032639043494318205546775260455086410266967249768153088*10**14,
        "height_coefficient_binary_bounds":2**68<c<2**249,
        "height_elementary_log_bounds":ln(j)[1]<35 and ln(1600)[1]<8 and ln(K)[1]<400,
        "euler_small_primes":small_e<Fraction(21,10),
        "euler_large_prime_start":max(primes_up_to(1009))==1009 and 1009*ln(1009)[0]>6006,
        "weighted_height_log_margin":12*ln(96)[1]-12<43,
        "weighted_height_constant":49+ln(864)[1]+ln(7)[1]/2<57 and 5*456+5==2285,
        "scalar_height_absorption":p_s<2**27 and (1+ln(p_s)[1])**2<2**9
             and 2*(2**301+30)<anchor and 3*2**301+450<anchor,
        "anchor_and_aggregate_absorption":anchor>2**810 and 2*(360*anchor+2500)<anchor**2,
        "nonzero_Delta_compression":14**17*2**50<5**50
             and Fraction(1,3)+Fraction(1,36036)<Fraction(17,50)
             and Fraction(242*3*5,4)<1000 and ln(j)[1]+ln(14)[1]/6<54,
        "nonzero_Delta_endpoint":score>526500 and right<526500,
        "nonzero_Delta_monotonicity":alpha>Fraction(5,6*54),
        "nonzero_J_X_cutoff":Fraction(23,22)*ln(960*529*2**304)[1]<240 and ln(4)[1]<2,
        "lucas_linear_comparison":anchor>512 and ln(9)[0]>2,
    }


def retained_height_constants():
    terms = 20
    log_two = log_unit_bounds(Fraction(2), terms)

    def ln(n):
        return integer_log_bounds(n, terms, log_two)

    support_product = prod(BASE_PRIMES)
    level_factor = 2**68 * 3**16 * 5**16 * 7**4
    torsion_degree = 576 * prod(11**4 - 11**i for i in range(4))
    k = Fraction(9339, 1000)
    height_factor = 8*k + Fraction(1, 10**6)
    euler_factor = prod(Fraction(p+1, p) for p in BASE_PRIMES)
    log_support_lower, log_support_upper = ln(support_product)
    k0_upper = (ln(12)[1] + 3*ln(level_factor)[1])/2 + log_two[1] + Fraction(3, 2)
    power_margin = log2_bounds(height_factor*level_factor*support_product**2*euler_factor, terms)[1]
    power_margin += log2_bounds(log_support_upper, terms)[1]
    theta_upper = (ln(20)[1]-ln(19)[0])/ln(19)[0]
    return {
        "retained_height_support": support_product == 1857890364330,
        "retained_height_torsion_degree": [valuation(torsion_degree,p) for p in (2,3,5,7)] == [15,4,4,1],
        "retained_height_jacobian_absorption": 4 + k0_upper/log_support_lower < k,
        "retained_height_field_and_log_scale": log_support_lower > 28 and ln(2304)[1] < log_support_lower
            and log2_bounds(4*k*level_factor, terms)[1]*log_two[1] < 4*log_support_lower,
        "retained_height_small_losses": ln(14)[1] < 3 and 768 < 28*log_support_lower
            and 216 + 128/log_support_lower < Fraction(level_factor*support_product**2,10**6),
        "retained_height_cm_branch": 1708*support_product + 128
            < height_factor*level_factor*support_product**2*log_support_lower,
        "retained_height_power_and_euler_constants": power_margin < Fraction(7557,32)
            and theta_upper + 1/log_support_lower < Fraction(55,1024),
    }


def sample(x):
    s=2**20*x*x
    r=scalar_r(s)
    result=K*r/(r+Fraction(E_NUMERATOR,E_DENOMINATOR))
    ws=36000*s+34981
    ts=1/ws
    assert 2*E_DENOMINATOR*r==ws**3-3161163*ws-2163135238
    assert (ws-3161163*ts)*(result-K)+2163135238*K*ts**2==0
    assert K/2<result<K and rational_valuation(result,331)==43
    out={"X":str(x),"v331_R":rational_valuation(result,331)}
    if x.denominator==1:
        out.update({"v2_R":rational_valuation(result,2),"odd_unit_R_mod_8":mod_unit(result,2,8),
                    "odd_unit_R_plus_9792_mod_8":mod_unit(result+9792,2,8)})
        assert (out["v2_R"],out["odd_unit_R_mod_8"],out["odd_unit_R_plus_9792_mod_8"])==(12,1,1)
    return out


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--x",type=Fraction,action="append",default=[],help="exact rational input for optional scalar checks")
    args=parser.parse_args()
    checks=scalar_checks() | effective_checks() | retained_height_constants()
    passed=all(checks.values())
    result={"status":"arithmetic-margins-certified" if passed else "rejected","checks":checks,
            "samples":[sample(x) for x in args.x],"scope":"finite arithmetic and exact analytic comparison constants"}
    print(json.dumps(result,indent=2,sort_keys=True))
    return 0 if passed else 1


if __name__=="__main__":
    raise SystemExit(main())
