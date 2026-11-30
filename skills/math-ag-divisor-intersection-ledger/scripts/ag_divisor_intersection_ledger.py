#!/usr/bin/env python3
"""Exact finite ledger checks for supplied algebraic-geometric divisor data.

This checks rational coefficient tables and stated finite pairings.  It does
not construct resolutions, maps, divisors, sections, or intersection products.
"""
from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path


class InputError(ValueError):
    pass


def rat(value):
    if isinstance(value, bool) or isinstance(value, float):
        raise InputError("all scalar values must be exact integers or rational strings, never bool/float")
    try:
        return Fraction(value)
    except (TypeError, ValueError, ZeroDivisionError) as exc:
        raise InputError(f"invalid exact rational {value!r}") from exc


def show(value):
    if isinstance(value, Fraction):
        return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"
    if isinstance(value, dict):
        return {key: show(item) for key, item in value.items()}
    if isinstance(value, list):
        return [show(item) for item in value]
    return value


def divisor(value, label):
    if not isinstance(value, dict):
        raise InputError(f"{label} must be an object mapping prime ids to exact coefficients")
    result = {}
    for prime, coeff in value.items():
        if not isinstance(prime, str) or not prime:
            raise InputError(f"{label} has a non-string or empty prime id")
        parsed = rat(coeff)
        if parsed:
            result[prime] = parsed
    return result


def require_attestations(task, names):
    flags = task.get("attestations")
    if not isinstance(flags, dict):
        raise InputError("attestations must be an object")
    missing = [name for name in names if flags.get(name) is not True]
    if missing:
        raise InputError("missing caller-supplied geometric attestations: " + ", ".join(missing))


def result(kind, valid, checks, conclusion=None):
    answer = {"kind": kind, "valid": valid, "checks": checks}
    if conclusion is not None:
        answer["conditional_conclusion"] = conclusion
    return answer


def intersection_zero_sum(task):
    kind = "intersection_zero_sum"
    require_attestations(task, ["effective_nef_cartier_divisor", "ample_cartier_divisor",
                                "complete_prime_component_list"])
    components = task.get("components")
    if not isinstance(components, list) or not components:
        raise InputError("components must be a nonempty list")
    seen, total, degrees, errors = set(), Fraction(0), {}, []
    for item in components:
        ident = item.get("id")
        if not isinstance(ident, str) or not ident or ident in seen:
            raise InputError("component ids must be unique nonempty strings")
        seen.add(ident)
        multiplicity = rat(item.get("multiplicity"))
        degree = rat(item.get("degree"))
        if multiplicity <= 0 or multiplicity.denominator != 1:
            errors.append(f"{ident}: multiplicity must be a positive integer")
        if degree < 0:
            errors.append(f"{ident}: supplied nef intersection degree is negative")
        total += multiplicity * degree
        degrees[ident] = degree
    if total != 0:
        errors.append(f"weighted component sum is {show(total)}, not 0")
    if not errors:
        return result(kind, True, {"weighted_sum": total, "component_degrees": degrees},
                      "All listed component degrees are 0. Under the supplied effective-nef/ample "
                      "geometric contract, this is the componentwise consequence of N^2.H=0.")
    return result(kind, False, {"weighted_sum": total, "component_degrees": degrees, "errors": errors})


def common_resolution_forms(task):
    kind = "common_resolution_forms"
    require_attestations(task, ["common_smooth_resolution", "proper_normal_integral_resolution",
                                "forms_trivialize_stated_boundaries"])
    degree = task.get("degree")
    if isinstance(degree, bool) or not isinstance(degree, int) or degree <= 0:
        raise InputError("degree must be a positive integer")
    x = divisor(task.get("pulled_back_divisor_theta_x"), "pulled_back_divisor_theta_x")
    y = divisor(task.get("pulled_back_divisor_theta_y"), "pulled_back_divisor_theta_y")
    difference = {prime: y.get(prime, Fraction(0)) - x.get(prime, Fraction(0))
                  for prime in sorted(set(x) | set(y))}
    difference = {prime: coeff for prime, coeff in difference.items() if coeff}
    if difference:
        return result(kind, False, {"ratio_divisor": difference},
                      None)
    return result(kind, True, {"ratio_divisor": {}},
                  "The quotient of the two supplied pulled-back forms has zero divisor.  Under the "
                  "attested proper normal integral-resolution hypotheses it is a nonzero scalar; with "
                  "the stated boundary trivializations this passes the B-birational form criterion.")


