# Fixed-binary Derrida–Retaux finite-law certificate

For independent integer-valued $X_n^{(1)},X_n^{(2)}$ with the same nonnegative law, define

\[
 X_{n+1}=(X_n^{(1)}+X_n^{(2)}-1)^+.
\]

For a finite input law, the script performs the convolution and merge at zero using exact rational arithmetic.  If $G_n(s)=\mathbb E[s^{X_n}]$ and $p_n=\mathbb P(X_n=0)$, direct separation of the event $X_n^{(1)}+X_n^{(2)}=0$ gives, for every nonzero $s$,

\[
G_{n+1}(s)=p_n^2+\frac{G_n(s)^2-p_n^2}{s}.
\]

Writing $\Delta_n=2G_n'(2)-G_n(2)=\mathbb E[(X_n-1)2^{X_n}]$, differentiation of this displayed recurrence gives the exact identity

\[
\Delta_{n+1}=G_n(2)\Delta_n.
\]

These statements need no asymptotic theorem.  They apply only to the displayed fixed-binary recursion with independent equal-law children.  A finite calculation cannot establish a phase transition, free energy, or critical asymptotic.

## Zero-mass mixture convention

Let $Z$ be a supplied finite law on positive integers and form $X_0=0$ with probability $p$, otherwise $X_0=Z$.  Put

\[
A=\mathbb E[(Z-1)2^Z].
\]

Then $\Delta_0=(1-p)A-p$.  When $A\ge0$, the unique $p\in[0,1)$ that makes this algebraic statistic zero is $p=A/(1+A)$.  The script reports exactly that mixture and checks $\Delta_0=0$.  Calling it a critical free-energy mixture additionally needs an applicable phase criterion and its integrability assumptions.

This recursion is standard in the Derrida–Retaux literature.  For orientation on the general recursive model and near-critical results, see Chen, Dagard, Derrida, Hu, Lifshits and Shi, [*The Derrida--Retaux conjecture on recursive models*](https://arxiv.org/abs/1907.01601).  The finite identities above are derived directly here rather than importing the article's asymptotic results.

## Run

```sh
python3 -B scripts/fixed_binary_derrida_retaux.py \
  examples/fixed-binary-derrida-retaux.json
```

`law` directly supplies a finite distribution.  `positive_law` instead asks for its zero-statistic mixture.  Weights and evaluation points are strings parsed as exact rational values.  Each generation includes its full finite law, $G_n(2)$, $\Delta_n$, all requested PGF values, and the next-step identity when a successor was formed.
