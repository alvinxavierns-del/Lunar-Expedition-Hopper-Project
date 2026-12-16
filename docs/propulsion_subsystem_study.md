# Propulsion Subsystem – Literature Review and Trade Study

## 1. Overview

This document presents a condensed summary of the literature
review and preliminary propulsion subsystem study conducted
as part of the Lunar Expedition Hopper project at
Julius-Maximilians-Universität Würzburg.

The study evaluated existing aerospace technologies, published
research and engineering guidelines to establish a preliminary
LOX/LH2 propulsion subsystem architecture.

Only the key research findings, engineering trade-offs and
selection criteria are presented here.

## 2. Propellant Tank Geometry

Five tank configurations were evaluated based on structural
efficiency, stress distribution and packaging constraints.

| Tank geometry | Advantages | Limitations |
| :--- | :--- | :--- |
| Cubical | High packaging efficiency | Stress concentrations and increased structural mass |
| Cylindrical with flat ends | Good packaging efficiency | Stress concentrations at end connections |
| Cylindrical with hemispherical ends | Balance of structural and packaging efficiency | Local stresses at shell-to-end-cap transitions |
| Spherical | Uniform pressure distribution | Poor packaging efficiency |
| Elliptical/conformal | Packaging flexibility | Increased wall thickness and structural mass |

### Literature Findings

A comparative cryogenic hydrogen tank study reported the
following effective volume utilization under common
installation and pressure constraints.

| Tank geometry | Effective volume utilization |
| :--- | ---: |
| Cubical | 55% |
| Cylindrical with hemispherical ends | 68.4% |
| Spherical | 49% |

**Preliminary selection:** Cylindrical tanks with hemispherical
ends, balancing structural and packaging efficiency.

## 3. Tank Material Trade Study

Candidate materials were investigated based on density,
yield strength, specific yield strength, cryogenic
compatibility and aerospace applications.

| Material | Density (g/cm³) | Yield strength (MPa) | Specific yield strength (MPa/(g/cm³)) |
| :--- | ---: | ---: | ---: |
| Aluminium 2219-T87 | 2.84 | 393 | 138 |
| Aluminium-Lithium 2195-T8 | 2.72 | 517 | 190 |
| Aluminium-Lithium 2050-T852 | 2.71 | >441 | >163 |
| Stainless steel 316L | 8.00 | 290 | 36 |

### Key Findings

- **2219-T87:** Established cryogenic tank applications,
  good weldability and fracture toughness.
- **2195-T8:** High specific yield strength and Space
  Shuttle External Tank heritage.
- **2050-T852:** Potential lightweight structural material
  with limited identified rocket-tank heritage in this temper.
- **316L:** Cryogenic compatibility and manufacturing
  advantages, with a higher density penalty.

## 4. Preliminary Sizing Methodology

Analytical methods were investigated to estimate:

- Pressure-vessel wall thickness.
- Propellant feed-system pressure requirements.
- Propellant mass flow and pipe cross-sectional area.

The study considered tank geometry, internal pressure,
allowable material stress and feed-system pressure losses.

## 5. Propellant Management Architecture

The functional requirements of cryogenic piping and valves
were investigated with reference to NASA propulsion system
design and cryogenic safety guidelines.

| Line | Primary function |
| :--- | :--- |
| Main feed | Propellant supply to the engine |
| Fill | External refuelling |
| Drain | Removal of residual propellant |
| Vent | Controlled tank venting |
| Pressurization | Tank pressure management |
| Purge | Removal of residual propellant and contamination |
| Relief | Overpressure protection |

### Preliminary Piping Material

ASTM A312 TP 304L or 316L stainless steel, with Schedule
5S and 10S considered for cryogenic feed lines.

Final pipe dimensions depend on the selected engine,
mass flow rate and operating conditions.

## 6. Reference Propulsion Systems

Existing LOX/LH2 propulsion systems were investigated
to assess engine performance, throttling capability
and feed-system architectures.

| Engine reference | Feed system | Thrust (kN) | Specific impulse (s) |
| :--- | :--- | ---: | ---: |
| CECE | Expander cycle | ~5.9–103.2 | ~451 |
| TR202 | Closed expander cycle | 7.1–38.8 | 436–453 |
| Small LOX/LH2 pump-fed engine | Expander cycle | ~9.8 | — |
| Small LOX/LH2 pressure-fed engine | Pressure-fed | ~6.9 | 441 |
| Pulsar LOX/LH2 engine | Pressure-fed reference | 10–15 | 430 |

CECE performance values were partly estimated using
RL10A-4-2 reference data.

These engines were investigated as technical references
rather than directly selected for the lunar hopper.

## 7. Feed-System and Engine-Cycle Trade Study

| Architecture | Advantages | Limitations |
| :--- | :--- | :--- |
| Pressure-fed | Simplicity and reliability | Higher tank pressure requirements |
| Gas-generator cycle | Suitable for higher-thrust applications | Additional hardware and lower efficiency than closed cycles |
| Closed expander cycle | Efficient propellant utilization | Limited available turbine power |
| Expander-bleed cycle | Alternative expander architecture | Specific impulse losses |

**Preferred architecture:** Closed expander cycle.

A pressure-fed system was retained as an alternative
for lower-thrust applications. The final architecture
depends on the selected engine.

## 8. Main Research Sources

| Research source | Engineering application |
| :--- | :--- |
| Structural Design and Assessment of Cryogenic Hydrogen Storage Tanks for Aircraft | Tank geometry comparison |
| NASA – Spherical Cryogenic Hydrogen Tank Preliminary Design Trade Studies | Structural trade-offs |
| Modelling and Designing Cryogenic Hydrogen Tanks for Future Aircraft Applications | Cryogenic tank design |
| NASA SP-125 – Design of Liquid Propellant Rocket Engines | Propulsion system architecture |
| NASA KSC-STD-Z-0009 | Cryogenic piping and safety guidance |
| CECE – Expanding the Envelope of Deep Throttling Technology | Engine performance and throttling |
| Northrop Grumman TR202 LOX/LH2 Engine Technology Project | Lunar descent propulsion |
| LOX/LH2 Propulsion System for Launch Vehicle Upper Stage | Pressure-fed and pump-fed comparison |

## 9. Scope and Limitations

This document summarizes the literature-based engineering
assessment and preliminary design considerations.

Published numerical results are retained as reference data.
The proposed configurations represent conceptual design
choices rather than manufactured, tested or flight-qualified
hardware.
