# 小半径捕获的精确一维预算

对有理原子概率
\[
 P=\sum_iw_i\delta_{a_i}\quad\text{on }\mathbb R
\]
和 \(R>0\)，令 \(A\sim P\)，\(U_R\) 是 \((-R,R)\) 上均匀噪声，
\(Y=A+U_R\)。对每个严格见证区间半径 \(r\le R\)，第 249 和 250
轮给出
\[
 W_R\le1+2\Pr(H)+2\mathbb E\lfloor\log_2T\rfloor,
 \qquad
 W_R\le1+\epsilon+2H(A\mid Y)
 \left(\frac1{\log(1+\epsilon)}+\frac1{\log2}\right),
\]
其中 \(T=P((Y-R,Y+R))/w_A\)，而 \(H\) 表示该开区间还捕获另一
个正质量原子。第一个界使用精确有理数。第二个界用有向有理区间包围熵和
对数，因而仍是严格上界。

在一维，所有捕获集合只在端点 \(a_i\pm R\) 改变。该分割使每个单元上的
捕获质量、\(T\)、\(H\) 和联合密度都恒定。检查器因此完整地积分 R250 的
条件熵，且无需采样或枚举极大函数水平集。

```sh
python3 -B scripts/check_ball_small_radius_captures.py --input examples/ball-small-radius-weighted-line.json
python3 -B scripts/check_ball_small_radius_captures.py --input examples/ball-small-radius-equal-line.json
python3 -B scripts/check_ball_small_radius_captures.py --self-test
```

第二个样例的质量相等，故还输出第 247 轮的
\(1+4L_R\) 透镜界。输入的重复位置会先合并。端点仅是零测集，开区间的
严格性由每个相邻端点之间的中点判定保留。

来源固定为旧项目提交 `7531ab7b304f7b91503e46cdd25424163022e0fe`。
R247--R250 报告 SHA-256 依次为
`b133eef6fa73d580f8356750d717ba40a1fad3e74113a790d3693207791807f6`、
`6c6b3434c6467be2ca01166d9a666775ee18fd68cbae6bff13b0966fbf8de2a8`、
`ea0f7b12b912d6b32944068bfb32c90d4c7f5ed6b89efb9e35b0dd41b05e3e5c` 和
`7ea1a91d93f4a889838fbab82bdc43e63eab83c47a972b28a1a60f6e38b1d9eb`。
原始 R250 核验器 SHA-256 是
`f593bb0f7ccab134a45c6df151d94487605c2e9c5e657e41061b5a4227b9bbf9`。

该工具的结论限于有限一维原子、半径上限 \(R\) 和完整的严格见证并集。
它不计算某个给定阈值的实际水平集，也不推出一般维数的无维弱型端点界。
