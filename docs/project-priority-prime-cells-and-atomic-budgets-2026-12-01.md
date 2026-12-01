# 欧拉常数与中心欧式球的有限证书

## 欧拉常数

扩展 [欧拉常数专题](../skills/math-euler-constant-irrationality/SKILL.md) 的 dyadic 整数路线。输入给定系数向量和移位阶数，逐一重算素数对数行、调和项整性、尾和同余与间隙条件。严格门槛 \(2H\Delta<N\) 通过时，每个素数单元的系数和为零，并给出 Lipschitz 测试函数的有理误差预算。固定阶和固定高度上界时，这个论证排除非零的主阶极限。主阶以下的非零性和欧拉常数无理性仍开放。 [R52 素数单元证书](../skills/math-euler-constant-irrationality/references/hasse-prime-cell-cancellation.md)

原项目第 52 轮脚本的原始 JSON 已逐字节复现。发布的完整 Hasse 例 \(N=96\) 核对 36 条余数，高度超出门槛。相邻调和四项块例 \(N=1024\) 核对 137 条余数和 138 个半开单元，总和全为零。使用半开单元的端点 \(N,2N\) 时 \(S_2=11434\)。

## 中心欧式球弱型端点

- 仅知道环境维数和正原子数时，近远搭档公式给出位置、质量和半径任意的有限原子统一上界。球透镜使用正确的 \(n+2\) 维球面归一化和有向根式包围。 [R226–R227 原子数上界](../skills/math-euclidean-ball-maximal/references/near-far-atomic-count-bound.md)
- 已知有理点与质量时，方向并集工具精确合并同点原子，计算仿射秩和熵上界，在 \(k/n\le q_0<1/4\) 下给出有限原子的弱型比上界。独立 Beta 积分用于核对角体积包围。 [R228 远方向与熵](../skills/math-euclidean-ball-maximal/references/far-direction-entropy-budget.md)
- 已知测度由 \(k\) 维仿射平面承载时，同向重复工具计算尺度窗、坏方向体积和弱型比上界。证明对同一平面上的有限正 Borel 测度成立，\(k/n\le3/10\) 时指数趋近 1，比例一致低于 \(1/2\) 时有按比例确定的维数一致上界。一般全维弱型端点仍开放。 [R230 仿射维数上界](../skills/math-euclidean-ball-maximal/references/atomic-affine-dimension-budget.md)

原项目第 226 至 230 轮验证器均已重跑。第 228 轮核对 115 项 Beta 积分、800 项远源包含和 92 个径向区间。第 230 轮核对尺度与投影常数及 1,380 项严格分离。有限实例用于回归，定理范围来自相应证明。

## 来源复核

主归档的 5,417 个 PDF 路径对应 5,395 个 SHA-256 身份，5,394 个有文献索引，1 个登记为写作规范。早期原始项目的 2,632 个身份中有 63 个在主库外，均已有单独登记。OpenAI 的 763 个本机身份全部保留分类。V22 来源保留全局候选状态，已验收项目记录到具体局部构件。 [文献蒸馏与技能复核](literature-distillation.md)
