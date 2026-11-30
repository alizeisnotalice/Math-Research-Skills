# Finite receiver-box certificate

This is an exact lower-bound certificate for a finite source configuration. It
does not assert a dimension-uniform weak-type theorem.

Let \(v_d=|B(0,1)|\), let \(\tau=v_d\lambda>0\), and take finite masses
\(m_i\geq0\) at rational centers \(a_i\in\mathbb R^d\). For a closed rational
box \(Q_j=\prod_k[\ell_{jk},u_{jk}]\), assign an index \(i(j)\) and a rational
radius \(r_j>0\). The script checks every one of the \(2^d\) corners and writes

\[
D_j=\max_{c\text{ a corner of }Q_j}\lVert c-a_{i(j)}\rVert_2^2.
\]

The strict condition \(D_j<r_j^2\) implies that the assigned point mass lies
in the centered open ball \(B(x,r_j)\) for every \(x\in Q_j\). If also

\[
m_{i(j)}>\tau r_j^d,
\]

then the centered ball maximal average at every such \(x\) is strictly larger
than \(\tau/v_d=\lambda\). The strict inequality is intentional: equality
does not certify the strict superlevel set.

The tool demands strict separation of every two closed receiver boxes. Thus,
with \(V=\sum_j|Q_j|\) and total source mass \(M=\sum_i m_i\), their union is
contained in the superlevel set and has exactly the displayed volume. The
reported bound is

\[
\frac{\lambda\,|\{M\mu>\lambda\}|}{M}
 \;\geq\; \frac{\tau V}{v_d M}.
\]

It keeps \(v_d\) symbolic; this is exact in every dimension and avoids a
floating approximation to a ball volume.

## Smooth transfer

An atom may carry a rational `support_radius` \(\varepsilon_i>0\). For an
assigned receiver, the script additionally verifies

\[
D_j<(r_j-\varepsilon_{i(j)})^2.
\]

This is a strict margin proving that the entire support ball
\(B(a_{i(j)},\varepsilon_{i(j)})\) lies in every witness ball
\(B(x,r_j)\), for \(x\in Q_j\). Hence one can replace each listed atom by a
nonnegative smooth compactly supported function of the same mass supported in
that ball. Its \(L^1\) mass is exactly \(M\), and the same strict superlevel
and lower-bound certificate remain valid. The tool only reports this global
smooth transfer when every listed atom has a positive support radius.

## Input and output

Run `python3 scripts/certify_ball_receiver_boxes.py INPUT.json`. Scalars in
the certificate are integers or rational strings, never decimal floats. A
valid input returns JSON and exit code 0. Invalid input or any failed strict
condition returns JSON with `valid: false` and exit code 2.

`examples/ball-receiver-positive-2d.json` proves the explicit two-dimensional
bound \(3/(5v_2)=3/(5\pi)\), with a smooth-transfer margin. The threshold and
box-separation rejection examples document two conditions that must not be
silently weakened.
