# Common harmonic prefix and reduced-denominator growth

Take integer-weighted signed harmonic interpolation cells with starts in \([b,b+W]\) and degrees from 1 to \(L\). Write \(B=\sum w\), let \(A\) be their rational sum, and set \(u=b-1\), \(M=b+W+L\). For a prime \(L+1<p\le u\) with \(p^2>u\), require that \([b,M]\) contain no multiple of \(p\). Then
\[
 pA \equiv B H_{\lfloor u/p\rfloor}\pmod p.
\]
All Newton corrections and all increments of the harmonic prefix from \(H_u\) are \(p\)-integral. The only surviving terms in \(pH_u\) are the multiples of \(p\). This finite reduction can be checked by modular inverses since \(\lfloor u/p\rfloor<p\). A nonzero residue gives exact reduced denominator exponent one. A zero residue gives \(p\)-integrality.

For \(B=1\), \(b\to\infty\) and \(W+L=o(b)\), the retained primes have total \(\log p\) mass \((1+o(1))b\). To obtain that scope, fix \(T>2\) first, count primes in \((u/T,u]\) and subtract the finitely many excluded intervals \([b/k,M/k]\), then let \(T\) increase. Under exact log cancellation and the cell sign condition \(w(-1)^{n-s}>0\), a single occupied cell gives a positive lower bound with \(-\log(\gamma-A)=o(b)\) as an upper bound on the decay exponent. Hence
\[
 \operatorname{den}(A)(\gamma-A)\ \ge\ \exp((1-o(1))b).
\]
The whole interval of allowed starts includes arbitrary numbers of cells and different orders. If using distant starts or a separate correction of total weight zero, recompute the local prime residue and the actual real cost.

At \(L=480,b=11520\), the source replay checked 1,121 retained primes and their 13,867-bit product. In a three-start comparison with total weight one, all 70 tested primes remained. A two-start comparison with weights \(7,-7\) lost the same 70 primes. The case \(p=5\), \(H_4=25/12\) checks the vanishing residue branch.

The source uses Wu–Chen's first-power harmonic reduction as a cross-reference. The calculation above only uses the displayed elementary residue from the local proof. [Wu–Chen preprint, Lemma 2.1 and (2.1)](https://arxiv.org/abs/1711.00184)

Local Euler project at `ef9212b`. `rounds/076.md` SHA-256 `300591e2581fe81a8f26df81c5af65a13f1b2582aff264ac91fabcdc894c78a`. `proofs/sondow-harmonic-prefix.md` SHA-256 `7d8f77efb0255c992c74ebd0e0d6781f79164c661bd756f2507c8dfc68afcdbe`. The original `computation/formal/sondow_harmonic_prefix.py` replayed under CPython 3.13.18. Its SHA-256 is `d1a2d847327798f841341e2aa116d44e41822761864f9bf955b8a9c88660830f`. Output matched the recorded SHA-256 `cbba07700948397e5bdfb1c5a23a3a7d4a7c61ff447773e053f5fbc693ffb0d7` byte-for-byte.
