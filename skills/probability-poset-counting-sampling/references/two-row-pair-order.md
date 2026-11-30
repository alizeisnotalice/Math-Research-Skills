# Two-row pair-order certificate

For a finite two-row partition \(\lambda=(\lambda_1,\lambda_2)\), this
certificate calculates the number of standard Young tableaux in which one
specified cross-row cell occurs before another. It implements the two cases of
Jaldevik and Snellman, Theorem 4.2, from physical PDF pp. 14--15 of the local
arXiv:2501.11073v5 manuscript. Its source SHA-256 is
`2e07c2da9beb7aad3ed9edbea716f1bc2cb976b34b1ac8834f8eb58c1cc987f1`.

With \(\alpha=(1,a)\), \(\beta=(2,b)\), and \(b<a\), it certifies

\[
 e(P_\lambda;\alpha<\beta)=
 \sum_{t=0}^{b-1} f^{(a-1,t)} f^{\lambda/(a,t)}.
\]

With \(\alpha=(2,a)\), \(\beta=(1,b)\), and \(a<b\), it instead uses

\[
 e(P_\lambda;\alpha<\beta)=
 \sum_{t=a}^{b-1} f^{(t,a-1)} f^{\lambda/(t,a)}.
\]

It computes each two-row straight tableau factor by the hook-length formula,
each skew factor by an exact maximal-cell recurrence, and independently
recounts the constrained linear extensions by an ideal recurrence. The output
is finite exact data. It does not establish asymptotic pair-order limits,
probabilities for partitions with more than two rows, or a general-poset
one-parameter formula.

The original manuscript is an actual preprint dependency for the two displayed
formulas. Its version and hash were checked locally. The 2026 dated manuscript
is currently recorded as arXiv:2501.11073v5 in the skill's source card.
