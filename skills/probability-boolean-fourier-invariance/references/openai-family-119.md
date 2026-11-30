# Hellinger and binary-information contraction on the uniform cube

Sources (both OpenAI family 119, fixed source version of 24 September 2026):

- *Hellinger contraction with arbitrary Boolean output bias*, SHA-256 `cc0bdb9cca4c6ab467288c435beeab2e3ff69a851d45a125998c38f96785029b`, [official PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Hellinger-contraction-with-arbitrary-Boolean-output-bias-September-24-2026/main.pdf), physical pp. 1--2, Theorem 1.1 and the conditional-law affinity identity.  Its proof's finite interval certificates are on physical pp. 40--49.
- *Sharp binary-information contraction on the discrete cube*, SHA-256 `01a59d40aaecfb1d6f461f2d3f6f5b3b6054062ba6fe7a8e6d4ddef760488ecd`, [official PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Sharp-binary-information-contraction-on-the-discrete-cube-September-24-2026/main.pdf), physical pp. 1--4 and 25--27, Theorems 1.1, 1.3, and 7.3.

Let (X) be uniform on \\(\{-1,1\}^n\\), and let (T_\rho) be independent coordinate BSC noise with \\(\rho\in[-1,1]\\).  These normalizations matter: the probability of preserving one sign is \\((1+\rho)/2\\), and all logarithms below are natural.

For a Boolean table \\(f:\{-1,1\}^n\to\{-1,1\}\\), put \\(m=\mathbb Ef\\) and \\(H_\mathrm{hel}(t)=\sqrt{1-t^2}\\).  The first source states

\\[
 H_\mathrm{hel}(m)-\mathbb E H_\mathrm{hel}(T_\rho f)
 \leq 1-\sqrt{1-\rho^2}.
\\]

It applies to every finite positive dimension and every output bias; signed coordinates attain equality.  If \\(f\\) is nonconstant and \\(P_\pm\\) are the conditional laws of the noisy vector given \\(f(X)=\pm1\\), then

\\[
 A(P_+,P_-)=\frac{\mathbb E H_\mathrm{hel}(T_\rho f)}{H_\mathrm{hel}(m)}.
\\]

Do not use this identity for a constant output, where the conditional laws are undefined.

For a soft binary channel \\(u:\{-1,1\}^n\to[-1,1]\\), define binary entropy and entropy deficit by

\\[
 h(r)=-\frac{1+r}{2}\log\frac{1+r}{2}-\frac{1-r}{2}\log\frac{1-r}{2},\qquad
 \psi(r)=\log2-h(r),
\\]

and \\(I(u)=h(\mathbb Eu)-\mathbb E h(u)\\).  The second source states

\\[
 I(T_\rho u)\leq\psi\!\left(|\rho|\,\psi^{-1}(I(u))\right),
\\]

where \\(\psi^{-1}\\) is the nonnegative branch on \\([0,\log2]\\).  This is for the **uniform** finite cube, a binary auxiliary output represented by its conditional mean, independent identical BSC coordinates, and natural-log information.  It is not a result for a biased input cube, arbitrary channels, multivalued outputs, or a non-product noise kernel.  A soft coordinate \\(u(x)=a x_i\\) attains equality; the Boolean output-bias corollary is obtained by taking \\(u=f\\), for which \\(I(f)=h(m)\\).

`scripts/check_binary_noise_contraction.py` evaluates the two displayed finite-table inequalities directly.  Its square roots, logarithms, inverse entropy, and finite noise sum are arbitrary-precision floating-point calculations, so a nonnegative reported slack is numerical evidence only.  It does not replay either paper's general proof or certify a real-valued inequality.  Treat a negative slack larger than its printed tolerance as a rejected supplied instance; near-zero equality is expected for coordinates.
