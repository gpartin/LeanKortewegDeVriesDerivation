# LeanKortewegDeVriesDerivation

A long-wave derivation on a prepared occupied axis branch of exact V3.7.
Lean proves cubic dispersion of the slow acoustic mode, the stationary-current
curvature as a mixed derivative of the exact phase residual on a moving
profile, its negative normalized right-moving steepening coefficient, and
a uniform forced-energy estimate for the frozen live tangent. An independently
linearized Lax comparison matches the native cubic phase after time rescaling.

The nonlinear slow-time convergence theorem remains open. The numerical
packet screen runs the two live fields and compares them with the derived
KdV coefficients and with two control envelopes.

Run `python3 verify.py` for the Lean build and axiom audit with the pinned
dependencies. Run `python3 examples/kdv_packet_screen.py` with NumPy for
the packet comparison. See [derivation and evidence](DERIVATION.md).

[Support independent mathematical research](https://emergentphysicslab.com/sponsor)

## Research preprint

- [Published preprint v1.1](https://doi.org/10.5281/zenodo.25884170), [previous v1.0](https://doi.org/10.5281/zenodo.25767689), and [concept DOI](https://doi.org/10.5281/zenodo.25767688).
- [Manuscript archive](paper/README.md) and [exact owner-verified source](https://github.com/gpartin/LeanKortewegDeVriesDerivation/tree/3cd002aa78d816dd308888ac0a5beabca7ce647e).
- Version 1.1 also records the accepted independent linearized comparison. LeanPool acceptance is not scientific peer review or experimental confirmation.

## Accepted downstream formalization

- [LeanPool #1811](https://github.com/LeanPool/lean-pool/pull/1811), merged January 1, 2027 (UTC).
- [Immutable accepted source](https://github.com/LeanPool/lean-pool/tree/1b61bf97895f000d977ee60a4d340301a28adba7/LeanPool/C19KortewegDeVries) and [owner proof at submission](https://github.com/gpartin/LeanKortewegDeVriesDerivation/tree/5b42ea3a9e1daedccbb44375c7a79a561541055f).
- The historical v1.0 preprint covers dispersion, steepening and the frozen-tangent bound. Version 1.1 adds the accepted linearized Lax comparison with a nonzero native slow-branch witness and positive time rescaling. Full nonlinear KdV convergence remains open; the imported quadratic commutator term is not identified with native nonlinear dynamics. Acceptance is formal mathematical review, not journal peer review or physical validation.
