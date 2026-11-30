#!/usr/bin/env python3
"""Exact eligibility gate for the local sign quotient chart used in wave6 p.12."""
import json
import sys
from pathlib import Path


def main(path):
    data = json.loads(Path(path).read_text())
    if data.get('characteristic_zero') is not True:
        raise ValueError('the source chart is over characteristic zero')
    if data.get('group_order') != 2:
        raise ValueError('need the order-two sign action')
    coordinates = data['coordinates']
    if not isinstance(coordinates, list) or not coordinates:
        raise ValueError('need a nonempty coordinates list')
    names = []
    negated = []
    for coordinate in coordinates:
        name = coordinate['name']
        action = coordinate['action']
        if not isinstance(name, str) or not name:
            raise ValueError('each coordinate needs a nonempty name')
        if name in names:
            raise ValueError(f'duplicate coordinate name {name}')
        if action not in {'fixed', 'negated'}:
            raise ValueError(f'coordinate {name} has unsupported action {action!r}')
        names.append(name)
        if action == 'negated':
            negated.append(name)
    if len(negated) != 1:
        raise ValueError('need exactly one negated chart coordinate')
    t = negated[0]
    fixed = [name for name in names if name != t]
    ring = ', '.join([f'{t}^2'] + fixed)
    print(
        f'verified: invariant chart ring is C[{ring}]; '
        f'the order-two sign quotient is an affine smooth chart under this exact action'
    )


try:
    raise SystemExit(main(sys.argv[1]))
except (IndexError, KeyError, TypeError, ValueError, json.JSONDecodeError) as error:
    print('rejected: ' + str(error), file=sys.stderr)
    raise SystemExit(2)
