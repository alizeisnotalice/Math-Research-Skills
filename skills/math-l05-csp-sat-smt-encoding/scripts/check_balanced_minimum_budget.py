#!/usr/bin/env python3
"""Check the finite balanced-tree minimum comparison with rational budgets."""

import argparse
from fractions import Fraction
from functools import cache
import json
from pathlib import Path


def positive_int(raw, field):
    if type(raw) is not int or raw < 1:
        raise ValueError(f"{field} must be a positive integer")
    return raw


def rational(raw):
    if type(raw) not in (int, str):
        raise ValueError("values and A must be integers or rational strings")
    return Fraction(raw)


@cache
def power_interval(base, exponent):
    numerator = exponent.numerator
    denominator = exponent.denominator
    target = base**numerator
    if denominator == 1:
        return target,target
    ceiling =(numerator+denominator-1)//denominator
    lower = min(base,Fraction(1))**ceiling
    upper = max(base,Fraction(1))**ceiling
    for _ in range(40):
        middle = (lower+upper)/2
        power = middle**denominator
        if power == target:
            return middle,middle
        if power < target:
            lower = middle
        else:
            upper = middle
    return lower,upper


def check(payload):
    if not isinstance(payload, dict):
        raise ValueError("input must be a JSON object")
    s = positive_int(payload.get("base_size"), "base_size")
    n = positive_int(payload.get("target_size"), "target_size")
    beta = rational(payload.get("beta"))
    constant = rational(payload.get("A"))
    if s < 2 or n < s*s or constant < 0 or beta <= 0:
        raise ValueError("require s>=2, n>=s^2, A>=0 and beta>0")
    q,t = divmod(n,s)
    values = payload.get("values")
    if values is not None and not isinstance(values, dict):
        raise ValueError("values must be an object keyed by positive sizes")

    def observed(size):
        if str(size) not in values:
            raise ValueError(f"missing observed value at size {size}")
        return rational(values[str(size)])

    def loss_at(size):
        if not constant:
            return Fraction(0),Fraction(0)
        return tuple(constant*x for x in power_interval(Fraction(1,size),beta))

    def within_loss(deficit,size):
        if deficit <= 0:
            return True
        return (constant > 0
                and (deficit/constant)**beta.denominator <= Fraction(1,size)**beta.numerator)

    @cache
    def max_loss(count, extra):
        if count == 1:
            return Fraction(0),Fraction(0)
        left = count//2
        right = count-left
        left_extra = min(left,extra)
        right_extra = extra-left_extra
        a = s*left+left_extra
        b = s*right+right_extra
        if max(a,b) > 3*min(a,b):
            raise ArithmeticError("balanced split failed the ratio bound")
        child_size = min(a,b)
        if values is not None and not within_loss(min(observed(a),observed(b))-observed(a+b),child_size):
            raise ValueError(f"child comparison fails at {a+b} with children {a}, {b}")
        left_loss = max_loss(left,left_extra)
        right_loss = max_loss(right,right_extra)
        lower,upper = loss_at(child_size)
        return lower+max(left_loss[0],right_loss[0]), upper+max(left_loss[1],right_loss[1])

    if values is not None and t and not within_loss(observed(s)-observed(s+1),s):
        raise ValueError(f"neighbor comparison fails at {s+1}")
    path_lower,path_upper = max_loss(q,t)
    neighbor_upper = loss_at(s)[1]
    _, factor_upper = power_interval(Fraction(3,2),beta)
    _, decay_upper = power_interval(Fraction(2,3),beta)
    # Concavity gives 1-(2/3)^beta >= min(beta,1)/3.
    decay_upper = min(decay_upper,1-min(beta,1)/3)
    geometric_path_bound = neighbor_upper*factor_upper/(1-decay_upper)
    if path_lower > geometric_path_bound:
        raise ArithmeticError("exact tree exceeds the geometric path bound")
    result = {"target_size":n, "base_size":s, "blocks_of_s":q-t, "blocks_of_s_plus_one":t,
              "subtree_types_checked":max_loss.cache_info().currsize,
              "maximum_path_loss_interval":[str(path_lower),str(path_upper)],
              "universal_comparison_loss_bound":str(neighbor_upper+geometric_path_bound),
              "observed_comparisons_checked":values is not None}
    if path_lower == path_upper:
        result["exact_maximum_path_loss"] = str(path_upper)
    if values is not None:
        minimum_leaf = min(observed(s),observed(s+1)) if t else observed(s)
        lower = minimum_leaf-path_upper
        if observed(n) < lower:
            raise ArithmeticError("observed root violates the checked finite tree bound")
        result.update(observed_target_value=str(observed(n)), finite_lower_bound=str(lower))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fixture",type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(check(json.loads(args.fixture.read_text())),sort_keys=True))
    except (OSError, ValueError, ZeroDivisionError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
