# 仿射低维支撑的同向重复预算

需要覆盖固定的 \(k/n\le b<1\) 时，使用[高斯尺度运输](affine-gaussian-scale-transport.md)和跨尺度几何检查器。下面的有限有理弱型比用于 \(k/n<1/2\) 输入。

使用 `scripts/check_atomic_affine_dimension_budget.py` 检查有限有理原子概率输入是否通过第 230 轮的仿射维数门槛，并为同一方向在多个半径处出现的次数生成精确有理证书。

输入给出环境维数 \(n\)、正原子、维数上界 \(q<1/2\)，以及 \(q<b<1/2\)、\(0<\rho<1\)。脚本精确计算原子仿射秩 \(k\)。若 \(k/n\le q\)，第 230 轮的完整子集分区给所有保留行的半径窗
\[
 r\in[\tau U,U],\qquad \tau>1/20.
\]
当 \(q\le3/10\) 时，脚本采用更强的 \(\tau>21/100\)，其中有理验证为
\[
 (21/100+1/16)^{10}\,65^3<(39/40)^{10}.
\]

在 \(h\ge\rho\)、\(\lvert\operatorname{proj}_V\theta\rvert^2\le b\) 的方向上，脚本以上包围
\[
 D\le\sqrt b+\sqrt{1-\rho^2(1-b)},\qquad
 L\le(D^2-1)/\rho^2<1
\]
证明每次重复的半径比小于 `repetition_factor_upper`。最小正整数 \(J\) 满足 \(L^J\le\tau\) 时，每个射线的同向重数至多 \(J\)。平方根均以向上二进制有理数包围，因而输出的 \(L\) 与 \(J\) 可直接核对。

坏方向的球面份额由
\[
 \rho^n+\left[\left(\frac b{k/n}\right)^k
 \left(\frac{1-b}{1-k/n}\right)^{n-k}\right]^{1/2}
\]
控制。该值也以有理上包围输出。第 230 轮由逐点不交新增区、射线积分和有限原子弱逼近推出，任意固定 \(q<1/2\) 时，支撑于同一 \(k\) 维仿射平面的有限正 Borel 测度具有有限的统一弱型常数。\(k/n\le3/10\) 时选择 \(b=301/1000\)、\(\rho=9999/10000\)，并得到 \(J=1\) 及指数小的误差。

```sh
python3 -B scripts/check_atomic_affine_dimension_budget.py --input examples/atomic-affine-dimension-budget-positive.json
python3 -B scripts/check_atomic_affine_dimension_budget.py --input examples/atomic-affine-dimension-budget-rank-rejected.json
python3 -B scripts/check_atomic_affine_dimension_budget.py --self-test
```

第一项输出输入门槛及完整无量纲弱型比的有理上界。写 \(v\) 为例外集合的体积分数，上界按 \([J+v(1+n\log(1/\tau))]/(1-\varepsilon)\) 计算，取 \(\varepsilon\le (40/41)^n\)。输入秩通过时，解析结论可用于同一仿射平面上已知支撑的有限正 Borel 测度。秩门槛失败时，输出只说明本证书不能适用。

来源为本地项目 `Math-Research-euclidean-20261011/euclidean-ball-maximal` 第 230 轮，提交 `a5bc45408de8fb627bcd23142b196f27bb482f90`。该轮验证器已用 `python3 -B rounds/230/verify.py` 重放，输出 `Exact scale and projection constants passed; 1380 strict separations.`。第 230 轮给出的 \(1/2\) 是充分范围端点，当前工具不外推到 \(k/n\ge1/2\)，也不提供一般全维输入的无维弱型估计。
