# Derivation stages

1. Reuse the live, occupied periodic acoustic modes of exact FlatV37 on the
   uniform branch with squared chi magnitude 144. Keep both densities, both
   phases, the centered time step, and the area interaction.
2. Derive the first correction to the exact slow acoustic root. Convert it
   to the phase frequency using the native spatial stencil and centered clock.
3. Derive the quadratic force of the same update for spatially varying live
   fields. Project it to the same acoustic branch with all induced correctors.
4. Put the two coefficients on the same long-wave scale. Prove the native
   residual and control its accumulation before claiming a KdV limit.
5. Audit proofs and assumptions, then precheck a downstream LeanPool port
   if it meets the requested 1,000 qualifying lines.

Providers: C19Core c4cc12f3c6b4e99cc7c6a2ce7bc9d0134d7729b7
(its polarized vector force and exact force derivative);
LeanJeansDerivation 2e951cf3c679f26bfd233023913093be4ff5c7f7
(occupied orbit and centered determinant); LeanBogoliubovDerivation
49bc04b5bfc5b7b417d068f0439aea312151efdf (acoustic_native,
limiting_difference, periodic_root_exact and acoustic_phase_speed).
The near-threshold Bogoliubov dispersion takes a different limit. The
Gross–Pitaevskii carrier density derivative measures a local change of
carrier phase and cannot supply the nonlinear acoustic characteristic.
The exact action and clock are fixed. Pitch is read from neighboring
phases. A frequency correction alone is a linear long-wave result.

## Verified handoffs

- `AcousticCorrection` extracts the correction from the exact coupled determinant.
- `MeasuredDispersion` proves the spatial, temporal and total corrections.
- `SlowCertificate` proves the cubic coefficient is negative and attaches the
  same root to the native density-visible mode family with live regulator response.
- `SlowTimePhase` proves phase convergence for integer elapsed step counts with
  a convergent cubic slow-time readout.
- `QuadraticForce` and `NativeQuadraticStep` prove the exact finite-amplitude
  force split and order-two source of a genuine centered step.
- `ModalProjection` proves a necessary and sufficient condition to solve
  the forced rows at the same periodic slow root.

## Action provenance and open stage

The action is exact FlatV37 with the flat sixth-power well, the directed
weighted C19 area bonds and full-vector regulator spring,
`chi0 = 19`, `B = 1`, and `kappa = 19`. In the used invariant sector
the local populations are `p = |Psi|^2` and `s = |chi|^2`.
The exact force rows are `-(p+s)Psi + conj(chi) D(chi Psi)/361`
and `-(p+3(s-361)^5/19^8)chi + D(chi) + conj(Psi) D(chi Psi)/361`,
where `D` sums twice the native face/edge weight times neighbor minus
site. The native update is `2 current - previous + h^2 force`.
Regime and units are the chosen orbit's native phase and pitch without
an external physical scale.

Canonical workspace snapshot SHA-256, recorded for provenance

- Framework specification `57B5EFB0C7A2121D3C7C0F8BDF1DB5F8D5D82B0E47B166C90DDED42C4A61CB33`
- Framework lock `AA0C54A4ADB7A4CC34732A7F4ED6F0C84DC24C1792CDFC629B66CB1DA963BC76`

Viable scaling must produce both nonzero cubic dispersion and the
quadratic acoustic propagation coefficient in one comoving readout. The
second-order source before projection cannot establish that coefficient.
A two-scale construction must transport both phase and density variables,
resolve the mean and harmonic equations, and obtain uniform control of
the exact centered update. The native mode here is a first variation
around an exact nonlinear orbit, with no established nonlinear KdV
convergence of finite-amplitude data.
