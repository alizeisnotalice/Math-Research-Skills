# Exact capture radius of a specified atomic set

Use this certificate to decide whether **one center and one open Euclidean ball**
can capture all the listed atoms while their combined mass alone beats the
normalized threshold. With dimension $d$, total mass $m$ and input level
$\tau$, the tested condition is $m>\tau r^d$. For the usual centered
Hardy–Littlewood maximal operator with ball volume $\omega_d r^d$, use
$\tau=\omega_d\alpha$.

## Minimum radius and replayable witness

Write $s$ for the minimum squared radius of a **closed** enclosing ball.
The certificate supplies its center $c$, distances of every source to $c$,
and at most $d+1$ affinely independent boundary atoms with positive
barycentric weights $w_i$ summing to one. For every proposed center $x$,
the weighted average of the corresponding squared distances is
$s+\|x-c\|^2$. Thus its largest distance squared is at least $s$.
The explicit center attains $s$ for the closed ball.

The minimum center lies in the convex hull of its active boundary atoms.
Otherwise separation gives a direction that strictly reduces all active
squared distances, while all other distances remain below the previous
maximum for sufficiently small steps. A minimal convex combination has
affinely independent support of size at most $d+1$. Solving the rational
Gram system for each candidate simplex yields its circumcenter in its
affine span. Supply `support_indices` to check a known witness directly.
Without it, the checker searches supports by cardinality, with worst-case
count $\sum_{k=1}^{d+1}\binom{n}{k}$ for $n$ distinct positions.

An open ball capturing all the points needs $r^2>s$. A strict-above-level
capture therefore exists exactly when $\tau^2s^d<m^2$. If it exists,
the program supplies a rational witness for $r^2>s$ with strict slack.
An equality result certifies that the specified atoms alone cannot provide
a strict witness. Partial subsets and supersets have their own masses and
radii, so they require separate checks.

## Worked comparison

Run from the skill directory.

```sh
python3 -B scripts/certify_atomic_capture_radius.py --input examples/atomic-capture-radius-triangle-equality.json
python3 -B scripts/certify_atomic_capture_radius.py --input examples/atomic-capture-radius-triangle-strict.json
```

The atoms at $(0,0),(4,0),(2,3)$ have total mass one, diameter four and
minimum squared enclosing radius $169/36$. At $\tau=36/169$ the
diameter test alone leaves slack, while the exact radius makes the
strict comparison fail. At $\tau=1/5$ all three atoms give a strict
witness.

The minimum-enclosing-ball setting is covered by [Welzl's published chapter](https://doi.org/10.1007/BFb0038202). The checker uses the displayed exact support argument and deterministic enumeration.
