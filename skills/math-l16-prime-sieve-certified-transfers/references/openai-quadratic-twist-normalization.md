# Signed squarefree twist normalization

*The mean analytic rank of quadratic twists of elliptic curves*, physical p. 6, Lemmas 2.1–2.2, fixes \(S=\{p:p\mid 2q_E\}\). The signed squarefree twist parameter \(b\) has a unique positive \(S\)-part \(b_S\) with \(b/b_S\) odd. Choose the unique \(\epsilon\in\{-1,1\}\) making \(d=\epsilon b/b_S\equiv1\bmod4\). The \(S\)-twist has parameter \(\epsilon b_S\), and \((\epsilon b_S)d=b\). This preserves square class and gives \(|d|\le |b|\). [Fixed paper](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-mean-analytic-rank-of-quadratic-twists-of-elliptic-curves-October-6-2026/paper.pdf)

The tool takes an integer model \(y^2=x^3+Ax+B\) for an elliptic curve in the intended family, the supplied family conductor \(q_E\), a signed squarefree parameter, and any specified odd primes outside \(S\). The two model twists compose by \((A,B)\mapsto (A b^2,B b^3)\). At each selected prime the tool checks that the displayed base model has good reduction. It computes \(a_p=-\sum_{x\bmod p}(\frac{x^3+Ax+B}{p})\). At primes where \(p\nmid b\), direct point counting on the twist must give the trace \((\frac bp)a_p\), making the inverse Euler factor \(1-(\frac bp)a_p T+pT^2\). The prime-divides-parameter case uses the source's scalar tame twist of the good unramified representation and the resulting inverse factor \(1\).

~~~sh
python3 -B scripts/check_quadratic_twist_normalization.py \
  examples/quadratic-twist-normalization.json
~~~

For \(q_E=36\), \(b=42\), the signed \(S\)-part is \(-6\) and the admissible parameter is \(-7\). Prime \(7\) takes the ramified route. At prime \(31\), the character is \(-1\) and direct point counting changes the trace from \(-4\) to \(4\). Use point counts for small specified primes and factorization by trial division for modest inputs. The family conductor and membership in the family are supplied inputs. The tool covers the finite normalization and selected local Euler factors. An analytic-rank conclusion requires the global assumptions and arguments in the manuscript.
