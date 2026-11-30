# Convex-divisor section transfer

**Source and pin.** OpenAI, *Projective Hodge lines and ordinary Iitaka
subadditivity*, 2026-09-27, SHA-256
564a98c625b94ef479a6690bed65451fee18c47c69c23e5d9e1f4fd181deca9a;
physical pp. 25--26, especially the multiplication of a section from (7.6)
into sufficiently divisible degrees of
\(D\sim_{\mathbb Q}\lambda E_1+(1-\lambda)E_2\).  The pinned original is
[paper.pdf](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Projective-Hodge-lines-and-ordinary-Iitaka-subadditivity-September-27-2026/paper.pdf).

For an *already supplied* exact relation
\[
  D=\lambda E_1+(1-\lambda)E_2,\qquad 0<\lambda<1,
\]
choose \(n\) with \(n\lambda,n(1-\lambda)\in\mathbb Z\).  If a nonzero
rational section \(s\) obeys
\(\operatorname{div}(s)+n\lambda E_1\ge0\), and each listed \(u_i\) obeys
\(\operatorname{div}(u_i)+n(1-\lambda)E_2\ge0\), then
\[
 \operatorname{div}(su_i)+nD=
 [\operatorname{div}(s)+n\lambda E_1]+
 [\operatorname{div}(u_i)+n(1-\lambda)E_2]\ge0.
\]

scripts/check_convex_divisor_section_transfer.py performs this equality and
every supplied pole inequality over exact rationals.  It refuses nonintegral
degrees and reports a failed source or product inequality.  It does not
construct \(E_1,E_2,D\), prove the rational equivalence, prove that
\(s\ne0\), obtain Hodge-line weak positivity, or enumerate/identify whole
linear systems.  The input attestations explicitly carry those geometric
facts; the checker certifies only the listed finite products.
