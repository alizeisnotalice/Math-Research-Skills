# Product conditioning as an exact KL budget

## Source, version, and dependency

Google Cogentic, *Breaking the Square-Root Barrier for the Log-Rank
Conjecture*, defines finite full-support laws, product KL additivity, and the
conditioning identity on physical PDF p. 5 (printed Section 2.1):
\[
D_{\rm KL}(\nu_X\mathbin\times\nu_Y\Vert\mu_X\mathbin\times\mu_Y)
=D_{\rm KL}(\nu_X\Vert\mu_X)+D_{\rm KL}(\nu_Y\Vert\mu_Y),\qquad
D_{\rm KL}(\mu[E]\Vert\mu)=\log(1/\mu(E)).
\]
The fixed release is Google Research commit
`4a7bc8ab0bc770e71a259b7966c500496b99010a`.  The 37-page archived PDF and
the current `master` file were separately SHA-256 checked on 2026-11-30 as
`9c941a918c5e5cea1624adee676c010efb85b60b3cd77455640cd578f54f6bc9`.
The current file locator is
[Google Research master](https://github.com/google-research/google-research/blob/master/cogentic_research_papers/logrank_conjecture/paper.pdf),
and the fixed source is
[commit 4a7bc8a](https://github.com/google-research/google-research/blob/4a7bc8ab0bc770e71a259b7966c500496b99010a/cogentic_research_papers/logrank_conjecture/paper.pdf).

This is a finite downstream transfer from a supplied zero rectangle.  It is
not the paper's KL-stability hypothesis, Gaussian rounding, Lemma 3.2's
rectangle-existence result, or Theorem 3.1.

## Exact certificate

For a full-support rational product law and a supplied zero rectangle
\(A\times B\), use:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 scripts/check_zero_rectangle_kl_budget.py examples/zero-rectangle-kl-budget.json
PYTHONDONTWRITEBYTECODE=1 python3 scripts/check_zero_rectangle_kl_budget.py examples/nonzero-rectangle-kl-budget.json
```

The accepted example has \(\mu_X(A)=2/3\), \(\mu_Y(B)=1/3\), and product
mass \(2/9\ge2^{-3}\).  Hence conditioning each marginal yields a product
perturbation of KL cost \(\log(9/2)\le3\log2\).  The second invocation exits
2 because the announced rectangle contains ones.

The checker accepts only positive rational marginal weights summing to one.
That makes every announced nonempty set conditionable and avoids undefined
terms of the form \(0\log(0/0)\).  It never evaluates logarithms: the KL
budget comparison is exactly the rational comparison
\(\mu_X(A)\mu_Y(B)\ge2^{-b}\).  An input that is a zero rectangle but misses
the requested dyadic budget exits 1.

## Boundary

The certificate proves only an identity and bound for the supplied finite
product law.  It cannot establish a KL inequality for all perturbations, make
a non-product law into a product law, or derive the exponential bound in
Lemma 3.2.  A source-level threshold involving \(\exp\) needs a separate
directed analytic certificate before it can be supplied as a dyadic budget.
