# 消对数谐和输出格与有理网格修正

当输入是支撑于 (2le nle M+1) 的整数权重，且所有素数对数行都消去时，使用 `scripts/check_harmonic_output_image.py` 构造或核对有限输出对

\[
 B=\sum_n a_n,\qquad A=\sum_n a_nH_{n-1}.
\]

第 56 轮给出的完整像是

\[
 \mathbb Z\times (D^*)^{-1}\mathbb Z,
 \qquad D^*=\begin{cases}
 \operatorname{lcm}(1,\ldots,M)/2,&M\text{ 是二的幂且 }M+1\text{ 为素数},\\
 \operatorname{lcm}(1,\ldots,M),&\text{其余情形}.
 \end{cases}
\]

这里的例外是实际的终端 Fermat 型素数情形。脚本按这个 (D^*) 构造，并把普通 lcm 与实际输出格分开报告。

`lift` 需要格点 (Ain(D^*)^{-1}\mathbb Z) 和整数 (B)。它从 (2e_2-e_4) 的端点列和各素数幂的零端点列开始下降清除，最后用两个基列关闭 (1/420) 余量。输出包含原系数的最大绝对值、(\ell^1) 和非零坐标数，并重新检查每条素数对数行。它是给定有限格点的显式构造。

`nearest` 接受一个严格有理区间及端点系数 (B)，在区间内稳定选择 nearest、lower 或 upper 格点，然后构造对应的 (A)。输出 (B\,[\ell,u]-A) 的精确区间。两端同号只认证这个有限线性形式不为零。它不认证欧拉常数无理性，也不保证一列构造的约分后分母乘误差趋零。

```sh
python3 -B scripts/check_harmonic_output_image.py --input examples/harmonic-output-image-regular.json
python3 -B scripts/check_harmonic_output_image.py --input examples/harmonic-output-image-fermat-terminal.json
python3 -B scripts/check_harmonic_output_image.py --input examples/harmonic-output-image-gamma-nearest.json
```

本工具采用本机欧拉常数项目第 55、56 轮。已重放的原始材料如下。

| 文件 | SHA-256 |
| --- | --- |
| `rounds/055.md` | `e7d42d8871e35ad2219b5a4cd14cd9a4e401a2bdb283329da0246c187aacac63` |
| `rounds/056.md` | `d71c800b8b33a2561c4b9e5f89f803b40278530d527fb060ace187c9603593a6` |
| `proofs/harmonic-output-image.md` | `ce172b755923be4603d8d30fadf1276f1d6b240eab8cc709a8628c68b941accc` |
| `computation/formal/harmonic_output_image.py` | `237f5905019c01c686397d6e16f2b7aeaf552cb34823de185d47cadec24e5a1d` |
| `computation/formal/harmonic_output_image.json` | `ab76428bdb1b69ecf14b12c6c12e4639518ccd4555891a7da793e457019764d0` |

第 55 轮的单素数幂修正给出朝指定方向清除分母的正列，其总移动量很小。第 56 轮的完整像构造提供这里的精确格点实现。两者都只处理有限算术输出。
