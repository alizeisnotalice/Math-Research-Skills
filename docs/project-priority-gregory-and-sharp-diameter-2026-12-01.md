# Gregory 余项、锐直径上界与 V22 局部传递

## 欧拉常数

[Gregory 余项](../skills/math-euler-constant-irrationality/references/hasse-dyadic-gregory-remainder.md)用精确有理矩、首一正交多项式和显式尾和包围 \(B\gamma-A\)，并按已约分的 \(A/B\) 输出 \(q\gamma-p\) 的区间。第 47 轮三组原始块在 Python 与 FLINT 的独立复跑中均通过。Gregory 积分的正式版本为 Blagouchine，*Journal of Integer Sequences* 20 (2017)，Article 17.3.8。该版本用于 Gregory 系数，带权 Hasse 矩来自本机第 47 轮推导。 [正式刊本](https://cs.uwaterloo.ca/journals/JIS/VOL20/Blagouchine/blag5.html)

[端点素数带](../skills/math-euler-constant-irrationality/references/hasse-dyadic-prime-band.md)对任意有限阶输入验证所有素数行和整性，在原始系数对上检查整除和剩余类。实际 \(N=384\) 例给出 \(383\mid364233\)、\(210241\bmod383=357\)，并认证 \(0.006725919981<|364233\gamma-210241|<0.006725919982\)。新核验器也复算了 \(N=384,s=2\) 的 102 项输入。实系数的单条对数等式仍需经完整素数行检查才能转入此路线。

## 中心欧式球

[小直径锐阈值](../skills/math-euclidean-ball-maximal/references/diameter-threshold-weak-one.md)给出在每个严格见证的超阈质量核直径不超过查询半径时的最优常数 \(1\)。放宽直径比例到大于 \(1\) 时，每个维数都有二原子严格增益。程序用透镜内的有理子球表示增益，并核对该子球与两个单原子层集的分离。原来的[全半径局部覆盖预算](../skills/math-euclidean-ball-maximal/references/all-scale-local-cover-budget.md)已采用这条更强的单团分支。若相对半径为 \(1/2\) 且截获比例为 \(3/4\)，返回的上界由 \(27/4\) 收紧到 \(4/3\)。

## V22 与归档

对固定稿加入[投影接触点、共同槽与缩放 Lucas 同余的复核](../skills/math-l21-local-to-global-lattice-certificates/references/zq-v22-dependency-audit.md)。展开实际齐次比值与 Lucas 残差的多项式差，在有理例中给出恰好 \(31^3\) 的缩放残差深度。用有理数复算 32 项常数比较，并检查三个标量输入的 \(v_{331}(R)=43\)。这些是原稿中可独立重放的局部传递和比较。全局结论仍有几何、导子与存在输入需要复核，显式 175 变量四次式仍需要对应的 Lean 证明。 [固定 V22](https://github.com/elliotglazer/diophantine-z-q/releases/tag/quartic-175-version-22)

主归档的 5,417 个 PDF 路径和 5,395 个内容身份重新核对，与上次清单一致。
