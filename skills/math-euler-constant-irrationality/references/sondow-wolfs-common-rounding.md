# Sondow--Wolfs common-scale nearest-integer certificate

Use `scripts/check_sondow_wolfs_common_rounding.py` when a finite calculation
must compare Sondow's logarithmic construction and the Wolfs--Van Assche
rational reference at the common scale
\(B_n=d_{2n}\binom{2n}{n}\).  This is distinct from the local HNF and
least-lift tools: it has one scale, two independently rounded integer
columns, and an unrounded, \(\gamma\)-free adjacent logarithmic gap.

The checker builds \(M_n\) and the prime exponents of \(\log S_n\) exactly,
uses the installed rational-log interval routine to certify a unique Sondow
nearest integer, and rounds the Wolfs finite sum using exact rational
arithmetic.  It also uses the installed Poisson harmonic enclosure only as an
independent finite check of the common rounded integer.  It refuses an
interval or exact rational that meets a half-integer.

Run the bounded R133 replay:

```bash
python3 -B scripts/check_sondow_wolfs_common_rounding.py \
  --input examples/sondow-wolfs-common-rounding-r133-n32-p61.json
```

For an odd prime \(p\) with \(m=(p+1)/2\), the example checks the actual
\(p^2\) divisibility target at \(p=61,m=31\): \(B_m\) has exactly two
factors of \(p\), and both displayed route residues modulo \(p^2\) are
nonzero.  It also replays the small adjacent certificate \(n=31,32\), whose
two integer defects are both 5 while the unrounded logarithmic gap is
strictly positive.

On either route, infinitely many nonzero adjacent defects are equivalent
to irrationality. Under rationality the exact scaled value is eventually
integral and both routes round to \(B_n\gamma\). In the other direction an
eventually constant zero defect forces the rational quotients \(z_n/B_n\)
to be constant, and their limit is \(\gamma\). Infinitely many eligible
prime-square residues different from zero are a sufficient condition.
The two infinite tests require estimates beyond the finite replay.

## Provenance

The local source snapshot was checked at these SHA-256 digests:

| source | SHA-256 |
| --- | --- |
| `euler-gamma-irrationality/rounds/133.md` | `84ff2cf2b463776534673c66bc8f7a9618dfed7c960fb78ff2dfdffff197f896` |
| `euler-gamma-irrationality/proofs/sondow-wolfs-rounding.md` | `8512867152b35ca7d205ed4d9ef75279f5c5e2f4e3bd04d32f12cf375d4470b3` |
| `euler-gamma-irrationality/computation/formal/sondow_wolfs_rounding.py` | `e874c8dad5bc2e341e354d9950350e54efa4672216e5e268fc25d5e37af216ff` |
| `euler-gamma-irrationality/computation/formal/sondow_wolfs_rounding.json` | `4eac9501847ff928888aa92a2d1e7fe1ba7e1a954b154e0939170c5e084e2d02` |

The finite formulas are Sondow's Theorem 1 and Wolfs–Van Assche's finite mixed Laguerre sums. The reference rate in the infinite argument comes from Wolfs–Van Assche, Theorem 1.2. [Sondow formal version](https://doi.org/10.1090/S0002-9939-03-07081-3) · [Wolfs–Van Assche formal version](https://doi.org/10.2140/cnt.2025.14.141)
