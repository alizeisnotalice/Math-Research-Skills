# Fixed-offset prime-power checks for Wolfs--Van Assche denominators

Run the finite audit when a question concerns a fixed offset
\(n=ap^h+r\) in the mixed type-I (x=1) Wolfs--Van Assche approximants.
It recomputes the published finite sums and splits their degree index at
\(T=ap^h\): the head has exactly (r+1) terms, and the tail has (T) terms.
It reports the least (p)-valuation among the integer denominator-tail
weights, the normalized head values, and exact orders of
\[
R_{T+r}-\lambda_T-R_r,\qquad
R_{T+r}-\lambda_T-R_r-T\rho_r,
\]
where \(\lambda_T=4H_T-H_{2T}\) and \(\rho_r\) is evaluated by the exact
finite derivative formula.  All calculations use `Fraction` and standard
library integer arithmetic.

~~~sh
python3 -B scripts/check_wolfs_local_translate.py --input examples/wolfs-local-translate-late-p2.json
python3 -B scripts/check_wolfs_local_translate.py --input examples/wolfs-local-translate-early-p2-r3.json
python3 -B scripts/check_wolfs_local_translate.py --self-test
~~~

## Fixed-r scope and asymptotic boundary

The finite checker is deliberately not a proof of the R104 asymptotic
statement.  The intended local result, for a **fixed** (r), is
\[
 v_p(R_{ap^h+r}-\lambda_{ap^h}-R_r-ap^h\rho_r)
 \ge 2h-O_{p,a,r}(1).
\]
It needs a uniform tail estimate beyond any one finite calculation.  To turn
this into an eventual reduced-denominator formula additionally requires a
nonzero (p)-adic limit (L_{p,a}=\lim_h p^h\lambda_{ap^h}\) and a threshold
that can depend materially on (r).  Thus the sample `p=2,a=1,r=3,h=7`
correctly reports a denominator order of (3), rather than the eventual
standard-family expression (h+1=8).  This is a finite early exception, not
a refutation of an eventual statement and not evidence for any irrationality
claim about \(\gamma\).

For the particular standard (a=1) families stated in R104, the checker
labels (h+1) at (p=2), (h-1) at (p=5), and (h) at primes (p\ge7)
only as a comparison at the submitted height.  It makes no label for (p=3)
or (a\ne1).

## Sources and provenance

The finite coefficient pair is the type-I mixed Laguerre construction in
Walter Van Assche and Thomas Wolfs, *Rational approximation of Euler's
constant using multiple orthogonal polynomials*, arXiv:2404.09799v3,
Propositions 2.5--2.6, physical pp. 9--10; published in *Combinatorial and
Number Theory* **14** (2025), 141--162, DOI
[10.2140/cnt.2025.14.141](https://doi.org/10.2140/cnt.2025.14.141).

The fixed-offset formulation and test targets were transcribed from the local
research record `euler-gamma-irrationality/rounds/104.md`
(`sha256:171316a802555eedf8bd22ed9428d8e829a3ab93671b3535b6251f08f7729dee`)
and its derivation `proofs/wolfs-local-translates.md`
(`sha256:9e3a4df90223a947a11c84020d96e195bf2d9c9bd9aa4cfeacc8b1b5e20f8178`).
The original local checker and frozen output were separately identified as
`sha256:d602e8d431cc89b0ebd5a97ca78de77cb9bdceb84a41f9ba5c44174fc6c8a5f0`
and `sha256:b8fceec0acb2c87a48fdfddaf6c0d9f601a31c89935fe87f20686c78e52c28ba`.
