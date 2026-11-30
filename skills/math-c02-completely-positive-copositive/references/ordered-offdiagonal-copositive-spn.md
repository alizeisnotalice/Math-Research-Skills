# Ordered off-diagonal copositive matrices

Source: G. Blekherman, S. S. Dey, A. Dunbar, and B. Kocuk, *Copositive
Matrices with Ordered Off-Diagonal Entries*, arXiv:2605.15970v1, Theorem 3.5
and Lemma 3.6 (physical pp. 5--6; 17-page local PDF, SHA-256
`05990838c18871a47d433307d452dcc18e9c528011a686a602b1f3e30c08218e`).
The arXiv record was checked as v1, submitted 15 May 2026; no journal edition
is asserted here.  This is a preprint source statement.

## Narrow rule

For a symmetric rational matrix in the displayed indexing, first check
\(a_{ij}\leq a_{k\ell}\) for every off-diagonal pair with \(i\leq k\) and
\(j\leq\ell\).  This is exactly the source class \(M_n\); it is not merely a
sorting of the multiset of off-diagonal entries.  The exact finite guard is
implemented by `../scripts/check_ordered_offdiagonal.py`.

Only after copositivity has been independently established may the source's
induction be used: then `A in M_n` implies `A in SPN_n`.  The induction deletes
a nonnegative off-diagonal row or takes a positive-pivot Schur complement at
the strictly negative first row, and invokes the low-dimensional identity
`COP_4 = SPN_4`.  The script neither decides copositivity nor constructs the
SPN decomposition.

This is a classification implication, not a copositivity test and not a
rational SPN-decomposition algorithm.  Preserve the ordering permutation,
the exact matrix convention, and the caller's copositivity certificate.
