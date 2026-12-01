# Exact R84 harmonic-denominator profiles

Use `scripts/check_sondow_harmonic_profile.py` for the exact step profile

\[
 F(t)=\sum_i w_iH_{\lfloor\lambda_i/t\rfloor},\qquad H_0=0,
\]

of finitely many positive rational scales and rational weights.  It is a
profile and local-residue checker; it does not construct a Sondow interpolant.

Run the R84 fixture with:

```sh
python3 -B scripts/check_sondow_harmonic_profile.py \
  --input examples/sondow-harmonic-profile-r84.json
```

## Cutoffs and the residual interval

Provide exactly one positive finite profile cutoff:

- `epsilon` resolves the exact cells in \((\epsilon,A]\), with
  \(A=\max_i\lambda_i\); or
- `max_harmonic_index=K` resolves \((A/(K+1),A]\), where every displayed
  harmonic index is at most \(K\).

Without a successful residual certificate, the checker leaves
\((0,\epsilon]\) explicitly **unresolved**.  Its displayed nonzero length
then applies only to the resolved range, not to the continuous support.

## Exact small-\(t\) sign certificate

Set `small_t_sign_certificate: true` to invoke the following sufficient
certificate.  Let

\[
 a=\min_i\lambda_i,\quad r=\max_i\lambda_i/a,\quad
 K=\min\{k\ge0:2^k\ge r\},\quad W=\sum_iw_i.
\]

For \(t\le a\), put \(m=\lfloor a/t\rfloor\).  Then
\(n_i=\lfloor\lambda_i/t\rfloor\le2^K(m+1)-1\), and grouping the
intervening terms into \(K\) dyadic blocks gives
\(0\le H_{n_i}-H_m\le K\).  If \(W\ne0\), let
\(B=\sum_{w_iW<0}|w_i|\).  For `epsilon <= a`, the strict exact inequality

\[
 |W|H_{\lfloor a/\epsilon\rfloor}>KB
\]

forces \(F(t)\) to have sign \(W\) on every \(0<t\le\epsilon\).  Only in
that case does the checker report a total nonzero-support length.  On failure
it reports no conclusion for the residual interval.

For \((\lambda,w)=((1/2,1),(3,-2))\) and `epsilon=1/8`, the test reads
\(H_4>2\).  It certifies the residual as nonzero; together with the exact
profile above the cutoff, the total support length is `5/6`.

## Optional local residues

`residue_check` takes finite `N`, a bounded prime range, and one stated node
block per scale.  It retains a prime only when it avoids the weight
denominator and all stated nodes and satisfies \(p^2\) larger than the stated
maximum node.  It returns the exact residue of \(F(p/N)\) modulo \(p\).
Subject to the *separate* local-integrality hypothesis for actual
interpolants, this is the R84 congruence

\[
 pV_N\equiv F(p/N)\pmod p.
\]

Therefore a reported zero is a conditional local vanishing residue, not a
proof that a prime cancels from the denominator of an unspecified \(V_N\).
The audit never proves the local-integrality hypothesis, reduced-denominator
formula, signed real error, or irrationality of \(\gamma\).

## \(L/N\) separation and source

The profile has no interpolation degree \(L\); `N` occurs only in the finite
residue audit.  The R84 asymptotic additionally requires finitely many
interpolants of degrees \(L_i=O(\sqrt N)\), local blocks of that size,
subexponential rational-weight height, local integrality, and a small-prime
estimate before concluding a reduced-denominator asymptotic.

Frozen local source revision `a671a995829e98b3b7b63617220ae202fae1e94d`:

- `rounds/084.md`
- `proofs/sondow-harmonic-profile.md`
- `computation/formal/sondow_harmonic_profile.py`
