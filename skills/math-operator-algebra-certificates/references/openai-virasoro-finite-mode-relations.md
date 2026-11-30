# Finite Virasoro loop-mode relations

The two sources use the same paired loop-space building block.  On a state space with perfect even pairing, let
\(\mu^*=-\mu\), \(R^*=R\), and \([\mu,R]=R\).  They define
\[
 \ell_0=z\partial_z+\tfrac12+\mu+Rz,\qquad
 \ell_k=\ell_0(z\ell_0)^k\quad(k\geq1).
\]
For declared finite Laurent vectors, `scripts/check_virasoro_mode_relations.py` checks those three structural identities and exact finite actions of these modes.  For every selected pair with `a+b` in the declared mode list, it checks on every basis vector that
\([\ell_a,\ell_b]=(b-a)\ell_{a+b}\).

The checker accepts only finite-dimensional, purely even rational-coordinate models with a symmetric nondegenerate pairing.  This is a finite operator-building block, useful before a coefficientwise quadratic quantization or a change-of-frame calculation.  It does not replace the source pairing conventions, perform normal-ordered quantization, construct a descendant potential, or prove any Virasoro constraint.

**Sources checked from local bytes.**

- OpenAI, *Virasoro Constraints for Projective Complete Intersections*, physical pp. 5--6, Section 2.2 and Proposition 2.1.  The local PDF has SHA-256 `01a2df978a0bfae2ae243765734233ef1d98f825a2f0e26736b01c993c0544ca` and 48 physical pages.  [Pinned PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Virasoro-Constraints-for-Projective-Complete-Intersections-September-24-2026/article.pdf).
- OpenAI, *Virasoro Constraints under Projectivization*, physical pp. 5--7, Sections 2.2--2.4 and Lemmas 2.2--2.3.  The local PDF has SHA-256 `573917aea43c708a8cbef22a209158e5d6ea0e9d71f7786967608483be4709e6` and 41 physical pages.  [Pinned PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Virasoro-Constraints-under-Projectivization-October-5-2026/virasoro-constraints-under-projectivization.pdf).
