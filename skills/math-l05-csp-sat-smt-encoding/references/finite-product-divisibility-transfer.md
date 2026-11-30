# Finite-product divisibility transfer

Source: *Hilbert's tenth problem over the rational numbers*, SHA
`f79236c22b981fe66aaf3ba494a466bf26db212117db47d95a31bf0315af2b30`,
physical p.17. Scoped reference.

For an explicitly enumerated squarefree product `M` and fixed `K`, if every prime factor
of `M` divides a supplied nonzero integer `delta` to order at least `K`, then `M^K|delta`.
This is the sole finite transfer used here. Preserve the factor list, squarefreeness, each
valuation certificate and the fixed integer `delta`; it does not encode or decide H10(Q).

## 固定来源

- 物理页 17。Equation (2.24) is the finite squarefree-product divisibility transfer; pp.17 give the resulting height-bound bookkeeping. SHA-256 `f79236c22b981fe66aaf3ba494a466bf26db212117db47d95a31bf0315af2b30`。[Hilbert’s tenth problem over the rational numbers](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Hilberts-tenth-problem-over-the-rational-numbers-October-6-2026/main.pdf)

## 可重放的整除证书

`check_coprime_power_divisibility.py` 接收非零整数 `delta`、正整数 `exponent` 和大于 1 的整数因子列表 `factors`。与累计积取最大公因数，逐项核对两两互素；每个 `f^K` 单独整除时，两两互素的各个幂的积也整除。输出模数和整数商，故可推出 `abs(delta)≥M^K`。允许互素合数，因此也涵盖原文中列出的相异素数。空列表的模数为 1。

```bash
python3 scripts/check_coprime_power_divisibility.py examples/coprime-power-divisibility-positive.json
python3 scripts/check_coprime_power_divisibility.py examples/coprime-power-divisibility-rejected.json
```

第一例的模数为 11025，商为 −16。第二例在因子 7 的平方整除上失败。构造 `delta` 和建立各局部整除的任何外部论证须另行提供。
