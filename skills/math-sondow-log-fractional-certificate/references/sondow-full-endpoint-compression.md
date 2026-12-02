# Sondow full-endpoint prime-power compression

Use `scripts/check_sondow_full_endpoint.py` only for the full endpoint

\[
n=p^k-1,\qquad p\geq7\text{ prime}.
\]

It calculates the finite residue \(p^kA_{p^k-1}\bmod p^k\), where

\[
A_n=\sum_{i=0}^n\binom ni^2H_{n+i}.
\]

The endpoint is not the Andersen half-prefix \((p^h-1)/2\).  The script
requires `endpoint: "p^k-1"` and rejects any other cutoff.

## Exact components and compression

Round 139 supplies the denominator and endpoint bridge.  With
\(D_h=p^hG_{p^h-1}\), it gives

\[
 p^hA_{p^h-1}\equiv-D_h\pmod {p^h},
\]

and the common-denominator assertion

\[
 \frac{d_{(a+1)N-1}}N
 \sum_{i=0}^{N-1}\binom{N-1}{i}^2H_{aN+i}\in\mathbb Z.
\]

Round 141 applies Zhang, Zhang, and Wu's Theorem 1 to the same *full*
truncation.  If \(H=H_{p-1}/p^2\in\mathbb Z_p\), then

\[
D_h-D_{h-1}\equiv-10Hp^{3h}\pmod {p^{3h+2}}.
\]

For a target precision \(k\), the checker takes

\[
r=\max(0,\lfloor(k-3)/3\rfloor),\qquad
D_\infty\equiv D_r-10Hp^{3(r+1)}\pmod {p^k}.
\]

Therefore it uses \(p^r\) full-cubic summands, and an optional independent
crosscheck uses \(p^{r+1}\) summands.  It never replaces the full cutoff with
the half-prefix identity.

```sh
python3 -B scripts/check_sondow_full_endpoint.py \
  --input examples/sondow-full-endpoint-p7-k14.json
python3 -B scripts/check_sondow_full_endpoint.py \
  --input examples/sondow-full-endpoint-p7-k4-direct.json
```

The first example obtains

\[
7^{14}A_{7^{14}-1}\equiv289766369472\pmod {678223072849}
\]

from 343 terms and a 2401-term crosscheck.  The second independently compares
the compressed residue with a direct p-adic harmonic sum at \(p=7,k=4\).

## Limits and provenance

The checker is a finite arithmetic certificate.  It does not calculate
\(\operatorname{nint}(\log S_{p^k-1})\), prove the required rounded-logarithm
condition, establish failures at infinitely many levels, or prove that
Euler's constant is irrational.

The primary supercongruence input is Zhang, Zhang, and Wu, *AIMS Mathematics*
10 (2025), Theorem 1, DOI
[10.3934/math.2025521](https://doi.org/10.3934/math.2025521).  The endpoint
and denominator dependency is the local round-139 proof, rather than a claim
that the external theorem alone identifies \(A_{p^k-1}\).

| local source | SHA-256 |
| --- | --- |
| `euler-gamma-irrationality/rounds/139.md` | `1b8077de43b0e95d502d114b397035ab265127c0b96c29944a4cb70a694c03d5` |
| `euler-gamma-irrationality/rounds/141.md` | `1aba531dbf36c45f6b5a180d885877b6bf9fdc01bc7ecf69939cbeff9527b503` |
| `euler-gamma-irrationality/proofs/sondow-full-truncation.md` | `a087dc8f131985e77bff7ea8080696bd817f0b1376b8b2b0baa0cda9c18851af` |
| `euler-gamma-irrationality/proofs/sondow-cubic-depth.md` | `87395747fd6d9f8db03226fe4ddcc57b449fc395100f363cfbfbd4663e10f26a` |
| `euler-gamma-irrationality/computation/formal/sondow_full_truncation.py` | `15b36140a558339d7a64ea395b2f08ce6e39d23935d7b3c656a9e12bdbb2f8a9` |
| `euler-gamma-irrationality/computation/formal/sondow_cubic_depth.py` | `38923a413a8aea8af0f6b27120a1c7d1d7c8df555a0c822785dab4de4a2c0f3e` |

The original standard-library replays matched their stored JSON fixtures
byte-for-byte: R141 in 0.34 seconds and R139 in the same read-only source
tree.  Those replays validate the finite implementation output, not an
independent proof audit of the cited theorem.
