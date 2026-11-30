# Low-Selmer BSD finite-factor ledger

This checker receives a result whose full Selmer-corank premise has already been
established. It checks the finite arithmetic of the displayed BSD quotient. In
the convention used by the two sources, put

\[
  A_E=\frac{L^{(r)}(E,1)}{r!\,\Omega_E\,\operatorname{Reg}_E}.
\]

The sources state \(A_E\,#E(\mathbb Q)_{\rm tors}^2/
\prod c_\ell(E)=\#\Sha(E/\mathbb Q)\) when the stated full p-power Selmer
corank is 0 or 1. The input field
`leading_coefficient_over_period_regulator` is the supplied exact value of
\(A_E\). This makes the finite Tamagawa product an actual checked factor and
avoids treating a floating-point period, an L-value, or a canonical height
calculation as a certificate.

Run the exact checker with an input JSON file:

```sh
python3 scripts/check_low_selmer_bsd_ledger.py \
  examples/low_selmer_bsd_two_primary_rank_one.json
```

The input names the prime for the certified full Selmer group, the common
Selmer/Mordell--Weil/analytic order, regulator convention, torsion order,
finite Tamagawa factors, supplied leading coefficient divided by period and
regulator, and Sha order.
For rank zero it rejects a regulator other than one. It multiplies the torsion
square exactly and compares it with the supplied Sha order. `audit_primes`
then gives exact p-adic valuations of both sides. In `two-primary` mode, 2 is
required in that list.

The command verifies an arithmetic ledger conditional on its inputs. It does
not establish the Selmer-corank hypothesis, the stated source theorem, the
order of vanishing, finiteness of Sha, or values of periods, heights, local
Tamagawa factors, L-functions, and regulators.

## Sources and scope

- Physical p. 3, Theorem 1.1 and equation (1.2), SHA-256
  `64b46603e174462e5bb32d242852eb7f0afe6e519f26534e42fd3f178a16b885`.
  The source accepts any prime \(q\) with full \(q\)-power Selmer corank 0 or
  1 and states the exact formula with its all-real-components period and the
  `Reg=1` rank-zero convention. [Exact Birch--Swinnerton--Dyer Formula from
  Low Selmer Corank](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Exact-Birch-Swinnerton-Dyer-Formula-from-Low-Selmer-Corank-October-7-2026/exact-bsd-low-selmer-corank.pdf)
- Physical p. 4, Theorem 1.1 and Corollary 1.2, SHA-256
  `734e4050dc8416c0f9ea7c9e15a29c6a8627feb53073e40b456d118f68d4dc5a`.
  It gives the two-primary valuation formulation when a full p-power Selmer
  corank is at most one, with the same period and regulator conventions.
  [The two-primary Birch--Swinnerton--Dyer formula in Selmer corank at most
  one](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-two-primary-Birch-Swinnerton-Dyer-formula-in-Selmer-corank-at-most-one-October-6-2026/paper.pdf)
