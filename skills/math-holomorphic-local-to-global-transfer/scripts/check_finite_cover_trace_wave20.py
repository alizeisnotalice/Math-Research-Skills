#!/usr/bin/env python3
"""Check the finite local-degree identity Tr(constant q)=deg(pi)q exactly."""
import json
import sys
from fractions import Fraction as Q
from pathlib import Path


def integer(value, label):
    parsed = Q(str(value))
    if parsed.denominator != 1 or parsed <= 0:
        raise ValueError(f'{label} must be a positive integer')
    return int(parsed)


def main(path):
    data = json.loads(Path(path).read_text())
    degree = integer(data['degree'], 'degree')
    fibres = data['fibres']
    if not isinstance(fibres, list) or not fibres:
        raise ValueError('need a nonempty fibres list')
    constants = [Q(str(value)) for value in data.get('test_constants', ['0', '1', '-3/7'])]
    if not constants:
        raise ValueError('need at least one test constant')
    for index, fibre in enumerate(fibres, 1):
        weights = [integer(weight, f'fibres[{index}].weights') for weight in fibre['weights']]
        if sum(weights) != degree:
            raise ValueError(
                f'fiber {index} has local-degree sum {sum(weights)}, expected {degree}'
            )
        for constant in constants:
            trace = sum(Q(weight) * constant for weight in weights)
            if trace != degree * constant:
                raise AssertionError('unreachable trace identity failure')
    print(
        'verified: every listed fibre has local-degree sum equal to deg(pi); '
        'Tr(constant q)=deg(pi)*q for the exact test constants'
    )


try:
    raise SystemExit(main(sys.argv[1]))
except (IndexError, KeyError, TypeError, ValueError, ZeroDivisionError, json.JSONDecodeError) as error:
    print('rejected: ' + str(error), file=sys.stderr)
    raise SystemExit(2)
