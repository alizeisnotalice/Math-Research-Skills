# O(n) annular multiscale frequency ledger

The local source is *Exponential decay in two-dimensional classical
\(\mathrm O(n)\) models*, physical PDF pp. 9--11, equations (3.6)--(3.13)
and Lemma 3.2. The SHA-256 is
`9c94c692eda095e40eac070fba05a3e5340b023e9afb4ce873cefa4d5a361c66`.

For the complete two-dimensional frequency family

\[
 1\le r_p=\max\{|p_1|,|p_2|\}\le N,\qquad p_1>0,
\]

the source defines

\[
 \lambda_N=N\sum_p r_p^{-3}p_1
 \sin\!\left(\frac{\pi p_1}{8N}\right).
\]

Since \(0\le \pi p_1/(8N)\le\pi/8\),
\(\sin(\pi p_1/(8N))\ge p_1/(4N)\). Thus the exact rational lower
ledger is

\[
 \lambda_N\ge \frac14\sum_p \frac{p_1^2}{r_p^3}.
\]

On shell \(r\), the \(2r+1\) terms \(p_1=r\), \(|p_2|\le r\), contribute
\((2r+1)/(4r)\ge1/2\). The checker enumerates every source frequency,
checks a claimed lower bound, and also returns the harmonic witness
\(\tfrac12\sum_{r=1}^N r^{-1}\).

Run it with

```sh
python3 -B scripts/certify_on_annular_frequency_ledger.py \
  examples/on-annular-frequency-ledger-positive.json --self-test
```

This finite arithmetic step relies on the source's prescribed smooth profiles,
complete frequency family, and sine estimate. It does not verify the profile
norm bounds, the spin-system rotation inequality, the boundary twist
comparison, annular crossing suppression, or exponential decay.

[Pinned source PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Exponential-decay-in-two-dimensional-classical-On-models-September-23-2026/paper.pdf)
