# Consecutive integer-centre Bessel brackets

This R94 finite certificate constructs a rational interval at each supplied
consecutive integer centre. It uses the same least-term correction and exact
rational recurrence as the R93 two-sided bracket, then adds four remote
harmonic Bessel moments. The source construction is recorded locally as
`bessel_consecutive_brackets.py`, SHA-256
`fd700dedfbf5c6742db3c72032b78c93d078eb08d21ad1f2be70964c46e8830d`.
The accompanying R94 report has SHA-256
`19477633b1d12483c2770a18ce47bda76b81c0d1f05e70ad7ae556e7d313071d`.

For an integer \(m\ge2\), put
\[
h=\lfloor\log_2m\rfloor,\qquad u=2^h,\qquad t=\lceil3m/u\rceil.
\]
The remote weights are combined by argument from
\[
(3m,h),\ (6m,-h),\ (tu,1),\ (tm,-1).
\]
Coincident arguments are deliberately combined. The verifier checks both
\[
\sum_z w_z=0,
\qquad
m\prod_z z^{w_z}=1,
\]
so that the constant and \(\log m\) terms cancel exactly. It obtains the
central midpoint and radius from the R93 recurrence at cutoff \(6m\), adds
\(\sum_z w_z R_{4z}(z)\) to the midpoint, and leaves the central radius
unchanged.

Run the cross-dyadic fixture from this skill directory.

```sh
python3 -B scripts/check_bessel_consecutive_brackets.py \
  --input examples/bessel-consecutive-brackets-cross-dyadic.json
python3 -B scripts/check_bessel_consecutive_brackets.py --self-test
python3 -B scripts/check_bessel_consecutive_brackets.py \
  --input examples/bessel-consecutive-brackets-rejected.json
python3 -B scripts/check_bessel_consecutive_brackets.py \
  --input examples/bessel-consecutive-brackets-m100-endpoints.json
```

The positive fixture checks the consecutive centres \(7,8,9\). It includes
the transition at the power of two \(8\), verifies strict rational nesting,
and independently encloses \(\gamma\) with exact Euler--Maclaurin and
atanh-series bounds. The rejected fixture has one fewer bit than the exact
required precision and exits with status 2.

For every displayed centre the JSON result also gives the exact closed
rational endpoints, the least positive reduced denominator, the selected
rational and its Farey parents. These are obtained by calling the existing
[minimum-denominator interval certificate](minimum-denominator-interval.md),
which verifies the closed endpoint convention and the unimodular parent
identity. Set `start` and `end` equal to inspect one centre, including
\(m=100\). A one-centre call has no nesting pair. The provided m=100 fixture certifies
gamma containment at 1232 bits. The default
`verify_gamma` value is true and reruns the independent Euler--Maclaurin
enclosure. For endpoint and Farey data at a large centre alone, set it to
false. That faster mode retains exact Bessel, interval and Farey arithmetic,
and it leaves gamma containment unchecked.

The asymptotic R94 theorem states that the intervals eventually nest and
have radius asymptotic to
\(\sqrt{2\pi}m^{-5/2}e^{-8m}\). This tool verifies only the selected finite
centres. The denominator-growth alternatives in R95 and the Farey-exit
criterion in R96 require an additional infinite-index argument. The
least-term expansion used by R94 is related to Paris, *Journal of Mathematics
Research* 11(3), 2019, pp. 60--66, DOI
[10.5539/jmr.v11n3p60](https://doi.org/10.5539/jmr.v11n3p60), and the
preprint [arXiv:1809.04342v2](https://arxiv.org/abs/1809.04342v2).
