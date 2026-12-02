# Sondow common harmonic pole at half-prime-power centers

Use this certificate for a bounded exact \(p\)-adic calculation with an odd
prime \(p\), height \(h\ge1\), and fixed shifts \(s\) satisfying
\(2s-1<p\). Define
\[
 A_m=\sum_{i=0}^{m}\binom mi^2H_{m+i},
 \qquad m=\frac{p^h+2s-1}{2}.
\]
The source proof gives
\[
 p^h A_m\equiv U_sK_{p,h}\pmod {p^h},
 \qquad U_s=\sum_{j=0}^{2s-1}\binom{(2s-1)/2}{j}^2.
\]
The \(p\)-adic unit \(K_{p,h}\) is independent of the shift. The checker
recomputes both sides and, when requested, every complete binomial-square
prefix used in the local divisibility argument.

Supply fixed rational coefficients only when each is \(p\)-integral. If
\(\sum_s c_sU_s=0\) exactly, their combination is \(p\)-integral at every
height covered by the source theorem. The standard relation is
\[
 869A_{N+1}-320A_{N+2}\in\mathbb Z_p,
 \qquad N=(p^h-1)/2,\quad p\ge5.
\]
For a nonzero exact coefficient sum \(\sum_s c_sU_s\), the checker reports
common_pole_not_cancelled and returns the finite modular residue.

Run from this skill directory.

~~~sh
python3 -B scripts/check_sondow_prime_tower_common_pole.py \
  --input examples/sondow-prime-tower-p5-h2.json
python3 -B scripts/check_sondow_prime_tower_common_pole.py \
  --input examples/sondow-prime-tower-p5-h6.json
~~~

The required resource_limit bounds every requested center. The checker
rejects a limit above 20,000 or combined centers above 100,000. The checker
verifies a finite local congruence. An irrationality argument still needs
control of the Sondow logarithm and real remainder along an infinite sequence.

## Provenance

| source | SHA-256 |
| --- | --- |
| euler-gamma-irrationality/rounds/135.md | 8601457d14a13a5d786c76216055b866e8bf1ea5d4b799fd20b0eea9c393fcec |
| euler-gamma-irrationality/proofs/sondow-prime-tower-center.md | 07304f347e2f4e37bc3a791c99770add6d8284de782110298c6124c9bef62c7d |
| euler-gamma-irrationality/computation/formal/sondow_prime_tower_center.py | c506578706688fc1e50953b3da5b2e132d800637373556e5dc61a908865aa50a |
| euler-gamma-irrationality/computation/formal/sondow_prime_tower_center.json | 3f803247d589b41344152d179dea02db9ae4fca185aebccf46b2d1bc589b2135 |

The source replay produced 63 shifted prime-power cases, 16,226 complete
prefix checks, and 33 independent rational comparisons. [Sondow's published paper](https://doi.org/10.1090/S0002-9939-03-07081-3)
