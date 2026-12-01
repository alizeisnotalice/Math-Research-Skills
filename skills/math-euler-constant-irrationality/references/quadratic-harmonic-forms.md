# 二次调和形式的精确符号证书

`scripts/check_quadratic_harmonic_form.py` 核验一个给定的稀疏整系数向量 \(u_n\)，其中 \(N\le n<2N\)。输入包含 `start` 和按下标递增的 `[n, "u_n"]` 列表。它先以有理算术检查

\[
\sum_nu_n=\sum_nnu_n=0,
\qquad \sum_n n^2u_nv_p(n)=0\quad\text{for every prime }p,
\]

并要求

\[
B=\sum_n n^2u_n>0,
\qquad A=\sum_n n^2u_nH_{n-1}\in\mathbb Z.
\]

对每个有限向量，脚本由第一项未消去的 digamma 余项构造严格区间

\[
\left|B\gamma-A+\frac1{120}\sum_n\frac{u_n}{n^2}\right|
\le\frac1{252}\sum_n\frac{|u_n|}{n^4}.
\]

若这个区间不含零，就输出 \(B\gamma-A\) 的符号、约分后的整数对及所有已检查行数。它也显示该有限例的 \(4\mid B\) 情形。输入向量不满足零阶或一阶矩时会拒绝。

```sh
python3 -B scripts/check_quadratic_harmonic_form.py examples/quadratic-harmonic-form-r54-positive.json
python3 -B scripts/check_quadratic_harmonic_form.py examples/quadratic-harmonic-form-r54-rejected.json
```

正例重放第 54 轮 \(N=48\) 的一条证书，得到 \(B=14984\)、\(A=8649\)，并严格认证 \(B\gamma-A<0\)。第 54 轮还用整核与 Hermite 形式在若干尺度上描述了完整输出格。这个公共核验器有意只承担“给定有限形式”的职责。构造任意输出对、高度控制和无穷多个非零形式需要另行证明。

来源为欧拉常数项目第 54 轮。以下记录固定实际读取的材料。

| 文件 | SHA-256 |
| --- | --- |
| `rounds/054.md` | `0121b7ce8e358c9ebb7f6e4cbcd1fc2f0e37d75631bfd2df22e15b7ef938ac17` |
| `proofs/quadratic-harmonic-forms.md` | `b26c9205dc409e0a6476817b8901341c4c186f92ad99fe2eb6a96ccbb589a2a2` |
| `computation/formal/quadratic_harmonic_forms.py` | `df85f19e7521e724c01f8015022a8b20f470adebceb1a012212b722049f46d21` |
| `computation/formal/quadratic_harmonic_forms.json` | `8539cf3ba28fe1e81eb362ca1ad2f576fc558bdc93278f7572c0ca5d60c5fc2d` |

原项目回放使用 python-flint 0.9.0，通过全部八条归档输入的谐和行、对数行与符号。发布的标准库工具另行重算输入行和有理符号区间。无穷族的非零性仍未解决。
