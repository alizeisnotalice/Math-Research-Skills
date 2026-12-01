# 调和分母轮廓、仿射尺度运输与有限证书

## 欧拉常数

- [调和分母轮廓](../skills/math-euler-constant-irrationality/references/sondow-harmonic-profile.md)对应 R84。输入有理尺度、权重和截断条件，逐段计算调和符号。尾部符号另用精确调和数界验证。尺度 \(1/2,1\)、权重 \(3,-2\) 时，零区间为 \((1/3,1/2]\)，非零支持的总长度为 \(5/6\)。在 R84 的固定有限尺度及节点、Todd 因子、权重高度假设下，这也是约分分母的对数主项系数。
- [逐格移动中点](../skills/math-euler-constant-irrationality/references/sondow-moving-midpoints.md)对应 R85。每个带权单位区间可用自己的中央插值位置。原始精确验证器输出与固定 JSON 逐字节一致。对 \((L,C)=(32,4096)\)，独立有理区间核对 \(2^{-171}\le T_L(\gamma-A)<2^{-170}\)，既约分母为 6001 位。研究仍需在同一无穷族里控制整化与实际误差。

## 中心欧式球

- [仿射高斯尺度运输](../skills/math-euclidean-ball-maximal/references/affine-gaussian-scale-transport.md)对应 R290–R291。沿高斯混合密度流求导，导数为后验方差。单半径带积分再接入按剩余类处理的来源去重，得到固定 \(k/n\le b<1\) 时的全半径一致界，适用对象包括集中在同一仿射平面内的有限正 Borel 测度。
- 精确脚本计算跨尺度覆盖的 dyadic 尺度和同余模数，可对显式有理原子独立核对仿射秩。单带解析估计仍决定依赖 \(b\) 的常数。\(b\uparrow1\) 时需要新的统一控制。
- 总路由精简了 30 行重复入口。通过专题的内部链接遍历，核对了 52 个原方法链接依然可达。仿射平面支撑、有限维显式弱型比和正余维比例的统一界各有可调用入口。

## 其他文献与有限工具

- [有限有理四次工作流](../skills/math-l21-local-to-global-lattice-certificates/references/finite-rational-quartic-workflow.md)汇总稀疏平方和、给定曲线点的极点换元、局部赋值和投影接触。小例复跑逐条核对。V22 的整体高度和正性、点供应及全局传递仍由独立证据承担。
- [Alsmeyer 马尔可夫更新](../skills/probability-renewal-palm-coupling/references/alsmeyer-markov-renewal.md)对应正式发表定理的适用条件。已核对作者版的陈述和定位、正式期刊及页码。保留初始分布、Harris 再现、非算术和测试函数的要求。
- [Rademacher 稳定性](../skills/probability-boolean-fourier-invariance/references/rademacher-szarek-stability.md)使用 Xie 的现行 v1。已检查实际依赖的两个证明分支和 Fang–Wang 预印本的相应结果，另用精确代数核对四个等坐标的取等情形。
- 截断的 Haagerup 扫描恢复了完整首页图像，据此确认作者、题名与期刊。恢复页的印记为 1982 年，期刊目录列 1981 年，正式引用按目录登记。该文件的当前用途为题录核对。 [旧项目文献台账](../skills/math-research/references/supplemental-sources/legacy-probability-versions-2026-12-01.md)
