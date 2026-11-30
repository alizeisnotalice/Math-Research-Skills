# Finite endpoint-envelope ledger for a logarithmic sharp cutoff

Source. OpenAI, *An unconditional first moment for cubic Gauss sums*, SHA-256 `0af3e675f8a6a5b3e47da9ea5ca7434a825f48f7186f79594b1ee5d54d443a37`, physical pp. 39--40, Lemma 7.3 and equations (7.9)--(7.11).

For `1 <= T <= X`, Lemma 7.3 constructs a logarithmic Fourier truncation whose error on the support `X/2 < n < 4X` is bounded by endpoint weights

\[
 \sum_{x_0\in\{X,2X\}}\bigl(1+T|n-x_0|/X\bigr)^{-m}.
\]

`check_sharp_cutoff_envelope.py` accepts finite rational absolute coefficient and error records. It checks the support window, a uniform coefficient cap, each displayed endpoint envelope, the exact finite aggregate, and the caller's claimed total. It also reports the full integer-lattice envelope sum over the source support window. This is a finite version of the summation step behind (7.11). The smooth function, Fourier integral, derivative hypotheses, and Type I/II, cubic large-sieve, transition, and prime-asymptotic inputs remain caller obligations.

```sh
python3 -B scripts/check_sharp_cutoff_envelope.py examples/sharp-cutoff-envelope-positive.json
python3 -B scripts/check_sharp_cutoff_envelope.py examples/sharp-cutoff-envelope-rejected.json
```

The first record has exact total error `71/50`. The second asserts `7/5`, below that total, and is rejected.

## Fixed source

- Physical pp. 39, 40. Lemma 7.3 and equations (7.9)--(7.11). SHA-256 `0af3e675f8a6a5b3e47da9ea5ca7434a825f48f7186f79594b1ee5d54d443a37`. [An unconditional first moment for cubic Gauss sums](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/paper.pdf)
