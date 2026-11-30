# Mixed packing and covering in finite binary matroids

*A Counterexample to the Infinite Matroid Packing/Covering Conjecture*,
Lemmas 2.1–2.2, physical PDF pp. 5–6, SHA-256
`320eb5d308aabe2d7ab5d206329aed63091745888f021a77a9ad97d625477b9e`.
[Fixed source PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Counterexample-to-the-Infinite-Matroid-Packing-Covering-Conjecture-September-24-2026/paper.pdf)

## Exact certificate

Let \(A_i\) be a matrix over \(\mathbf F_2\) whose columns represent \(M_i\) on the same labelled set \(E\). If \(r(A_i)=|E|/2\) and its rows have pairwise zero dot products, including with themselves, the row space is its orthogonal complement. Orthogonal row spaces represent dual matroids on the same labels. In fact, writing one basis block as \([I\mid D]\) gives an orthogonal representation \([D^\top\mid I]\); a column basis on either side corresponds to its complementary basis on the other. Thus these tests certify \(M_i=M_i^*\).

Write \(E=P\sqcup C\), with \(S_0,S_1\subseteq P\) disjoint and \(r_i(S_i)=r_i(P)\). Let \(I_0,I_1\subseteq C\) cover \(C\) and satisfy
\[
r_i(P\cup I_i)-r_i(P)=|I_i|.
\]
The rank difference is the contraction rank in \(M_i/P\). Self-duality gives
\(M_i/P=(M_i|C)^*\), so \(T_i=C\setminus I_i\) spans \(M_i|C\) and \(T_0\cap T_1=\varnothing\). Since \(S_i\) spans \(P\) and \(T_i\) spans \(C\), \(S_i\cup T_i\) spans \(E\). The two output sets \(E\setminus(S_i\cup T_i)\) are independent by self-duality, and their union is \(E\). The implementation separately checks the output ranks and the union.

## Inputs and scope

- `ground_size` is the number of columns, possibly zero. `matrices` contains two binary matrices. Extra dependent rows are allowed.
- `packing_side` gives \(P\) as distinct column indices. `spanning_sets` lists \((S_0,S_1)\), and `contraction_sets` lists \((I_0,I_1)\).
- All ranks are computed by XOR elimination. Self-duality and the given rank gates apply to these represented matroids. The tool verifies a supplied partition and does not search for it. The infinite counterexample uses maximal extension, an ultrafilter and ordinal descent beyond this finite calculation.
