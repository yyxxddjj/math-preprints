# Finite checks for the examples

These independent checks use Python 3.10 or later and the standard library. Run them from this directory with assertions enabled.

| Command | Test | Expected result |
|---|---|---|
| `python3 exceptional_weights.py` | Type $C_4$ characters and the extra symmetry of the $D_4$ lattice | Dimensions 27 and 4096, with 25 and 601 distinct weights |
| `python3 dwork_counts.py` | Original quintic, mirror torus and two ramified covers | 196 prime-parameter pairs |
| `python3 kummer_surface.py` | Normalized trace, height and geometric Picard number in the Kummer example | 667 primes from 5 through 5000 |

## Character calculation

The first script works in the integral group algebra of the weight lattice. It multiplies each proposed character by the Weyl denominator and compares every coefficient with the alternating Weyl numerator. It also checks the extra isometry on the weight multiset and how it conjugates a single sign change. The final polynomial identities have degree at most three, so four exact evaluations verify each one.

## Point counts

For the quintic, the second script enumerates projective points by their first nonzero coordinate. It independently counts the mirror torus by choosing four nonzero coordinates and recovering the fifth from their product. To pass to the smooth mirror it uses [Pineda Montoya, Lemma 2.1](https://hexagonmath.org/pdf/2612.02079v1#page=12). For the two smooth covers it counts the affine fifth roots and adds the unique point above infinity. The tested equality is the trace consequence of [Pineda Montoya, Theorem A](https://hexagonmath.org/pdf/2612.03725v1#page=3). Every nonzero parameter with fifth power different from one is included at each of the ten primes.

The third script obtains elliptic traces and rational two-torsion counts by enumeration. It uses the Kummer cohomology decomposition to form the normalized degree-four polynomial, tests cyclotomic multiplicities by exact division, and reads the height from the first nonintegral coefficient at a degree-one prime. It also compares the trace with a point count obtained from Frobenius-stable orbits on the quotient and the exceptional lines. For $p=5$ and $11$ the two point counts are $76$ and $232$. Both normalized traces are $10$, yet the heights differ.

The point counts check finite instances of the formulas used in the [paper](../main.tex). Equidistribution and the density statements require the mathematical proofs.
