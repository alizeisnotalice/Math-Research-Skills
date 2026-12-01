# 仿射分支并集与共同坐标稀疏支撑

当中心欧式球极大函数的有限原子输入明确承载于低维仿射分支并集，或所有支撑点在同一正交坐标系内稀疏时，使用 `scripts/check_ball_affine_union_budget.py`。它检查输入假设并输出第 232 轮证明中的有理参数。它不构造一般层集，也不把这些受限模型外推到任意全维测度。

## 仿射分支并集

模式 `affine_branch_union` 接受精确有理原子和每个原子的唯一分支归属。每一分支由所列点的仿射包给出。令环境维数为 \(n\)，每支仿射维数至多 \(qn\)，分支数为 \(M\)。还要给出 \(q<q'<b<1/2\)。脚本逐一计算每个原子到每个分支仿射包的方向空间，认证其维数至多 \(q'n\)。它以正的 `atanh` 级数给出相对熵下界
\[
D(q'\mathbin\|b)=q'\log(q'/b)+(1-q')\log((1-q')/(1-b).
\]
它认证 \(\log M\le\delta n<D(q\mathbin\|b)n/2\)。第 232 轮的球面投影估计因而把任意来源所见的所有分支方向放进指数小的例外锥。

选择 `scale_window_lower=\tau` 时，检查器将 \(\eta=\tau/2\)，直接验证
\[
\log(\tau+\eta)+1/100+\delta+q\log(1+4/\eta)<0.
\]
它是完整子集分区中尺度窗下界的有理充分条件。结合 `projection_cutoff=b` 和 `radial_cutoff=\rho`，输出重复收缩因子、径向重数、例外方向费用及显式弱型比上界。这个常数是保守的，便于在给定有限输入上复核。

## 共同坐标稀疏支撑

模式 `coordinate_sparse` 检查每个输入点在同一个给定正交坐标系中至多有 \(\lfloor0.09n\rfloor\) 个非零坐标。第 232 轮的高斯稀疏弦论证给出维数一致弱型常数。脚本认证其尺度窗的有理不等式
\[
(1/4+1/16)^{100}2^{100}65^9<(99/100)^{100},
\]
并输出 \(\tau>1/4\)。它不计算那个解析常数。旋转每个点的坐标系或仅检查全部点的全局秩，都不能替代这个共同坐标条件。

运行：

```sh
python3 -B scripts/check_ball_affine_union_budget.py --input examples/affine-union-accepted.json
python3 -B scripts/check_ball_affine_union_budget.py --input examples/affine-union-sparse.json
python3 -B scripts/check_ball_affine_union_budget.py --input examples/affine-union-rejected.json
python3 -B scripts/check_ball_affine_union_budget.py --self-test
```

来源是本机项目 `Math-Research-euclidean-20261011/euclidean-ball-maximal` 第 232 轮，提交 `fd111915ea0bf043b2c2ef717247fa99303babb1`。报告 SHA-256 为 `5cafb68bf437979de789e6ed5990630bacad888c02ef566fd3bd0578c9ffa7ac`，验证器 SHA-256 为 `b2640f4d5bdf24d541289a117ed612db5289f0869e7bcd65cfc9db370b3a52c9`。该结论覆盖同一支撑结构上的任意有限正 Borel 测度。一般支撑的无维弱型端点仍未解决。
