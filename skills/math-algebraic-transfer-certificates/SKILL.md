---
name: math-algebraic-transfer-certificates
description: 核对已给定的余留映射、整系数转移、链提升、格拼接或有限对称张量资料。适用于 Gersten 与 Milnor 障碍、升 HNN 扩张的同调输入和纤维函子条件。
---

# 代数转移与有限证书

先写出系数环、整系数或张量化后的对象、映射方向和目标障碍。使用能够逐项描述的图式。

- 在 Gersten 型整系数障碍中列完边界、转移和剩余类，计算分母或扭结可能保留的部分，并在对应余留层复核。
- 在 Milnor 格拼接中给出带形式的整格、有限指标及整系数限制与转移矩阵，核对相容性、指标和剩余项，再辨认对应局部结论。
- 在升 HNN 扩展中先给有限表示和统一有界链填充或等价链提升。逐层检查使用的有限性级别。
- 在有限对称张量范畴中列出刚性、精确性、对称性与单位对象的数据，再检查纤维函子所需的每条兼容关系。

## 有限转移见证

当所需步骤已归结为有限代数图式时，先运行
`scripts/finite_transfer_witness.py`，再调用原稿定理。它只做三个窄检验：

- `--envelope` 在有限群代数模型中核对幂等包络恒等式；它不构造万能群，也不证明 `F∞`。
- `--coefficient FILE` 核对给定有限素域系数短正合列；它不建立某个 scheme 的 K 理论系数列。
- `--norm FILE` 核对范数检测器的剩余度/赋值同余门槛；它不构造转移、局部化类或 Gersten 反例。

输入格式和精确结论见[有限转移见证](references/openai-wave19-finite-transport-witnesses.md)。正输出时另行保留输入 JSON、原样 stdout、系数素数和原稿特有假设；负输出是该有限图式的停止条件。正输出只认证该有限计算。

输出原输入、用到的关系、可直接推出的局部条件，以及仍须提供的独立同调、几何或范畴假设。

## 有限加法求值余代数

纤维函子原稿的 Proposition 3.2 需要把有限加法群的函数代数与一个截断多项式余代数比较时，可对明示的素域有限实例运行 `scripts/finite_additive_coalgebra.py --input FILE`。输入为素数 `prime` 与 `support`；工具精确检查加法闭包、特征幂大小、Vandermonde 求值秩和所有有限二项式余代数恒等式，并输出消失多项式。

这个工具只认证输入支集上的有限求值计算。它不在任意代数闭域中构造嵌入，不产生有理 `U`-模或等变向量丛，也不证明 tilting、强对称幺半性或高 Verlinde 范畴的 fiber functor。超曲面原稿的模四 Milnor 格拼接仍必须保留其完整格、Seifert 形式和强逼近假设，不能以此有限测试替代。见[有限加法求值余代数](references/openai-wave26-finite-additive-coalgebra.md)。

## OpenAI 原稿中的方法

- [anisotropic-local finite-defect reduction](references/openai-final-wave7.md)

- [equivalence from fully faithful cancellation](references/openai-last-b-wave6.md)

- [residue gluing for a cyclic Milnor-page lattice](references/openai-residual-02-wave5.md)
- [Ascending-torus finiteness interface](references/openai-wave5-ascending-torus.md)
- [Degree-three ramified Gersten construction](references/openai-wave5-gersten-degree-three.md)
- [Integral coefficient K-theory transfer obstruction](references/openai-wave5-gersten-integral-transfer.md)
- [Finite symmetric tensor fiber-functor proposal](references/wave5-openai-residual03-fiber-functors.md)
- [Exact finite transport witnesses](references/openai-wave19-finite-transport-witnesses.md)
- [Finite additive evaluation coalgebra](references/openai-wave26-finite-additive-coalgebra.md)
