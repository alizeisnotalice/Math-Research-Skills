# Finite logarithm-free Guillera–Sondow kernel coordinates

For the monomial \(e_n(t)=t^{n-1}\), the elementary Guillera–Sondow identity
assigns the logarithm \(\log n\).  Fix \(D\geq1\).  The script uses the
following rational basis for the kernel of the finite map
\(\sum_{n=1}^D a_ne_n\mapsto\sum_{n=1}^Da_n\log n\):

\[
b_1=e_1,\qquad
b_n=e_n-\sum_{p\mid n}v_p(n)e_p\quad(n\leq D\text{ composite}).
\]

Each \(b_n\) has zero logarithm by the fundamental factorization
\(n=\prod_p p^{v_p(n)}\).  Conversely, the coefficients of a log-free
polynomial at composite indices give the coordinates of its \(b_n\)'s, and
the coefficient at index one gives its \(b_1\) coordinate.  The remaining
prime-index coefficients are then forced by the vanishing of each prime
logarithm.  Unique factorization makes these prime logarithms linearly
independent over \(\mathbb Q\), so this is the full rational kernel.

The compiler accepts rational coordinates.  It emits the ordinary power
coefficients and independently recomputes the log map using the existing
Guillera–Sondow linear-form identity.  The reverse mode checks a supplied
power polynomial and recovers coordinates only if every residual prime
coefficient is zero.

```sh
python3 -B scripts/compile_guillera_sondow_log_kernel.py \
  --input examples/guillera-sondow-log-kernel-compile.json
```

The result is a finite log-elimination identity.  It does not certify that the
polynomial is nonnegative, give a small integral, or establish the infinite
sequence of integer forms required for an irrationality proof.  Apply a
separate sign or interval certificate to those questions.
