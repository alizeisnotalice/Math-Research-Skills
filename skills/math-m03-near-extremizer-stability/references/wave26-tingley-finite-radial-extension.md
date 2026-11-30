# Finite exact certificate for supplied cube-shell isometries

**Source.** OpenAI, *A positive solution to Tingley’s problem*, Section 6, PDF physical p. 9; SHA-256 `6b4ae2372e8f56539f55cd0678357248520fc7b7b095b1812690968f68e6f6ae`.

## Finite contract

`scripts/check_finite_radial_extension.py` accepts a complete supplied correspondence on the finite
cube shell
\[
  Q_d=\{-1,0,1\}^d\setminus\{0\},\qquad \|x\|_\infty=1,
\]
and a finite list of rational points of the \(\ell_\infty^d\) unit ball.  It checks, using exact
`Fraction` arithmetic, that the correspondence is a bijective shell isometry, preserves antipodes,
and agrees on every supplied shell point with the signed-coordinate linear map reconstructed from
the images of the coordinate units.  It then checks that this *specified* linear map preserves all
pairwise distances and midpoints on the supplied ball points.

For example:

```sh
python3 scripts/check_finite_radial_extension.py \
  --input examples/tingley-cube-shell-positive.json
```

## Precise relation to the source

Physical p. 9 defines the radial candidate \(T(rx)=r f(x)\) after the preceding argument has
already established every-radius distance preservation for a **surjective isometry of the entire
unit sphere**; it then obtains real linearity from the midpoint-reflection argument.  The script is
only an exact finite audit of supplied \(\ell_\infty\)-cube data whose proposed extension is already
forced to be signed-coordinate.  It neither derives a sphere isometry from finite samples nor
establishes Tingley’s theorem, a functorial extension principle, or an extension for arbitrary
Banach spaces.

## Rejection conditions

The script rejects incomplete shells, duplicate images, a failed pairwise distance or antipode
test, non-signed-coordinate coordinate-unit images, disagreement with the reconstructed map, or
ball points outside the unit ball.  A rejection is a certificate about the provided finite datum,
not a counterexample to the paper.

## Fixed source

- Physical p. 9, Section 6, “The linear extension”; locally rehashed as
  `6b4ae2372e8f56539f55cd0678357248520fc7b7b095b1812690968f68e6f6ae`.
