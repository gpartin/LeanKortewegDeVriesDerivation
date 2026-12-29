# LeanKortewegDeVriesDerivation

A long-wave derivation on a prepared occupied axis branch of exact V3.7.
Lean proves cubic dispersion of the slow acoustic mode, the steepening
coefficient as a mixed derivative of the exact phase residual on a moving
profile, and a uniform forced-energy estimate for the frozen live tangent.

The nonlinear slow-time convergence theorem remains open. The numerical
packet screen runs the two live fields and compares them with the derived
KdV coefficients and with two control envelopes.

Run `python3 verify.py` for the Lean build and axiom audit with the pinned
dependencies. Run `python3 examples/kdv_packet_screen.py` with NumPy for
the packet comparison. See [derivation and evidence](DERIVATION.md).

[Support independent mathematical research](https://emergentphysicslab.com/sponsor)
