# \(E\times\mathrm{CM}\) finiteness for curves in \(\mathcal A_2\)

Source. OpenAI, *The \(E\times\mathrm{CM}\) component of Zilber--Pink for
curves in \(\mathcal A_2\)*, 24 September 2026, Theorem 1.1 on physical
p. 1. The fixed local PDF has SHA-256
fd6298d9c106fea90c945dd51c2358fcebe61dae44c7a297f43e1385f71e32df
and 15 physical pages. [Fixed source](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-E-times-CM-Component-of-Zilber-Pink-for-Curves-in-A2-September-24-2026/paper.pdf)

## Admission gate

Supply all of the following as certified mathematical premises.

1. A reduced, irreducible, closed algebraic curve
   \(C\subset\mathcal A_2\) defined over \(\mathbb Q\).
2. A certificate that \(C\) lies in no proper Shimura special subvariety of
   \(\mathcal A_2\).
3. The exact target locus
   \[
   \{s\in C(\overline{\mathbb Q}): A_s\text{ is isogenous to }
     E_1\times E_2\text{ and at least one }E_i\text{ has CM}\}.
   \]

Theorem 1.1 then gives finiteness of that set. The isogeny need not preserve
the principal polarization. Its statement includes every isogeny degree,
every imaginary-quadratic CM order, and the both-CM sublocus. It has no
boundary, integral-point, or finite-place reduction hypothesis.

### Admitted model

Let an input certify that a curve \(C/\mathbb Q\) in the coarse moduli
variety of principally polarized abelian surfaces is reduced, irreducible,
closed, and Hodge-generic. A request for finiteness of its points whose
surfaces are isogenous to a product with a CM elliptic factor is admitted and
returns the theorem's qualitative finiteness conclusion.

### Non-admitted nearby model

A curve in \(\mathcal A_2\) contained in a Humbert surface has a similar
product/isogeny description, yet it fails the Hodge-generic premise. The
theorem provides no conclusion for it. A Hodge-generic curve in
\(\mathcal A_g\) for \(g\ne2\) also requires a different source route.

## Optional orbit-bound scope

For a mixed point (exactly one CM factor), choose a minimum-degree isogeny from
an elliptic product to \(A_s\), let \(N(s)\) be that degree, and let \(F\) be
its CM factor. Do not treat this minimum as polarization-preserving: the
separate canonical mixed presentation in Lemma 3.1 has degree \(n^2\) and
pulls the polarization back to \(n\) times the product polarization.
With \(D=|\operatorname{disc}\operatorname{End}(F)|\), Theorem 1.2 on
physical p. 2 gives, for a number field \(K\) of definition of \(C\),
\[
 \#\bigl(\operatorname{Gal}(\overline{\mathbb Q}/K)\cdot s\bigr)
 \ge c(C,K)\max\{N(s),D\}^{1/42}.
\]
The constant is not supplied effectively. This orbit bound is only for the
mixed locus; it does not extend to the both-CM locus, which is nevertheless
included in Theorem 1.1's finiteness conclusion. It is a source-level
lower-bound scope, rather than an algorithm for computing \(N(s)\), \(D\), an
orbit, or the finite set.

The theorem remains specific to \(\mathcal A_2\) and the
\(E\times\mathrm{CM}\) locus. It does not give an arbitrary PEL or
\(\mathcal A_g\) finiteness statement, a \(Y(1)^n\) statement, a point
enumerator, or an Euler-constant consequence.
