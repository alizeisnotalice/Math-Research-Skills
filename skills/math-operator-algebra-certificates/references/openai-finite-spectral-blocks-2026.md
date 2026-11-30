# Finite spectral block, character, and wedge interfaces

Scoped reference. *Exact Fourier certificates for complex Hadamard matrices of
order six* (OpenAI, 24 Sep 2026), SHA-256
`6bc2448ff13557610112e91ae6e713d0b469588cd9e1e3f9b44c04fc422fd612`,
physical pp. 8–12, Proposition 4.1 and Lemma 5.1, treats the cubic alternative
under the two stated Hadamard conditions. [Pinned PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Exact-Fourier-certificates-for-complex-Hadamard-matrices-of-order-six-September-24-2026/Exact-Fourier-certificates-for-complex-Hadamard-matrices-of-order-six-September-24-2026.pdf).

`scripts/check_order_six_cubic_hadamard.py` is deliberately narrower than
Proposition 4.1.  It takes a *supplied* dephased 6-by-6 matrix whose entries
are encoded as powers of a primitive cube root, and checks its two Hadamard
conditions by the exact identity
`sum_r c_r omega^r = 0` iff `c_0=c_1=c_2` for nonnegative multiplicities.
Thus every nonidentical row and column difference, and every corresponding
difference after exponent doubling, must have residue profile `(2,2,2)`.
It can also report balanced character sums using the same exact reduction.
The Tao cubic representative in (2) is supplied as a positive fixture; a
duplicated-row fixture is rejected.  Passing this finite checker neither
derives cube-root entries from arbitrary phases nor proves equivalence to the
Tao class.

The paired Family 266 source, *The maximum number of mutually unbiased bases
in dimension six* (OpenAI, 24 Sep 2026), has SHA-256
`b4cc74c840c902494d589b51c8e9706490f37cf2735e69a0486122131c6b7446`.
Its physical pp. 45–48 define approximate-ball edge Taylor tests and a
support-graph exclusion; that source-specific terminal graph contract belongs
to `math-l13-finite-graph-refinement`, not this exact cube-root checker.

Scoped reference. *The periodic spin-one Haldane gap* (OpenAI, 24 Sep 2026),
SHA-256 `989f14096403897c693467f4007eb8997899648fd50029d5bee50ca9f8471ba6`,
physical pp. 9–12, decomposes using the four D2 character projections and a
C3 action, then states a two-partition-function doubling recursion.
[Pinned PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-periodic-spin-one-Haldane-gap-September-24-2026/paper.pdf).

Scoped reference. *Uniform Stability of the Spherical Laughlin Gap* (OpenAI,
5 Oct 2026), SHA-256
`b1bb20744f2bfa517cf927d9b7f48cfb2ca923ab73fd7fc5cbad077af30aa548`,
physical pp. 47–52, provides its finite wedge-spin high/low block and local
particle-loss descent contract. [Pinned PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Uniform-Stability-of-the-Spherical-Laughlin-Gap-October-5-2026/uniform-stability-spherical-laughlin-gap.pdf).

## Spin-one coupled purity update

The Haldane source, physical pp. 9--12, Lemmas 4.1--4.2, supplies an exact
finite scalar interface.  Given bounds `1-S(n,b)<=p` and
`1-T(2n,b)<=q`, define

\[
 f(u)=\frac{u^2}{2(1-u)^2}.
\]

The next defects `p_plus,q_plus` are certified when

\[
 p_+\ge f\bigl(1-(1-p)^2(1-q)\bigr),\qquad
 q_+\ge f\bigl(1-(1-q)^2(1-p_+)\bigr).
\]

Use the exact-rational checker with a supplied update certificate.

```sh
python3 -B scripts/check_purity_coupled_update.py \
  examples/haldane-purity-coupled-update-positive.json
python3 -B scripts/check_purity_coupled_update.py \
  examples/haldane-purity-coupled-update-rejected.json
```

The positive example has `p=q=1/100` and accepts `p_plus=q_plus=1/500`.
The rejection fixture supplies a first next defect below the required rational
threshold.  This certificate expects the two partition-function purity bounds
as inputs. It does not establish the partition identities, the initial
purities, the interpolation step, or a spectral gap.

## One-mode fermionic loss channel

The Laughlin source, physical p. 47, equations (7.6)--(7.7), uses at each
mode a trace-preserving loss channel with

\[
 K_0=I-n+t n,\qquad K_1=\sqrt{1-t^2}\,c.
\]

For a supplied rational pair `(t,s)` satisfying `t^2+s^2=1`, the checker uses
the two-dimensional CAR representation and verifies

\[
 \mathcal E^*(I)=I,\quad \mathcal E^*(c)=tc,\quad
 \mathcal E^*(c^*)=tc^*,\quad \mathcal E^*(n)=t^2n.
\]

```sh
python3 -B scripts/check_fermionic_loss_channel.py \
  examples/fermionic-loss-channel-positive.json
python3 -B scripts/check_fermionic_loss_channel.py \
  examples/fermionic-loss-channel-rejected.json
```

The finite CAR calculation is the local algebraic component of the loss
channel. A many-mode normal-ordering calculation, pair-energy descent,
rotation averaging, and the source's uniform-gap result require their stated
additional data.

Scoped reference. *Positive eigenvalues of the relative SU(2) BFSS
Hamiltonian* (OpenAI, 5 Oct 2026), SHA-256
`3501f8a562e65fc545fbc82070b0d5260ee0df6893cf232db3777015be1f7164`,
physical pp. 2–7, starts from a closable nonnegative quadratic form and uses
the stated Spin(9)-to-Ku branching/transverse oscillator restriction.
[Pinned PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Positive-eigenvalues-of-the-relative-SU-2-BFSS-Hamiltonian-October-5-2026/positive-eigenvalues-relative-su2-bfss.pdf).

The exact helpers check only the stated D2 regular-representation algebra and
the supplied finite cube-root Hadamard instances. None of these references
supplies a general spectral gap, a black-box classification algorithm, or a
continuum eigenvalue result.
