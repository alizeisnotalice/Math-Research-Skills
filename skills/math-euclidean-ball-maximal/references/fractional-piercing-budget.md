# 分数刺穿的牛顿势预算

对 (n\ge3) 的有限开来源球 (A_i\)，给定一个辅助概率
\(\nu=\sum_jw_j\delta_{z_j}\)。若每个来源球的严格内部质量满足
\(\nu(A_i)\ge\theta>0\)，则第 214 轮的双测度牛顿势论证给出两项可调用结论。

\[
 \lambda |E|\le\theta^{-2/(n-2)}
\]

其中 (E) 由存在开球 (B(x,r)) 的观察点组成，该球满足
\(P(B)>\lambda\omega_nr^n\) 且 \(\nu(B)\ge\theta\)。这里 (P) 是任意概率，
辅助概率和 (P) 可以不同。若这些 (A_i) 是有限球列表的来源球，则相应的有限列表博弈值满足
\(V\le1+\theta^{-2/(n-2)}\)。

运行检查器时提供一个有理上界 `weak_ratio_cap`。脚本通过精确比较
\[
 \mathtt{weak\_ratio\_cap}^{n-2}\ge\theta^{-2}
\]
认证它确实包住根式。输出的 `finite_list_cap` 再加一。检查器按开球计算，落在球面上的辅助原子不会计入刺穿质量。

~~~sh
python3 -B scripts/check_fractional_piercing_budget.py examples/fractional-piercing-positive.json
~~~

该工具只核对已给的辅助概率、开球成员关系和有理幂不等式。分数刺穿数的线性规划、主输入 (P)、来源球列表之外的观察几何，以及一般极大层集体积分别需要独立证书。

来源是本机欧式球项目第 214 轮，提交 `de87d021866fde2b99840456139f09380793f390`，报告 SHA-256 为 `6508627adec9d52726bbd80c50fcfa84809a734072c53a9dd13dc9e54255d1b1`。其中使用的容量层集归一化来自第 101 轮，提交 `6b63d304e138b44a16659c4919efd2e964cdba5e`，报告 SHA-256 为 `dff4a142bca7808f7ef859642eb36128e1646155094c030c45e2add6a4d6a94e`。容量比较采用 [De Philippis--Marini--Mukoseeva 的正式发表版本](https://ems.press/journals/rmi/articles/17452) 引言中的经典等容量不等式，不使用该文的定量稳定性常数。
