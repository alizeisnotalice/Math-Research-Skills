# 有限 Morse 重标度 Jacobian 证书

本证书只处理 Guo, *Uniform estimates for oscillatory integrals with parameter-dependent phases*, arXiv:2402.08391v1, 物理页 9--10 的局部代数步骤；本地原件 SHA-256 为 `34015312e4b564e013dfc5f2a4ffc6df46f2777a5d9b44a9e53b9322aa7fe167`。

若 `A=H phi(0)` 可逆，且一个已给定的局部换元满足

```
phi(gamma(y)) = y^T A y,    D = Dgamma(0),
```

则二阶链式法则给出 `D^T A D = 2 A`。取行列式（而不选择平方根分支）得到精确恒等式

```
(det D)^2 = 2^d.
```

因此换元后的振幅在零点为 `u(0)=psi(0) |det D|`；只要 `psi(0) != 0`，它不能无依据替换为 `psi(0)`。`scripts/check_morse_rescaling_jacobian.py` 对有限有理矩阵 `A,D` 精确检查该前提和平方行列式恒等式。正例使用 `A=[[0,1],[1,0]]`、`D=diag(2,1)`，因而完全避免浮点数与平方根分支。

这不是量化 Morse 引理、不是高维驻相余项估计，也不修复或启用论文 Theorem 2.6 的完整 printed 渐近；该完整渐近及其由 printed 主项定义的余项仍按 [来源卡](papers/TEAM_N-P-34015312e4b564e0.json) 隔离。
