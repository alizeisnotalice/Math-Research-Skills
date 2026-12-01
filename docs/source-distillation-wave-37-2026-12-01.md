# 有符号 Gregory 检查、欧式球基准与有限概率工具

## 欧拉常数的带符号 Gregory 余项

给定有理系数多项式，先在非负基底中拆分正负系数，再分别用 Beta 矩包围两侧余项。合成算例的对数精确消去后得到 $2\gamma-1/2$。程序认证了约化式 $4\gamma-1>0$，并核对 $P(1)=0$ 的另一个算例中积分恰为 $-1/6$。独立核验 32 个例子，包括 4 对符号反转。无理性仍需要能覆盖无穷分母的证明。 [带符号 Gregory 区间](../skills/math-euler-constant-irrationality/references/guillera-sondow-signed-gregory.md)

## 欧式球严格超水平集

对有限旋转轨道混合，先用总质量确定全空间外包，再把接收区域细分为可证在内、可证在外和未判定的块。三维单位点质量在 $\tau=1$ 时，独立复算得到全空间体积除以单位球体积的有理夹逼 $[35078178665375/35184372088832,1]$。共检查 6 个例子，涵盖严格等号边界和无效外包的拒绝。一般测度的维数无关弱型端点问题仍未解决。 [自适应全空间超水平集包围](../skills/math-euclidean-ball-maximal/references/axial-orbit-superlevel-volume.md)

## Pólya 系数证书与有限系统可靠度

Pólya 工具逐项核对齐次展开，包括隐含的零系数。在 $x^2-xy+y^2$ 算例中，独立认证的单纯形下界 $\lambda=1/8$ 给出充分条件 $N>6$，直接核验则在 $N=3$ 已通过。共完成 13 项符号检查。 [Pólya 系数证书](../skills/math-c03-moment-sos-certificates/references/polya-simplex-coefficients.md) · [正式版](https://doi.org/10.1016/S0022-4049%2800%2900155-9)

独立 Bernoulli 部件的单调系统工具按互不重叠的状态块加总概率，用未判定块的概率质量控制区间宽度。三部件算例的可靠度为 $1/2$。独立穷举 9 个系统并核对 45 个分支预算。 [可靠度分支定界](../skills/math-c04-branch-and-bound/references/coherent-system-reliability.md) · [正式版](https://doi.org/10.1016/j.strusafe.2025.102653)

## 文献复核和验收

本批新结案 620 条，包含两个新增的历史来源构件。另有 82 条已结案记录按当前技能入口复核，其中 36 条涉及欧拉常数。待复核队列从 2,627 条降到 2,007 条。本批 28 条待解决的来源或适用范围记录仍在队列。

重新核对指定档案中 5,415 条 PDF 路径和 5,393 个独立文件身份。22 项命令行验收和 32 项仓库测试通过。
