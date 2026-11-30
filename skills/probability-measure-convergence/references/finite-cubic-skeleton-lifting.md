# Finite cubic-skeleton lifting certificate

OpenAI, *Canonical conformal limits of subcritical FK planar maps*, SHA-256
`e7dab39caf7781761af083b5845f2ab7c6b8906eb127e098ed1b3a5a7143c320`,
physical PDF p. 17, Lemma 4.6.

The source turns three lifted stubs at each vertex of a finite simple cubic
reference graph into a finite branch set. It removes unused branches, retains
the minimal tree joining the three attachments, and combines the retained
trees with pairwise separated connecting walks to obtain a subdivision of the
reference graph. Cubicity is used at the pruning step.

`check_cubic_skeleton_lift.py` verifies that finite combinatorial conclusion
when the branch trees, their three distinct ports, and the connector paths are
already supplied. It prunes non-port leaves exactly and checks disjoint
connector interiors and the degree-three junction graph.

~~~sh
python3 -B scripts/check_cubic_skeleton_lift.py examples/cubic-skeleton-lift-positive.json
python3 -B scripts/check_cubic_skeleton_lift.py examples/cubic-skeleton-lift-rejected.json
~~~

The checker does not supply contour convergence, local joining, projection
control, sphere embedding, Whitney facial correspondence, disk extensions,
measurability, or conformal/FK scaling convergence. The distinct-port input
is a strict finite subcase of the source's pruning argument.

## Fixed source

- Physical PDF p. 17. Lemma 4.6, especially the branch-set pruning and the
  concluding subdivision assertion. [Fixed paper PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Canonical-conformal-limits-of-subcritical-FK-planar-maps-September-24-2026/main.pdf)
