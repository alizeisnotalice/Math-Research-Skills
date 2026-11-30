# Exact finite path-cost certificate

**Status:** source-pinned operational interface; the exact equality below is limited to the supplied finite-height tree.

**Pinned original:** *Midpoint convexity from bounded tree potentials and path costs*, local
`manuscript.pdf`, SHA-256
`965c8f078bcaef0396003b94e27549eb15318b32ec27b7f467f26746af6c3f2c`.
The physical PDF pp. 14–15, Proposition 5.1, define on `T_n`

`L_n(x)=inf_{x=h+B_n mu} (||h||_2+||mu||_1)`

and its dual `p_n(f)=max(||f||_2, sup_s |sum_{r<=s} f_r|)`, and prove the exact duality.  The same
original’s physical pp. 4–6, Lemma 2.2 and its specialization, give its separate paired inward-test
midpoint bound under one of four stated potential norming sets; pp. 14–15 do **not** make that
finite linear-cost equality a general midpoint theorem.

Use `finite_tree_midpoint_certificates_wave16.py --input ...path-cost.json` only with all of:

- an explicitly finite, prefix-consistent rooted tree and its root paths;
- rational coordinates `x,h,f`, rational path coefficients `mu`, and a rational `h_norm` whose square
  exactly equals the coordinate sum of squares;
- the exact primal identity `x=h+B_n mu`, the claimed cost, and a dual test with `p_n(f)<=1` that
  attains that cost.

The script checks this primal--dual certificate, so Proposition 5.1 yields the claimed `L_n(x)` for
that finite input.  It neither finds an optimizer nor establishes the paper's infinite tree, reflexive
outer sum, bounded potential, or midpoint-modulus hypotheses.
