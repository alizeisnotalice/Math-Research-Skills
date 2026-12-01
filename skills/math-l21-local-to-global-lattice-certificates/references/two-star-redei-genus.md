# Finite two-star Rédei genus calculation

This bounded exact checker distills the finite combinatorial part of the
two-star construction in Bhargava and Burungale, *A Diophantine definition of
Z in Q*, arXiv:2611.16130v2, physical pp. 6--8. The locally read source PDF
has SHA-256 `11ab4dc80292a06dffedf5b3afadf5c11b5d56a0d916afb1910d1a04d62cf38f`.

## Accepted finite data

Supply two nonempty lists of distinct odd primes `J` and `K`, the central
prime `p0`, one inserted prime per source-star edge, and the edge endpoints.
The checker recomputes all primality, residue, Legendre-symbol, aggregate
square conditions used in the two-star reduction, and source-star constraints.
It then evaluates both supplied twists

\[
 n=\Bigl(\prod_{p\in J}p\Bigr)p_0\prod\ell,
 \qquad nk=n\prod_{q\in K}q,
\]

with their complete finite prime supports. It independently enumerates the
Monsky system, then every set partition entering the displayed genus sum. For
each block it evaluates the appropriate Rédei determinant formula (2.5) over
\(\mathbb F_2\). The implementation accepts at most eight primes per twist.

Run from this skill directory.

```sh
python3 -B scripts/check_two_star_redei_certificate.py \
  examples/two-star-redei-j7-k113-positive.json
python3 -B scripts/check_two_star_redei_certificate.py \
  examples/two-star-redei-j15-positive.json
python3 -B scripts/check_two_star_redei_certificate.py \
  examples/two-star-redei-j7-k113-rejected.json
```

The `J={7}`, `K={113}` fixture gives `n=2877`, `nk=325101`, a two-element
Monsky kernel, squareclass 7 and genus-sum parity one for both twists. The
second fixture has `J={3,5}`, `K={17,113}` and exercises three inserted
primes. It exercises the aggregate symbol conditions in the p. 6 reduction.
It is not an instance of every pairwise residue premise of Theorem 2.3 on
p. 5. The rejected fixture changes `p0` to 11, which fails the prescribed
symbol at the J-prime 7.

## Scope boundary

This checks finite combinatorial antecedents only. It does not prove the
Tian--Yuan--Zhang genus-point implication used in equation (2.4), the
analytic or algebraic rank claims, the existence of a rational point, the
infinite prime construction, or the converse in Version 22. Those remain
candidate dependencies for the global V22 argument.

[Bhargava--Burungale arXiv v2](https://arxiv.org/abs/2611.16130v2)
