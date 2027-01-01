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

## Stationary phase follow-up

The two-phase homogeneous calculation uses squared amplitudes `a=|Psi|²` and
`b=|chi|²`. Let `D(w)=2(1-cos(h*w))/h²` and
`L(k)=24(1-cos k)`. Per site, twice the native action evaluated on plane
phases is

```text
a D(wPsi) + b D(wChi)
- a²/2 - a b - (b-361)^6/(2*19^8)
- b L(kChi) - a b L(kPsi+kChi)/361.
```

The two derivatives with respect to populations recover the exact force rates
in C19Core's polarized history theorem. The stationary density matrix has
diagonal entries 1 and the chi well slope and off-diagonals 1. Its inverse
gives the leading live density response in the slow characteristic
direction. The determinant of the phase Hessian recovers the existing
two-field acoustic polynomial exactly. The cubic action jet along the slow
null direction is strictly positive at the occupied seed. Second- and third-order density coefficients cancel from the cubic
stationary restriction.

For an independent numerical check in native phase units, the slow speed
is about 0.62212, the ratio of regulator to matter phase-gradient variation
is about -0.19568, and the third directional derivative of the stationary
phase jet is about 566.895 with matter phase-gradient variation set to one.
The corresponding magnitude after dividing by twice the sound speed times
the phase inertia is about 0.26769. These numbers are diagnostic renderings
of the homogeneous modulation calculation. The certified sign does not
assume any of these decimal values.

The first remaining bridge is from this homogeneous stationary phase jet to
the order-two forced rows of a nonuniform moving packet. The target is a
conservative modulation law for both native phase currents, the mean and
second harmonic equations on the same live orbit, and control of the
difference between the resulting modulation ansatz and the exact native
centered history over scaled time. The published checkpoint proves the linear cubic phase limit and the
finite-pitch forced modal solvability test. Nonlinear convergence remains
open.

`PhaseBalance` proves separate local time-link balances for Ψ and χ in
the exact centered update. The same reciprocal area current enters
both balances, and the direct χ spring supplies an additional current.
Reversing the directed bonds cancels both global flux sums on a finite
lattice. The plane phase currents recover derivatives of the exact
temporal and spatial symbols used in the stationary action. Passing
from these exact balances to a uniform nonlinear modulation law for
traveling packets remains the open step.

## Traveling packet checkpoint

The moving chart uses the occupied carrier clock with native centered step
and the neighboring axis phase difference. The matter and regulator
amplitudes vary together along the slow prepared direction.
`PacketCurrents` evaluates the bond current on the actual two endpoints
and derives the combined C19 face and edge weight. `PacketSteepening`
solves both radial responses through second order. `PacketProjection`
compares the moving profile's proposed next layer to the actual native
centered advance. Its mixed amplitude and gradient derivative is
strictly positive in the slow interval and is half the stationary cubic
action derivative. In the right-moving spatial phase-gradient convention,
the normalized steepening coefficient is negative. The independent
measured cubic frequency coefficient sets the linear dispersion term.

`PacketTangentEnergy` proves a conserved, coercive half-step energy on
the full axis symbol band [0,24]. Its forcing estimate accumulates the
norm of the row defect linearly in energy amplitude. The zero-pitch
constant phase remains free. The estimate holds on the native
four-row tangent of the same homogeneous occupied orbit.

A reproducible numerical screen of exact axis-invariant V3.7 evolution
compared the same well-prepared profile to nonlinear KdV at slow time
0.3 and to two controls. The launch uses the same derived first and
second radial responses for both live fields and fixes the
phase-gradient profile independently of the KdV integration.

| Axis cells | Native steps | Matter KdV RMS error | Dispersion only RMS error | Reversed steepening RMS error |
| ---: | ---: | ---: | ---: | ---: |
| 64 | 6,024 | 0.0013193 | 0.028341 | 0.056898 |
| 96 | 20,331 | 0.0007014 | 0.028624 | 0.057210 |
| 128 | 48,191 | 0.0002307 | 0.028476 | 0.057081 |
| 160 | 94,123 | 0.0002181 | 0.028521 | 0.057127 |
| 192 | 162,644 | 0.0001734 | 0.028501 | 0.057109 |

This is a weak-amplitude, long-wavelength limit at fixed native tick on
the chosen orbit. The measured quantities are neighboring phase
differences and total elapsed phase ticks. No SI conversion is involved.

The nonlinear convergence gate remains open. The conservative tangent
bound removes exponential amplification in the frozen linear error
equation. To transfer it to an actual packet, one needs the full smooth
traveling-profile residual, including the radial and other acoustic
components, and a moving energy estimate with a uniformly summable
nonlinear forcing on the inverse-cubic time interval. The numerical
screen tests a finite family and gives no uniform estimate.

Relevant mathematical precedent includes Gaison, Moskow, Wright and
Zhang, Approximation of Polyatomic FPU Lattices by KdV Equations,
https://doi.org/10.1137/130941638. That argument uses an FPU lattice and
supplies a model for the long-time estimate. It is outside the V3.7
proof dependency chain.

### Independent linearized Lax comparison (partial)

`TauCetiLinearizedLax` compares the already derived native signed cubic phase limit with
Tau Ceti's independently defined `KdV.laxL` and `KdV.laxB` (Lean 4.37.0, commit
`8da081f38942c3b2b4930ac863f772106d6ef9d8`). The reference harmonic reconstructed
from the native phase has a time derivative equal to the imported Lax commutator's
zero-amplitude linearization multiplied by the positive native rescaling `-cubicFrequency`.
The explicit nonzero slow branch and quadrature are checked, and the quadratic term of the
imported commutator is separately displayed. This does not derive nonlinear KdV or
isospectrality; the native finite-amplitude convergence gap remains open.

## Accepted LeanPool scope and precise coefficient provenance

LeanPool #1811 merged on January 1, 2027 UTC, at `1b61bf97895f000d977ee60a4d340301a28adba7`.
The accepted `native_projected_steepening` identifies the mixed phase-defect derivative with `currentCurvature`; `native_slow_steepening_nonzero` proves that derivative is positive throughout `slowBand`.
The negative normalized steepening coefficient is a separate expression: `-currentCurvature / (velocity * slowInertia)` in the right-moving convention. The Lax comparison is linearized and requires the native time rescaling. No full nonlinear convergence or isospectrality follows.
The existing preprint DOI 10.5281/zenodo.25767689 describes the earlier coefficient and frozen-tangent checkpoint; the later Lax comparison is in pinned owner revision `5b42ea3a9e1daedccbb44375c7a79a561541055f`.
The maintainer revision of the submitted port changed only card/formalization metadata; no proposed later action refactor was merged.
