# Factorial coefficient at exact prime powers

For a fixed prime \(p\), the project R105 uses the convergent series in
\(\mathbb Q_p\)
\[
 \Xi_p=\sum_{j\ge1}(-1)^{j-1}\frac{(j-1)!}{j^2}.
\]
Its local Laguerre comparison at \(T=ap^h\), with \(1\le a<p\), is to
\(R_T-\lambda_T\), where \(\lambda_T=4H_T-H_{2T}\). The project limit
of \((R_T-\lambda_T)/T^2\) is \(-7\Xi_p/4\). That application uses
the reversed finite Laguerre sum and its uniform tail estimates.
The modular certificate below concerns the factorial coefficient.

## Check the modular residue

For \(j\ge p^s\), \(s\ge2\), the summand valuation is at least
\[
 L(p,s)=\frac{p^s-1}{p-1}-3s.
\]
If \(v_p(j)=r\ge s\), use \(j\ge p^r\) and Legendre's factorial
valuation at \(p^r-1\). The resulting lower bound is increasing
for \(r\ge s\), because \(L(p,r+1)-L(p,r)=p^r-3>0\).
If \(v_p(j)<s\), the valuation of \((j-1)!\) is at least its
value at \(p^s-1\), which gives the same bound.

Find \(s\) with \(3+L(p,s)\ge d\). Sum \(p^3\) times the terms
through \(p^s-1\) modulo \(p^d\), maintaining the unit part and
order of \((j-1)!\) separately. The entire remaining tail vanishes
modulo \(p^d\). With \(d\ge3\), the nonzero residue determines
\(v_p(\Xi_p)\). At \(p=3\) the \(j=3,9\) leading poles cancel,
leaving order \(-1\). At \(p=2\), the \(j=4\) term gives order
\(-3\). For \(p\ge5\), the \(j=p\) term gives order \(-2\) with
\(p^2\Xi_p\equiv-1\pmod p\).

Separately compute the rational truncation through \(m\ge9\).
The same valuation analysis gives exact reduced denominator
\(24\prod_{5\le q\le m,\ q\ {\rm prime}} q^2\). The program
checks that number by direct rational reduction. This denominator
is for the factorial truncation, and the \(\gamma\) approximation
requires its own global denominator and real-error bounds.

~~~sh
python3 -B scripts/check_wolfs_factorial_coefficient.py --input examples/wolfs-factorial-coefficient-p3.json
python3 -B scripts/check_wolfs_factorial_coefficient.py --input examples/wolfs-factorial-coefficient-p7.json
python3 -B scripts/check_wolfs_factorial_coefficient.py --input examples/wolfs-factorial-coefficient-rejected.json
~~~

The summand budget applies to each of the modular and rational
passes. A too-small budget rejects the request. The underlying
published finite pairs are in [Wolfs–Van Assche, Proposition 2.5](https://doi.org/10.2140/cnt.2025.14.141).

The R105 proof note has SHA-256
6a11cf19f71c188eea04db1b11be8a5961f59bd537d0115e4f448f6de067da9d.
The stored replay has SHA-256
6b87625b75a8f27429418010b4ec13e3a8b54a9de9df59ee95b2546c7d1c1424
and matched the source program byte for byte in CPython 3.13.18.
