# Two independent log-free Guillera--Sondow forms

This finite tool joins two independently bounded, logarithm-free
Guillera--Sondow polynomials.  It is intended only after the original finite
log map has been checked and the signed Gregory enclosures have been derived
from their actual coefficients.

For each polynomial, exact replay gives

\[
 I_i=C_i\gamma+H_i,\qquad C_i,H_i\in\mathbb Q.
\]

Clear the denominators of *that form alone*, then divide the resulting
integer pair by its gcd.  Thus the program records a positive rational scale
\(s_i\) and a primitive pair \((A_i,B_i)\) satisfying

\[
 s_i I_i=A_i\gamma+B_i,\qquad \gcd(A_i,B_i)=1.
\]

The directed Gregory interval is scaled by the same positive \(s_i\), so the
reported number \(E_i\) proves strictly \(|A_i\gamma+B_i|<E_i\).  There is
no rounding or common denominator inferred from the other polynomial.

Optionally, the input may specify `brent_mcmillan_n` with an integer at least
138.  The wrapper then obtains the installed exact-rational Brent--McMillan
B3 closed enclosure for \(\gamma\), maps it through each already validated
primitive form, widens that image by one exact enclosure width to make it
strict, and intersects it with the signed Gregory interval.  This is an
internal certified computation, not a caller-provided interval.  It can make
a finite example arithmetically informative while preserving the separate
Guillera--Sondow identity check.

If \(\gamma=u/q\) in lowest terms, then
\(q(A_i\gamma+B_i)\) is an integer.  A form whose strict interval excludes
zero therefore excludes every \(q\leq\lfloor1/E_i\rfloor\).  If both forms
have nonzero gamma coefficients and

\[
 \Delta=A_1B_2-A_2B_1\ne0,
\]

they cannot both vanish at the same gamma.  Hence every

\[
 q\leq\left\lfloor\min\{1/E_1,1/E_2\}\right\rfloor
\]

is excluded even when neither individual interval resolves its sign: otherwise
both displayed integers would have absolute value strictly less than one and
would both be zero.  The output takes the maximum of all valid individual and
rank-two exclusions.

Zero polynomials, zero affine forms, nonzero constants, and rank-one pairs
are deliberately reported as diagnostics rather than being converted into a
false denominator claim.  A nonzero constant checks an enclosure but says
nothing about a denominator of \(\gamma\).

Run the finite example from this skill directory:

```sh
python3 -B scripts/guillera_sondow_joint_denominator_certificate.py \
  --input examples/guillera-sondow-joint-denominator.json
```

The public example uses the log-free combinations
\(P_1=-64+180t-90t^3\) and
\(P_2=-973+2736t-1368t^3\).  They yield the primitive forms
\(26\gamma-15\) and \(395\gamma-228\), whose determinant is \(-3\), not
zero.  With the certified B3 enclosure at `n=138`, the rank-two gate excludes
every denominator through 131; the second individually sign-resolved form
gives the larger finite exclusion through 5329.  This still has no
irrationality consequence.

The certificate checks the finite log-free kernel with
`compile_guillera_sondow_log_kernel.py` and obtains its strict intervals with
`guillera_sondow_signed_gregory.py`; the optional B3 intersection uses
`brent_mcmillan_interval.py`.  It is not an irrationality proof: that
would additionally require a proved infinite family of nonzero integer forms
whose bounds shrink appropriately.
