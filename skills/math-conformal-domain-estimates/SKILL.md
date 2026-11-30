---
name: math-conformal-domain-estimates
description: Manage gated conformal-domain coordinate-energy and univalent inverse-integral-means transfers. Use only with the specified normalization, boundary, and source-model hypotheses; not for arbitrary holomorphic maps or planar compactness.
---

# Conformal-domain estimates

Select the route from the input model.  Record its normalization before comparing energies or transporting estimates: rescaling, unfixed boundary components, and an unspecified inverse-map convention can change the statement.

## Circle-domain coordinate and trace-energy route

Use this route for a normalized circle-domain coordinate family with identified boundary components, compatible finite coordinate energies, and a trace/length-area ledger.  Pass to a compact limit only with the required coordinate compatibility, then state any extension or removability conclusion with its conformal-removability hypothesis.  This is not a generic planar-domain compactness theorem and does not manufacture boundary removability.

For a finite, reproducible part of that route, use the [circle-domain finite ledger](references/circle-domain-finite-ledger.md) and `scripts/check_circle_domain_ledger.py`.  It certifies only: (i) the Dirichlet energy of the normalized radial bridge on explicitly supplied round annuli; (ii) the Cauchy--Binet wedge/regularized-metric energy ledger for finitely many constant-coordinate pieces; and (iii) that an explicitly supplied real affine change is an orientation-preserving similarity.  The last check is the finite coordinate-protection condition under which the usual planar Dirichlet-energy identity applies.  A successful check is not a circle-domain uniformization, a compactness argument, a trace theorem, or a proof that a boundary is conformally removable.

## Univalent inverse integral-means route

For a normalized univalent disk map, fix the integral exponent and the direction of the map. Use the strict inverse-first-power estimate for \(M_{-1}\) and the separate Brennan endpoint argument for \(M_{-2}\). For an explicit normalized factored derivative, use the [fixed-radius rational enclosure](references/inverse-mean-finite-enclosure.md) to evaluate either mean by Taylor coefficients, Parseval and an outer-circle bound.

Read the circle-domain or univalent-integral-means reference that matches the route before use; their hypotheses are not interchangeable.

## OpenAI 原稿中的方法

- [Circle-domain coordinate and trace-energy proposal](references/wave5-openai-residual03-circle-domain.md)
- [Univalent inverse integral-means proposal](references/wave5-openai-residual03-univalent.md)
