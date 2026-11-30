# Doubly-warped scalar-curvature identity

Source (local original, SHA-256
`88b1d8270cb2bc5fb315b3421f984f9db84a4431d4780f89b1bcf6504839510b`):
*A closed Ricci flow with bounded scalar curvature and finite-time curvature
blowup*, physical pp. 5 and 9, equations (3.1) and (4.6).

For the doubly warped metric
\[
 g=ds^2+\phi^2g_{S^p}+r^2g_{S^q},\qquad p=2,\ q\ge10,
\]
put \(z=r_s^2\), \(f=r u_r\), and \(u=\log\phi\).  At a regular orbit
(`r>0`), the cited calculation gives
\[
\begin{aligned}
r^2R={}&p(p-1)(r/\phi)^2+q(q-1)(1-z)\\
 &-pz\bigl((p+1)f^2+(2q-2)f+2r f_r\bigr)
 -(pf+q)r z_r.
\end{aligned}
\]

`scripts/check_warped_scalar_curvature_identity.py` evaluates exactly this
pointwise identity from rational input and also checks the source's cone
cancellation at \(f=1\), \(rf_r=rz_r=0\),
\(z=(q-1)/(p+q-1)\), and
\((\phi/r)^2=(p-1)/(q-1)\).  It is **not** a Ricci-flow existence,
regularity, barrier, or curvature-blowup verifier; all geometric hypotheses
and derivative data are supplied by the caller.
