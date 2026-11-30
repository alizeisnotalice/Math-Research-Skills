# Baravelli v2: exact selected-algebra replay

Primary source: Alessandro Baravelli, *The unfair 0–1 polynomial conjecture for trinomial factors*, `hexagon:2611.00674v2`, dated 2026-11-20, eight physical pages.  The locally read PDF is SHA-256 `62e2bdedb2d26c5376e6e4cf840c326308a6005df40e9e2bcd0e301ac335d72c`, matching both the current literature copy and the pinned verified copy.

On 2026-11-30, `scripts/check_baravelli_v2_algebra.py` was run with the local Python/SymPy installation.  It exactly re-expanded the coefficients of
\[
 P(-y)(1-y)^{-k},\qquad P(-y)=\bigl(1+(x-1)y+(x-1)y^2+y^3\bigr)^2,
\]
to verify the printed formulas for \(A_k\), \(B_5\), \(L_5\), and the two coefficient recurrences used on physical p. 5.  It checks the displayed Appendix-A derivative-moment identity (including its \(3/2\) factor), then re-expands the energy expression and obtains
\[
 4E=211x^3+38x^2-107x+542,
\]
then checked the exact rational endpoint inequalities and the displayed identity which closes the \(1<u<13/5\) contradiction.  The run is symbolic/exact; it has no floating-point tolerance.

This is a substantive replay of the finite algebra that turns the Fourier estimate into the last strip contradiction, but it is not a proof review of every analytic premise.  In particular, it does not establish the Appendix's geometric-series/Parseval/Fubini passage, the \(\ell^1\) Fourier bound, the coefficient-array four-row lemma, or the expanding-conjugate argument.  The theorem remains a preprint result, usable here only under the skill's stated normalized finite-factorization hypotheses; do not treat this replay as a general proof of the unfair 0–1 conjecture or as a factorization algorithm.
