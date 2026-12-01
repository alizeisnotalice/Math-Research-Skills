# Squarefree-tail denominator clearing

The R83 checker script turns the finite R77 Todd-scaled Gregory output into
the prime-power clearing calculation. It first calls the sibling checker to
reconstruct \(A_L\), \(T_L\), and strict rational bounds for
\(T_L(\gamma-A_L)\). If

\[
U=T_LA_L,\quad D=\operatorname{den}U,\quad
S={D\over\operatorname{rad}D}
  \prod_{\substack{p\mid D\\p\le\lfloor9L/50\rfloor}}p,
\]

the checker factors the actual reduced denominator (within the proved finite
node bound), derives \(S\), and verifies exactly that

\[
\operatorname{den}(SU)=\prod_{\substack{p\mid D\\p>9L/50}}p.
\]

Thus every repeated prime factor is cleared and the remaining denominator
\(Q=\operatorname{den}(SU)\) is squarefree. The emitted strict interval is
for \(S T_L(\gamma-A_L)\), not a decimal estimate. The output preserves
the full decimal integer for both the original denominator \(D\) and
squarefree residual denominator \(Q\), as well as their prime data. It also
reconstructs the Chinese-remainder residues and verifies the common
harmonic-prime residue formula on its finite eligible band.

Run the positive and input-rejection fixtures with:

~~~sh
python3 -B scripts/check_sondow_prime_power_clearing.py \
  --input examples/sondow-prime-power-clearing-l256.json
python3 -B scripts/check_sondow_prime_power_clearing.py \
  --input examples/sondow-prime-power-clearing-rejected.json
~~~

The second command must exit with status 2: booleans are not accepted where an
integer degree is required. The positive \(L=256\) fixture verifies a
squarefree tail of 1222 primes, least prime 47, and an exact strict upper
error below \(2^{-10}\).

## Scope

The remaining squarefree denominator is generally nontrivial, so
\(S T_LA_L\) is not claimed to be an integer. A finite small error and a
finite residual-prime list do not prove \(\gamma\) irrational. The open
step is a lower bound for the distance of the correlated residual sum from
an integer along infinitely many degrees.

## Source pin

Local unpublished Euler-gamma project, revision 1d7bb35; source replay was
byte-identical to its committed JSON output. The checked source artifacts and
SHA-256 hashes are:

- rounds/083.md: bf9dc04f7fbbc3315b1d2495342868895732e87e145b7de2e820857aab81aeaa
- proofs/sondow-squarefree-tail.md: 93beeb70bc53ac50d110d27db92b1d46251c608a17e2a73b055aae0a80b38c08
- computation/formal/sondow_squarefree_tail.py: 0d305a31cdf3e136811dc9b3c1c4c7aed19b886ba0293893673cb879c673292c
- computation/formal/sondow_squarefree_tail.json: 594376c44d45065ceb3953b2fa3ae5ff7f838711de3660eaeb6eb0ed9928938b

The checker also outputs every remaining prime residue and the strict error interval after multiplying by the full denominator.
In the \(L=256\) example the fully cleared error is strictly greater than \(2^{14298}\).