def vertical_divisor(task):
    kind = "vertical_divisor"
    require_attestations(task, ["contraction_of_normal_projective_varieties", "normal_projective_generic_fibre",
                                "complete_prime_divisor_support"])
    components = task.get("components")
    if not isinstance(components, list):
        raise InputError("components must be a list")
    horizontal = {}
    all_coefficients = {}
    seen = set()
    for item in components:
        ident, location = item.get("id"), item.get("location")
        if not isinstance(ident, str) or not ident or ident in seen:
            raise InputError("component ids must be unique nonempty strings")
        if location not in ("horizontal", "vertical"):
            raise InputError("location must be horizontal or vertical")
        seen.add(ident)
        coeff = rat(item.get("coefficient"))
        all_coefficients[ident] = coeff
        if location == "horizontal" and coeff:
            horizontal[ident] = coeff
    if horizontal:
        return result(kind, False, {"horizontal_coefficients": horizontal,
                                    "all_coefficients": all_coefficients})
    return result(kind, True, {"horizontal_coefficients": {}, "all_coefficients": all_coefficients},
                  "The supplied divisor has no horizontal component.  For the caller-supplied rational "
                  "function, the stated normal-projective generic-fibre lemma therefore identifies it with "
                  "an element of the base function field.")


def same_degree_principal_descent(task):
    kind = "same_degree_principal_descent"
    require_attestations(task, ["geometrically_integral_normal_projective", "characteristic_zero",
                                "integral_weil_divisor", "base_change_indexing_verified"])
    geometric = divisor(task.get("base_changed_divisor"), "base_changed_divisor")
    principal = divisor(task.get("principal_witness_divisor"), "principal_witness_divisor")
    difference = {prime: geometric.get(prime, Fraction(0)) - principal.get(prime, Fraction(0))
                  for prime in sorted(set(geometric) | set(principal))}
    difference = {prime: coeff for prime, coeff in difference.items() if coeff}
    if difference:
        return result(kind, False, {"base_change_minus_principal_witness": difference})
    return result(kind, True, {"base_change_minus_principal_witness": {}},
                  "The supplied base-changed integral divisor equals a principal witness.  Under the "
                  "attested characteristic-zero geometric hypotheses, same-degree principal descent applies "
                  "to the original divisor.")


def mixed_intersection_table(task):
    kind = "mixed_intersection_table"
    require_attestations(task, ["smooth_projective_source", "birational_map_to_normal_projective_target",
                                "globally_generated_cartier_D", "very_ample_cartier_A",
                                "exceptional_divisors_complete", "base_pairing_established_geometrically"])
    d, k, y = task.get("dimension"), task.get("image_dimension"), task.get("base_dimension")
    if any(isinstance(x, bool) or not isinstance(x, int) for x in (d, k, y)) or not (0 <= k < y <= d):
        raise InputError("require integer dimensions 0 <= image_dimension < base_dimension <= dimension")
    exceptional = divisor(task.get("exceptional_pairings"), "exceptional_pairings")
    nonzero_exceptional = {name: value for name, value in exceptional.items() if value}
    semiample = rat(task.get("semiample_pairing"))
    base = rat(task.get("base_pairing"))
    errors = []
    if nonzero_exceptional:
        errors.append("some supplied exceptional pairings are nonzero")
    if semiample != 0:
        errors.append("the supplied q^*D pairing is nonzero")
    if base <= 0:
        errors.append("the supplied h^*H pairing is not strictly positive")
    checks = {"exceptional_pairings": exceptional, "semiample_pairing": semiample, "base_pairing": base}
    if errors:
        checks["errors"] = errors
        return result(kind, False, checks)
    return result(kind, True, checks,
                  "The supplied finite pairing ledger has the vanishing/positivity pattern of the mixed "
                  "intersection test.  It may be used only together with the attested geometric construction "
                  "of C=(q^*D)^k(q^*A)^(d-k-1).")


def integral_divisor(value, label):
    """Parse a finite integral divisor table, retaining only nonzero entries."""
    parsed = divisor(value, label)
    nonintegral = {prime: coeff for prime, coeff in parsed.items() if coeff.denominator != 1}
    if nonintegral:
        raise InputError(f"{label} has non-integral coefficients: {show(nonintegral)}")
    return parsed


def coefficient_at(table, prime):
    return table.get(prime, Fraction(0))


