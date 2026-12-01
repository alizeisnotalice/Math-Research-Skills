# Selective complete prime-component clearing

For a reduced rational $U=a/D$ and a selected set $P$ of distinct prime
divisors of $D$, let

$$
C_P=product_{p in P} p^{v_p(D)}.
$$

Exact cancellation gives

$$
den(C_PU)=D/C_P.
$$

Thus a selected prime is removed with its whole current component, rather
than only one copy.  If a certificate gives a strict rational interval
$0<E_-<E<E_+$, multiplication by $C_P$ gives the equally strict interval
$0<C_PE_-<C_PE<C_PE_+$.  This elementary finite statement is the common
arithmetic layer below the two research results and the two checker modes
described below.

## Analytic statements distilled from R86 and R87

These are analytic statements from the pinned source, not consequences of the
small R77/R83 fixture.

**R86 — cellwise moving-midpoint multiplicities.**  At a cellwise midpoint
center $C=floor(cL^2)$, write $U=T_LA$, $I=gamma-A$, and
$D=den(U)$.  The R86 result is

$$
log(D/rad(D))=max(sqrt(c)-1,0)L+o_c(L).
$$

For $c=4$, set

$$
S=(D/rad(D)) product_{p divides D, p<=3L} p.
$$

R86 proves that, for all sufficiently large $L$,
$0<ST_LI<exp(-L/14)$.  The output still has a squarefree denominator whose
logarithm is asymptotic to $4L^2$; this estimate supplies no control of its
residue modulo that denominator.  Source replay locators, relative to the
R86 project root: `rounds/086.md`,
`proofs/sondow-midpoint-multiplicities.md`, and
`computation/formal/sondow_midpoint_multiplicities.py` at `3777dd1`.

**R87 — two paired cells and arbitrary selected components.**  Let
$m=2^h$ be the least power of two at least $L^(2L)$.  Use cells $m,2m$ with
weights $h+1,-h$ and their sign-compatible middle grids.  With $U=T_LA$,
$D=den(U)$, and $S(P)=prod_{p in P}p^{v_p(D)}$, R87 proves uniformly for
every selection made after inspecting $D$ with $|P|<=L$ that

$$
0<S(P)T_L gamma-S(P)U<=exp((-2+o(1))L).
$$

The threshold is sharp for adversarial choices: some sets of $L+1$ prime
components give errors tending to infinity.  This is not the R86 $c=4$
construction.  Source replay locators, relative to the pinned project root:
`rounds/087.md`, `proofs/sondow-selective-prime-powers.md`,
`computation/formal/sondow_selective_prime_powers.py`, and
`computation/formal/sondow_selective_prime_powers.json` at `3ff77db`.

## Exact checker modes

The ordinary mode reconstructs the existing R77/R83 Todd-scaled rational;
the caller may supply only the degree, required start, and selected primes.
It derives the full factorization of $D$, every selected valuation, the exact
remaining denominator, and strict rescaled error bounds.

~~~sh
python3 -B scripts/check_sondow_selective_prime_clearing.py \
  --input examples/sondow-selective-prime-clearing-l96.json
~~~

The fixture selects $19,23,29$, including the repeated component $19^2$.
It is a finite R77/R83 calculation only.

The separate declared-moving mode accepts a reduced rational $U$, a declared
strict rational interval, and selected primes from an external
moving-midpoint certificate.  It divides the supplied denominator by each
selected prime directly and does **not** factor the unselected remainder.  It
labels the supplied interval as unverified: this mode checks only the exact
valuation and rescaling, not the claimed construction or an identity involving
$gamma$.

~~~sh
python3 -B scripts/check_sondow_selective_prime_clearing.py \
  --declared-moving-input examples/sondow-selective-prime-clearing-declared-small.json
python3 -B scripts/check_sondow_selective_prime_clearing.py --self-test
~~~

The declared small fixture has $U=5/756$ and selects $3^3$ and $7$, leaving
the exact denominator $4$.  It is intentionally only a schema-and-arithmetic
test, not a moving-midpoint example.

## Scope and source pin

Every emitted denominator and interval is finite.  Neither checker proves an
asymptotic error estimate, controls a residual rational modulo one, or proves
the irrationality of $gamma$.  In particular, the R87 at-most-$L$ statement
and its $L+1$ obstruction remain analytic results under their stated paired
large-center hypotheses.

The source pin is R87 revision `3ff77db` (with R86 ancestor `3777dd1`).  The
consulted computation artifacts have these SHA-256 digests:

- R86 `computation/formal/sondow_midpoint_multiplicities.py`:
  `724bb096409038a2a4132271d6b03d2ac20402225a28173978574bc8d531f46f`.
- R87 `computation/formal/sondow_selective_prime_powers.py`:
  `e08b4456353df69c17a94df6ac6cc3d05ffaeb0faa78f9626821673b1dbe4c41`.
- R87 `computation/formal/sondow_selective_prime_powers.json`:
  `2d96ae86b58880aa8016f24ce040d6b99b8ae5c3a39599d22534a746bdcbdf8c`.

The two modes and both fixtures were replayed with the main local Python
interpreter and `-B`.  The checker digest is
`688186ca50bce89882d4fd2b44a59dfa07405c7f2046f2427fadde50b3824358`.
The R77/R83 fixture digest is
`fffe83f88f5f0479a2add8c9c0b9d15c37646c074a56e4b552e5eef22abcfd04`;
the declared-mode fixture digest is
`d91cfd722d5bb57522b2e26690c4e09242413cccb6b2286c2fe3c17e50e69201`.

All paths in this note are repository-relative; no source absolute path is
part of the public interface.
