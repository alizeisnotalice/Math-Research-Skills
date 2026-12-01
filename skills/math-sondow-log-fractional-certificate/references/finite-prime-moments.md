# Finite Sondow prime valuation moments

`scripts/sondow_prime_moments.py` turns the positive integer coefficients
\(w_k\) of \(\log(n+k)\) in Sondow's \(\log S_n\) into the finite probability
measure
\[
  \pi_n(n+k)=\frac{w_k}{\sum_{h=1}^n w_h},\qquad 1\leq k\leq n.
\]
For every supplied prime \(p\), the script evaluates exactly
\[
  \mathbb E_{\pi_n}\nu_p(m)
  =\frac{\sum_{k=1}^n w_k\nu_p(n+k)}{\sum_{k=1}^n w_k}.
\]
It also reports the finite difference from \(1/(p-1)\). That quantity is a
useful comparison baseline for a geometric valuation model. It is not claimed
to equal a limit, and the script has no asymptotic theorem.

The optional `marked_prime_powers` input records a value \(p^a\) in the
actual finite window \([n+1,2n]\). Both \(n\) and \(p\) must appear in the input lists. The output normalizes the centred mean by
\(a\max_m\pi_n(m)\), while retaining every exact numerator and denominator.
The window-membership check prevents a label from silently referring to a
point outside the supplied distribution.

Run:

```sh
python3 scripts/sondow_prime_moments.py examples/prime-moments-positive.json --summary
python3 scripts/sondow_prime_moments.py examples/prime-moments-outside-window.json
```

Use the full coefficient table for a prime-row audit and `--summary` for
a compact report of moments and marked powers. The JSON renders coefficients,
finite total weights and valuation sums as decimal strings to preserve large integers. The weight generator is
shared with the dense prime-exponent kernel. Theorem 1 supplies the finite
coefficient identity. [Author manuscript, physical p. 6](https://arxiv.org/abs/math/0209070v2) · [Published article](https://doi.org/10.1090/S0002-9939-03-07081-3)