def rounded_section_multiplier(task):
    """Replay the coefficient calculation behind s^(k-1) u in rounded systems."""
    kind = "rounded_section_multiplier"
    require_attestations(task, ["normal_projective_contraction",
                                "q_linear_pullback_to_ample_base",
                                "listed_prime_support_is_complete",
                                "sections_are_nonzero_rational_sections"])
    m, k = task.get("degree"), task.get("multiple")
    if any(isinstance(x, bool) or not isinstance(x, int) or x <= 0 for x in (m, k)):
        raise InputError("degree and multiple must be positive integers")
    d = divisor(task.get("rational_divisor"), "rational_divisor")
    s = integral_divisor(task.get("fixed_section_divisor"), "fixed_section_divisor")
    u = integral_divisor(task.get("input_section_divisor"), "input_section_divisor")
    primes = sorted(set(d) | set(s) | set(u))
    floor_m = {prime: (m * coefficient_at(d, prime)).numerator //
                        (m * coefficient_at(d, prime)).denominator for prime in primes}
    floor_km = {prime: (k * m * coefficient_at(d, prime)).numerator //
                         (k * m * coefficient_at(d, prime)).denominator for prime in primes}
    # The first pole inequality is required for both s and u; the conclusion is
    # the explicit inequality for s^(k-1)u.  Coefficients are all integral here.
    s_margin = {prime: coefficient_at(s, prime) + floor_m[prime] for prime in primes}
    u_margin = {prime: coefficient_at(u, prime) + floor_m[prime] for prime in primes}
    product_margin = {prime: (k - 1) * coefficient_at(s, prime) +
                              coefficient_at(u, prime) + floor_km[prime]
                      for prime in primes}
    gap = {prime: Fraction(floor_km[prime] - k * floor_m[prime]) for prime in primes}
    errors = []
    if any(value < 0 for value in s_margin.values()):
        errors.append("fixed_section_divisor does not satisfy div(s)+floor(mD)>=0")
    if any(value < 0 for value in u_margin.values()):
        errors.append("input_section_divisor does not satisfy div(u)+floor(mD)>=0")
    if any(value < 0 for value in product_margin.values()):
        errors.append("the supplied product fails div(s^(k-1)u)+floor(kmD)>=0")
    checks = {"floor_mD": floor_m, "floor_kmD": floor_km,
              "floor_scaling_gap": gap, "fixed_section_margin": s_margin,
              "input_section_margin": u_margin, "product_margin": product_margin}
    if errors:
        checks["errors"] = errors
        return result(kind, False, checks)
    return result(kind, True, checks,
                  "The supplied sections obey the rounded pole inequalities, and s^(k-1)u is a "
                  "section in degree km.  This is one explicit finite replay of the multiplication "
                  "step; it neither constructs the section spaces nor proves their ratio-field claim.")


def snc_monomial_retraction(task):
    """Check the finite dot products in the SNC monomial-order replacement."""
    kind = "snc_monomial_retraction"
    require_attestations(task, ["log_resolution_with_snc_support",
                                "divisor_orders_are_on_the_stated_snc_model",
                                "valuation_weights_are_from_the_stated_center"])
    weights = divisor(task.get("weights"), "weights")
    if not weights or any(value < 0 for value in weights.values()) or not any(weights.values()):
        raise InputError("weights must be a nonzero finite list of nonnegative exact rationals")
    discrepancies = divisor(task.get("prime_log_discrepancies"), "prime_log_discrepancies")
    if set(weights) != set(discrepancies):
        raise InputError("weights and prime_log_discrepancies must have exactly the same prime ids")
    rows = task.get("divisors")
    if not isinstance(rows, list) or not rows:
        raise InputError("divisors must be a nonempty list")
    checked_rows, errors, seen = [], [], set()
    for row in rows:
        if not isinstance(row, dict):
            raise InputError("each divisor row must be an object")
        ident = row.get("id")
        if not isinstance(ident, str) or not ident or ident in seen:
            raise InputError("divisor ids must be unique nonempty strings")
        seen.add(ident)
        orders = divisor(row.get("snc_orders"), f"snc_orders for {ident}")
        if set(orders) != set(weights):
            raise InputError(f"snc_orders for {ident} must have exactly the weight prime ids")
        if any(value < 0 for value in orders.values()):
            errors.append(f"{ident}: effective-divisor SNC orders include a negative coefficient")
        expected = sum(weights[prime] * orders[prime] for prime in weights)
        supplied = rat(row.get("supplied_valuation_order"))
        checked_rows.append({"id": ident, "weighted_snc_order": expected,
                             "supplied_valuation_order": supplied})
        if supplied != expected:
            errors.append(f"{ident}: supplied valuation order is not the SNC weighted sum")
    lower = sum(weights[prime] * discrepancies[prime] for prime in weights)
    supplied_discrepancy = rat(task.get("supplied_valuation_discrepancy"))
    if supplied_discrepancy < lower:
        errors.append("supplied valuation discrepancy is below the SNC weighted lower bound")
    checks = {"weighted_orders": checked_rows, "weighted_discrepancy_lower_bound": lower,
              "supplied_valuation_discrepancy": supplied_discrepancy}
    if errors:
        checks["errors"] = errors
        return result(kind, False, checks)
    return result(kind, True, checks,
                  "The supplied order table equals its SNC weighted monomial retraction, and the "
                  "supplied discrepancy meets the stated weighted lower bound.  No log resolution, "
                  "centre, or valuation is constructed or certified.")


