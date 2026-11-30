# Hard-core cube occupancy-energy ledger

Source: OpenAI, *Bose–Einstein condensation at positive temperature in the dilute hard-sphere gas*, SHA-256 `262afaeb37eec4bcdfe82b0db97ed6e3042944565abf8eacffffa892cf8dcefb`, physical p. 8, Lemma 3.1 and equations (3.1)–(3.2). [Pinned manuscript](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Bose-Einstein-condensation-at-positive-temperature-in-the-dilute-hard-sphere-gas-October-5-2026/positive-temperature-hard-spheres.pdf)

For a cube of side \(l\), exclusion radius \(r\), and a hard-core form function satisfying the source’s zero-extension and slicing hypotheses, Lemma 3.1 has constant \(c_{\rm cube}=1/(64\sqrt3)\).  If a supplied finite occupancy law has cell counts \(n_v\), it therefore requires the lower-bound coefficient

\[
  \frac{r}{192l^3}\,\mathbb E\!\sum_v n_v(n_v-1)
\]

in front of \(\sqrt3\).  The factor \(n_v(n_v-1)\) counts ordered pairs.  The checker uses exact rational arithmetic for that expectation and verifies a supplied conservative coefficient.

```sh
python3 -B scripts/check_hardcore_cube_occupancy_energy.py examples/hardcore-cube-occupancy-positive.json
python3 -B scripts/check_hardcore_cube_occupancy_energy.py examples/hardcore-cube-occupancy-rejected.json
```

The positive example has ordered-pair expectation one and produces \(\sqrt3/1536\). The rejection example claims a larger coefficient. The tool does not establish the Sobolev form-domain condition, the hard-core vanishing condition, a kinetic-energy expectation, a canonical Gibbs state, or Bose condensation.
