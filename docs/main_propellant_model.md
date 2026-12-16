# Main Propellant Consumption Model

## 1. Overview

This document presents a summary of the mathematical
modelling, numerical calculation methodology and simulator
code review conducted for the Lunar Expedition Hopper
propulsion subsystem.

The objective was to model time-dependent propellant
consumption, vehicle mass variation and propulsion
performance throughout powered flight.

## 2. Review of the Initial Simulation Approach

The initial simulator estimated the total propellant
requirement using the ideal rocket equation.

A time-dependent calculation approach was proposed to
account for propellant consumption and changing vehicle
mass throughout the engine burn.

This allows updated vehicle mass values to be supplied
to the trajectory and flight dynamics modules at each
simulation time step.

## 3. Module Scope

| Included calculations | External module responsibilities |
| :--- | :--- |
| Propellant mass flow | Trajectory coordinates |
| Propellant consumed | Navigation |
| Remaining propellant | Landing trajectory |
| Vehicle mass variation | Mission range |
| Thrust-to-weight ratio | Guidance |
| Delta-V estimation | Flight dynamics |
| Propulsion feasibility | Trajectory optimization |

## 4. Burn Duration

For a constant selected thrust, burn duration can be
estimated from the required total impulse.

**t<sub>burn</sub> = I<sub>req</sub> / T**

Where:

- I_req: Required total impulse (N·s).
- T: Selected engine thrust (N).
- t_burn: Burn duration (s).

## 5. Effective Engine Performance

Engine throttle and performance losses were considered
in the preliminary propulsion model.

**T<sub>eff</sub> = T × η<sub>throttle</sub>**

**I<sub>sp,eff</sub> = I<sub>sp</sub> × η<sub>loss</sub>**

The corresponding propellant mass-flow rate is:

**ṁ = T<sub>eff</sub> / (I<sub>sp,eff</sub> × g<sub>0</sub>)**

Standard gravitational acceleration is used in the
specific impulse relationship, while lunar gravity
is used for thrust-to-weight calculations.

## 6. Time-Step Selection

A baseline simulation time step of 0.1 seconds was
adopted in the proposed model.

The smaller time step was selected to provide smoother
vehicle mass updates to the trajectory module.

A larger time step of 1 second was considered for
rapid preliminary calculations.

## 7. Iterative Propellant and Vehicle Mass Updates

Propellant consumed during each time step:

**Δm<sub>prop</sub> = ṁ × Δt**

Remaining propellant:

**m<sub>prop,i+1</sub> = m<sub>prop,i</sub> − Δm<sub>prop</sub>**

Updated vehicle mass:

**m<sub>i+1</sub> = m<sub>i</sub> − Δm<sub>prop</sub>**

Updated lunar thrust-to-weight ratio:

**TWR = T<sub>eff</sub> / (m<sub>current</sub> × g<sub>moon</sub>)**

A propellant depletion safeguard limits the calculated
consumption to the available propellant mass.

## 8. Propulsion Calculation Logic

1. Initialize vehicle and propellant mass.
2. Calculate effective thrust and specific impulse.
3. Calculate propellant mass-flow rate.
4. Perform input validity and lift-off capability checks.
5. Calculate propellant consumed during the time step.
6. Apply propellant depletion safeguards.
7. Update remaining propellant and vehicle mass.
8. Recalculate thrust-to-weight ratio.
9. Record time-dependent propulsion states.
10. Supply updated mass to the trajectory module.
11. Repeat until the burn ends or propellant is depleted.

## 9. Post-Burn Performance

The proposed module calculates the following parameters:

- Total propellant consumed.
- Remaining propellant.
- Final vehicle mass.
- Vehicle mass variation.
- Actual burn duration.
- Average propellant mass-flow rate.
- Initial and final thrust-to-weight ratio.
- Exhaust velocity.
- Ideal delta-V associated with the mass change.

The ideal delta-V is calculated using:

**ΔV = I<sub>sp,eff</sub> × g<sub>0</sub> × ln(m<sub>0</sub> / m<sub>f</sub>)**

## 10. Propulsion Feasibility Checks

| Check | Purpose |
| :--- | :--- |
| Input validity | Ensure physically valid parameters |
| Initial TWR > 1 | Verify vertical lift-off capability |
| Propellant sufficiency | Verify completion of the required burn |
| Minimum vehicle mass | Prevent non-physical mass reduction |
| Delta-V sufficiency | Compare calculated and required delta-V, when available |

These checks assess propulsion feasibility rather than
guaranteeing complete mission success.

## 11. Simulation Outputs

The module was designed to provide the following
time-series datasets:

- Vehicle mass versus time.
- Propellant consumed versus time.
- Remaining propellant versus time.
- Propellant mass-flow rate versus time.
- Thrust-to-weight ratio versus time.

Separate LOX and LH2 propellant histories were also
proposed during the simulator code review.

## 12. Research Basis

The preliminary modelling methodology was informed by:

- NASA Glenn Research Center propulsion equations.
- NASA LANDER simulation framework.
- MIT BallisticHop model.

## 13. Scope and Limitations

This document summarizes the individual propulsion
modelling contribution and proposed improvements to
the collaborative lunar hopper simulator.

It does not reproduce the complete simulator or claim
independent development of the trajectory and guidance
modules.

The selected time step and simplified engine performance
model require further numerical verification.