def mmp_scaling_exceptional_ledger(task):
    """Replay F_i(t;u)=sum_{j<i}(1-t/lambda_j) Delta_j(u)."""
    kind = "mmp_scaling_exceptional_ledger"
    require_attestations(task, ["mmp_scaling_data_on_common_function_field",
                                "canonical_pullback_differences_identified",
                                "listed_scaling_steps_complete"])
    previous = task.get("previous_scaling_values")
    deltas = task.get("discrepancy_increments")
    if not isinstance(previous, list) or not isinstance(deltas, list) or not previous:
        raise InputError("previous_scaling_values and discrepancy_increments must be nonempty lists")
    if len(previous) != len(deltas):
        raise InputError("previous_scaling_values and discrepancy_increments must have equal length")
    lambdas = [rat(value) for value in previous]
    increments = [rat(value) for value in deltas]
    current, t = rat(task.get("current_scaling_value")), rat(task.get("t"))
    if current <= 0 or t <= 0 or t > current:
        raise InputError("require 0 < t <= current_scaling_value")
    errors = []
    if any(value <= 0 for value in lambdas):
        errors.append("all previous scaling values must be positive")
    if any(lambdas[index] < lambdas[index + 1] for index in range(len(lambdas) - 1)):
        errors.append("previous scaling values are not nonincreasing")
    if lambdas[-1] < current:
        errors.append("the last previous scaling value is smaller than current_scaling_value")
    if any(value < 0 for value in increments):
        errors.append("discrepancy increments must be nonnegative")
    terms = [(1 - t / lam) * delta for lam, delta in zip(lambdas, increments)]
    expected = sum(terms, Fraction(0))
    supplied = rat(task.get("supplied_exceptional_value"))
    if supplied != expected:
        errors.append("supplied exceptional value does not equal the scaling sum")
    checks = {"term_values": terms, "computed_exceptional_value": expected,
              "supplied_exceptional_value": supplied}
    if errors:
        checks["errors"] = errors
        return result(kind, False, checks)
    return result(kind, True, checks,
                  "The stated finite discrepancy increments give the displayed effective exceptional "
                  "value at (t,u).  This is not an MMP, a klt check, a semiampleness check, or a "
                  "termination argument.")


CHECKERS = {
    "intersection_zero_sum": intersection_zero_sum,
    "common_resolution_forms": common_resolution_forms,
    "vertical_divisor": vertical_divisor,
    "same_degree_principal_descent": same_degree_principal_descent,
    "mixed_intersection_table": mixed_intersection_table,
    "rounded_section_multiplier": rounded_section_multiplier,
    "snc_monomial_retraction": snc_monomial_retraction,
    "mmp_scaling_exceptional_ledger": mmp_scaling_exceptional_ledger,
}


def check(document):
    tasks = document.get("tasks") if isinstance(document, dict) else None
    if not isinstance(tasks, list) or not tasks:
        return {"valid": False, "errors": ["input must be an object with a nonempty tasks list"]}
    results = []
    for index, task in enumerate(tasks):
        if not isinstance(task, dict):
            results.append({"index": index, "valid": False, "errors": ["task must be an object"]})
            continue
        kind = task.get("kind")
        try:
            if kind not in CHECKERS:
                raise InputError(f"unknown task kind {kind!r}")
            item = CHECKERS[kind](task)
        except (InputError, KeyError) as exc:
            item = {"kind": kind, "valid": False, "errors": [str(exc)]}
        item["index"] = index
        results.append(item)
    return show({"valid": all(item["valid"] for item in results), "results": results,
                 "scope": "Exact finite-table audit only; every geometric attestation remains caller-supplied."})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="JSON ledger")
    parser.add_argument("-o", "--output", type=Path, help="result JSON path (default stdout)")
    args = parser.parse_args()
    try:
        document = json.loads(args.input.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise SystemExit(f"cannot read JSON: {exc}")
    answer = check(document)
    text = json.dumps(answer, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.write_text(text, encoding="utf-8")
    else:
        sys.stdout.write(text)
    raise SystemExit(0 if answer["valid"] else 1)


if __name__ == "__main__":
    main()
