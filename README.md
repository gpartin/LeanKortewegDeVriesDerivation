# LeanKortewegDeVriesDerivation

An exact V3.7 long-wave result on one prepared, occupied, periodic C19
background with squared regulator magnitude 144. Both fields evolve in the
native centered step. Lean proves that the slow density-visible acoustic
branch has a strictly negative cubic phase correction, using the phase
advance between neighboring sites and the native centered time step.
The correction accumulates to a finite comoving phase on the cubic slow
time scale for the exact linearized mode.

The nonlinear part computes the exact order-two source of the centered
step for arbitrary spatial profiles and gives the forced modal solvability
condition on the same slow branch. The remaining KdV step is to evaluate
that solvability condition on the multiscale quadratic source, including
mean and harmonic correctors, then control a live nonlinear packet
through the slow time interval.

Use the pinned dependencies and run `python3 verify.py` for the build and
axiom audit. See [derivation stages](DERIVATION.md) for the proof boundary.

[Support independent mathematical research](https://emergentphysicslab.com/sponsor)
