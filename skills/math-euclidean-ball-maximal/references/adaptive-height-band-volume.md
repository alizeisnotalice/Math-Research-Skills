# 原子欧式球高度带的自适应体积包络

此工具把 `certify_atomic_ball_height_band.py` 的逐盒精确距离包络变成可重复的体积计算。输入是一个有限正原子来源、闭有理坐标盒、归一化阈值 `tau`、可选上帽 `cap` 以及正整数 `max_boxes`。它只处理有限原子来源；它不是一般连续密度或一般 Radon 测度的认证器。

令
\[
H(x)=\sup_{r>0}\frac{\mu(B(x,r))}{r^d}=\omega_d M_B^c\mu(x).
\]
待测集合为 `cap` 存在时的 \(\{\tau<H\leq\mathrm{cap}\}\)，否则为严格水平集 \(\{H>\tau\}\)。开球边界的质量跳跃采用右极限，和已有高度带证书一致；盒之间的公共边界是零 Lebesgue 测度，故不会改变报告的体积区间。

每个待处理盒用原有证书给出 \(L^2\leq H(x)^2\leq U^2\)。有上帽时，`L>tau` 且 `U<=cap` 的盒计入内包，`U<=tau` 或 `L>cap` 的盒计为外包。没有上帽时仅用 `L>tau` 和 `U<=tau`。其余盒按最长边的有理中点二分；在最多 `max_boxes` 个已求值盒的预算内，优先细分体积最大的待定盒。输出的 `volume_lower` 是内包体积，`volume_upper` 是内包加全部未定盒，`unresolved_volume` 是两者之差，均为精确有理数。

若提供 `cover_radius=r`，程序还严格检查 \(\tau r^d\geq\mu(\mathbb R^d)\)，并检查输入盒包含每个原子坐标的 \(r\)-扩张。盒外所有点到每个原子的距离至少 \(r\)，于是 \(H\leq\mu(\mathbb R^d)/r^d\leq\tau\)。此时输出 `scope: whole_space`；未提供该字段时结果只约束输入盒。一个错误的所声明覆盖会被拒绝（退出码 2），而不是被误报为全空间结论。

一维单原子 `mass=1`、`position=0`、`tau=1`、`cap=2` 的目标集合（差一个零测端点）是 \([-1,-1/2]\cup[1/2,1]\)，故其体积恰为 1。`adaptive-height-band-1d-atom-budget-{7,31,127}.json` 分别给出递增预算的独立可检验包络；后两个界不会变宽，且足够细分时严格收窄。

```sh
python3 -B scripts/enclose_ball_height_band_volume.py \
  examples/adaptive-height-band-1d-atom-budget-31.json
```

该输出是严格有限细分证书，不是连续源弱型不等式或任意维一般输入的证明。
