# Finite primary gluing interface

For (Q=(\mathbb Z/q\mathbb Z)^r), factor

\[
q=\prod_p p^{e_p},\qquad
Q\cong\bigoplus_{p\mid q}(\mathbb Z/p^{e_p}\mathbb Z)^r.
\]

Given explicitly generated submodules (B_p) of every primary component, the
finite gluing datum is the inverse image

\[
H=\{x\in Q:x\bmod p^{e_p}\in B_p\text{ for every }p\mid q\}.
\]

The checker [check_primary_gluing.py](../scripts/check_primary_gluing.py)
exhausts the supplied finite quotient, verifies the CRT primary map, and
reports |H| and the index of its preimage in \(\mathbb Z^r\).  It has an
explicit state cap, so a certificate that is too large is rejected rather than
being silently sampled.

This is only the finite-quotient layer in the main L21 contract.  In
particular it does **not** establish that a supplied local lattice has the form
\(\xi_pt_pO_p\), that (t_p) is a unit coset, that (RL=I), or that a global
adelic approximation exists.

The distinction matters for the staged source *Ambiently homeomorphic isolated
hypersurfaces of multiplicities two and three*, SHA-256
`ce7e450c32aa20ca778333f1b7fc2ec0df51041f8fc6dd78e4d48d1f5de1b73d`.
Physical pp. 20--21 use given local isometries, determinant-one conditions on
eigenspaces, and a strong-approximation hypothesis to turn an adelic coset into
an integral isometry.  A finite CRT certificate is not a replacement for those
hypotheses and certifies neither Proposition 5.4 nor the paper's later
topological conclusion.  This records the source's method boundary without an
independent proof audit.
