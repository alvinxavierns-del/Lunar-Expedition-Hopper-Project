# Main Propellant Consumption Model

## 1. Overview

This document summarizes the main propellant consumption
methodology developed for the Lunar Expedition Hopper
simulation.

The initial simulation estimated the total propellant
consumption using the ideal rocket equation.

Since vehicle mass changes throughout powered flight,
a time-dependent calculation approach was proposed to
update propellant consumption and vehicle mass at each
simulation time step.

## 2. Initial Propellant Requirement

The required propellant mass is initially estimated
using the ideal rocket equation.

**m<sub>prop</sub> = m<sub>f</sub> × [exp(ΔV / (I<sub>sp</sub> × g<sub>0</sub>)) − 1]**

Where:

- m_f: Final vehicle mass (kg).
- ΔV: Required velocity change (m/s).
- Isp: Engine specific impulse (s).
- g₀: Standard gravitational acceleration (9.81 m/s²).

This calculation establishes the initial propellant
requirement but does not describe how the propellant
is consumed throughout the flight.

## 3. Time-Dependent Propellant Consumption

### Step 1 – Determine the Burn Duration

For a constant selected thrust, the burn duration is
calculated from the required total impulse.

**t<sub>burn</sub> = I<sub>req</sub> / T**

Where:

- I_req: Required total impulse (N·s).
- T: Selected total engine thrust (N).

### Step 2 – Calculate Propellant Mass-Flow Rate

The propellant mass-flow rate is calculated using
the delivered engine thrust and specific impulse.

**ṁ = T / (I<sub>sp</sub> × g<sub>0</sub>)**

Standard Earth gravity is used because specific
impulse in seconds is defined using standard gravity,
regardless of the operating environment.

When engine thrust changes, the mass-flow rate is
recalculated using the current delivered thrust.

### Step 3 – Calculate Propellant Consumed per Time Step

A baseline time step of 0.1 seconds was adopted
for the proposed numerical model.

**Δm<sub>prop</sub> = ṁ × Δt**

Substituting the mass-flow equation:

**Δm<sub>prop</sub> = [T / (I<sub>sp</sub> × g<sub>0</sub>)] × Δt**

This gives the propellant consumed during each
simulation interval rather than the entire burn.

During unpowered coast phases, main-engine thrust
and propellant consumption are zero.

### Step 4 – Check Available Propellant

If the calculated propellant consumption exceeds
the remaining propellant, consumption is limited
to the available mass.

The powered burn is terminated when the available
propellant is depleted.

### Step 5 – Update Propellant and Vehicle Mass

Cumulative propellant consumed:

**m<sub>used,i+1</sub> = m<sub>used,i</sub> + Δm<sub>prop</sub>**

Remaining propellant:

**m<sub>remaining,i+1</sub> = m<sub>remaining,i</sub> − Δm<sub>prop</sub>**

Updated vehicle mass:

**m<sub>vehicle,i+1</sub> = m<sub>vehicle,i</sub> − Δm<sub>prop</sub>**

The updated vehicle mass is supplied to the
trajectory module for the subsequent calculation.

### Step 6 – Repeat the Calculation

The calculation is repeated at each simulation
time step until the required burn duration is
completed or the available propellant is depleted.

## 4. Propellant Distribution

For the selected LOX/LH2 propulsion system, individual
oxidizer and fuel consumption can be determined using
the oxidizer-to-fuel mass ratio (O/F).

**Δm<sub>LOX</sub> = Δm<sub>prop</sub> × (O/F) / (1 + O/F)**

**Δm<sub>LH2</sub> = Δm<sub>prop</sub> / (1 + O/F)**

This allows individual LOX and LH2 propellant
consumption and remaining quantities to be tracked.

## 5. Simulation Outputs

- Cumulative main propellant consumed.
- Remaining main propellant.
- Vehicle mass variation.
- Propellant mass-flow rate.
- Time-dependent propellant consumption history.

Separate LOX and LH2 consumption histories were
also proposed during the simulator code review.

## 6. Scope and Limitations

This document summarizes the propulsion calculation
methodology and proposed improvements to the
collaborative simulator.

Trajectory generation and guidance calculations
are handled by separate simulation modules.

## 7. Research Basis

- NASA Glenn Research Center – Rocket propulsion equations.
- NASA LANDER simulation framework.
- MIT BallisticHop model.
