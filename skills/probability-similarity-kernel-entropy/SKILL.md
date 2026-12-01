---
name: probability-similarity-kernel-entropy
description: Certify the entropy loss of a finite positive probability law under a deterministic coarse-graining with a transported similarity kernel.
---

# Finite similarity-kernel coarse-graining

Use this skill for a finite positive probability law, a symmetric rational
similarity matrix, and a deterministic representation map.  The script forms
the law-dependent induced output kernel by taking a maximum across each pair
of nonempty fibres.  It then verifies the pointwise typicality comparison and
returns an exact rational logarithm certificate for the resulting entropy
inequality.

All state masses must be positive rational numbers and sum to one.  The
similarity matrix must be symmetric, have diagonal one, and have entries in
the unit interval.  The map may merge states.  Output labels with no input
preimage are not part of this finite interface.

Run [the finite certificate](references/finite-deterministic-coarse-graining.md)
when the task calls for a deterministic finite representation change.  It
computes the similarity-sensitive entropy
\[
 H_K(p)=-\sum_x p_x\log\!\left(\sum_{x'}K(x,x')p_{x'}\right).
\]
The result applies to this similarity entropy with the induced output kernel.
It does not establish a Shannon-entropy data-processing statement, a
conditional-information inequality, or a result for an arbitrary channel.
