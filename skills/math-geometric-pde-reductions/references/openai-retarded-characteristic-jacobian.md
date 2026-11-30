# Retarded-characteristic Jacobian

*Global classical solutions of the three-dimensional relativistic Vlasov–Maxwell
system*, SHA-256 `56691a44941097fa1a5131470d44c5bc23930faeda22836e177d2391252817d8`.
Physical p. 9 defines the source factor in (3.4). Physical p. 13,
Lemma 3.5 and (3.17), differentiates the retarded equation along a
moving receiver. Physical p. 15, Lemma 4.1, uses a fixed-source-time
Jacobian and collects the three change-of-variables conventions.
[Fixed source](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Global-classical-solutions-of-the-three-dimensional-relativistic-Vlasov-Maxwell-system-September-23-2026/paper.pdf)

At a supplied retarded point with \(r=t-s>0\), let
\(n=(X(t)-Y(s))/r\), \(a=X'(t)\), \(u=Y'(s)\), with \(|n|=1\) and
both speeds strictly below one. Set \(D=1-n\cdot a\) and
\(d=1-n\cdot u\). Differentiating \(t-s-|X(t)-Y(s)|=0\) gives
\[
 D\,dt=d\,ds,\qquad ds/dt=D/d,\qquad dt/ds=d/D.
\]
At fixed source time \(s\), the map \((t,n)\mapsto
X(t)-(t-s)n\) has spatial Jacobian \(r^2D\) with respect to \(dt\)
and unit-sphere measure. The two angular derivatives give \(r^2\),
and the time derivative \(a-n\) has normal component \(-D\).
At fixed \(t,x\), (3.4) instead uses source factor \(d\) in the
phase-coordinate change. The older card dropped \(d\) from \(ds/dt\);
that expression would apply to a stationary source.

```sh
python3 scripts/check_retarded_factors.py examples/retarded-source-receiver-factors.json
python3 scripts/check_retarded_factors.py examples/retarded-subluminal-rejected.json
```

The positive fixture has \(D=2/3\), \(d=1/2\), \(ds/dt=4/3\),
and \(r^2D=8/3\). The negative fixture supplies a unit-speed source
and exits 2. The checker validates a single rational null relation
and local factors. Occupation estimates additionally require the source's
phase-volume, branch and bin assumptions.
