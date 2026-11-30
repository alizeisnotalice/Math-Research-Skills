# Reciprocal affine rectangle gate

Source 1. OpenAI, *Finite Instructions and Solenoidal Shear Flows*, physical pp. 5--8 (in particular Theorem 3.2 on p. 6), SHA-256 `0cdc2abd5b1a3d152fe55f7793ccc3f49ec6e7a79d0f5b4893e10c1b2c061e8d`.

The finite interface takes rational, nondegenerate, axis-parallel closed source and target rectangles.  The source family and the target family must each be positively separated; a source may intersect a target.  For a reciprocal positive diagonal branch, the two planar scale factors have product one.  The paper realizes such data by private heights and separated pulses, then proves a positive-neighborhood endpoint statement.

Run `../scripts/check_affine_instruction_gate.py reciprocal_planar <input.json>` before using this finite input.  The checker uses exact rational arithmetic to verify the endpoint rectangle equations, reciprocal scale product, and strict within-family gaps.

This checker is not the realization theorem: it does not build a smooth shear field, check collars or intermediate trajectories, or establish a Navier--Stokes solution or any computational consequence.

## Fixed source

- Physical pp. 5--8, especially Theorem 3.2 on p. 6 and the collar/trajectory argument on pp. 7--8. SHA-256 `0cdc2abd5b1a3d152fe55f7793ccc3f49ec6e7a79d0f5b4893e10c1b2c061e8d`. [Finite Instructions and Solenoidal Shear Flows](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Finite-Instructions-and-Solenoidal-Shear-Flows-September-27-2026/manuscript.pdf)
