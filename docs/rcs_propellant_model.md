# RCS Propellant Consumption Modelling

## 1. Overview

This document presents a summary of the research, calculation
methodology and numerical modelling developed for the Reaction
Control System (RCS) of the Lunar Expedition Hopper.

The objective was to estimate RCS propellant requirements and
model time-dependent propellant consumption throughout the
different mission phases.

## 2. Reference Design Parameters

The following parameters were obtained from the preceding
project work packages.

| Parameter | Value |
| :--- | :--- |
| Propellant | Hydrogen peroxide (H2O2) |
| Thruster type | Monopropellant |
| Specific impulse | 140 s |
| Number of thrusters | 16 |
| Configuration | 4 pods × 4 thrusters |
| Thrust per thruster | 25–50 N |
| Total RCS delta-V budget | 30 m/s |

## 3. Historical Mission Data

The Apollo 11 Lunar Module RCS performance report was
investigated to establish a representative propellant
consumption distribution.

| Parameter | Reported value |
| :--- | ---: |
| Propellant consumed from RCS tanks | 319.3 lb |
| Additional APS interconnect consumption | 69.0 lb |
| Total propellant consumption | 388.3 lb |
| Planned RCS consumption | 253 lb |
| Total thruster operating time | Approx. 1060 s |
| Number of thruster firings | Approx. 12,000 |

Source: NASA Apollo 11 Mission Report, Supplement 5,
Page 7 and Table X.

## 4. Mission Phase Distribution

The historical Apollo mission events were regrouped into
four representative lunar hopper mission phases.

| Hopper mission phase | Apollo events considered | Consumption (lb) | Allocation |
| :--- | :--- | ---: | ---: |
| Checkout and initialization | RCS hotfire 1 and 2 | 15.2 | 3.9% |
| Ascent and take-off stabilization | APS lift-off and interconnect usage | 92.0 | 23.7% |
| Coast and mid-course correction | Undocking, station-keeping, CSI and CDH | 78.8 | 20.3% |
| Descent and landing stabilization | DOI, PDI, TPI and docking | 202.3 | 52.1% |
| **Total** | | **388.3** | **100%** |

The percentage allocation was calculated by dividing the
propellant consumption assigned to each phase by the
total historical consumption.

These percentages were adopted as preliminary modelling
assumptions for the lunar hopper.

## 5. Total RCS Propellant Requirement

The required RCS propellant mass was estimated using
the ideal rocket equation.

**m<sub>RCS</sub> = m<sub>ref</sub> × [exp(ΔV<sub>RCS</sub> / (I<sub>sp,RCS</sub> × g<sub>0</sub>)) − 1]**

Where:

- m_ref: Hopper mass before adding RCS propellant.
- ΔV_RCS: Total RCS delta-V budget.
- Isp_RCS: RCS specific impulse.
- g₀: Standard gravitational acceleration (9.80665 m/s²).

## 6. Time-Dependent Propellant Consumption

The total RCS propellant is distributed across the
mission phases using the derived allocation percentages.

The average mass-flow rate for each phase is:

**ṁ<sub>RCS</sub> = m<sub>phase</sub> / t<sub>phase</sub>**

Propellant consumed during each simulation time step:

**Δm<sub>RCS</sub> = ṁ<sub>RCS</sub> × Δt**

At every time step:

- Cumulative RCS propellant consumption is updated.
- Remaining RCS propellant is reduced accordingly.
- Time and propellant histories are recorded.

The duration of each phase is obtained from the
mission trajectory simulation.

## 7. Python Implementation

Python functions were developed for:

- Phase-wise propellant distribution.
- Average mass-flow calculation.
- Iterative propellant consumption.
- Remaining propellant tracking.
- Time-history generation.

These functions were developed for integration into
the collaborative lunar hopper simulator.

## 8. Model Limitations

The model uses historical Apollo mission data as a
preliminary reference rather than directly simulating
individual RCS thruster firings.

The Apollo event grouping is an engineering assumption
and does not represent an equivalent lunar hopper
flight profile.

Propellant mass flow is assumed constant within each
mission phase.

## 9. Research Reference

D. R. Blevins and L. W. Jenkins,
*Performance of Lunar Module Reaction Control System*,
Apollo 11 Mission Report, Supplement 5,
NASA Manned Spacecraft Center, December 1971.

[NASA Technical Report](https://ntrs.nasa.gov/citations/19720018196)
