# Preliminary Calculations

## 1. Calculation Objective

The primary objective was to determine the required frequency
of water transportation missions by estimating the propellant
consumption of the planned lunar hopper missions and accounting
for crew water requirements.

The calculations also supported preliminary vehicle mass,
propellant tank capacity and propulsion subsystem sizing.

A simplified analytical model was adopted for early-stage
mission feasibility assessment rather than final vehicle sizing.
## 2. Preliminary Design Parameters

Reference values were derived from existing aerospace systems
to establish the preliminary vehicle and payload masses.

| Parameter | Reference | Adopted value |
| :--- | :--- | ---: |
| Hopper dry mass | NASA Morpheus (816.47 kg) | 820 kg |
| Maximum payload | NASA VIPER (~450 kg) | 500 kg |
| RCS delta-V | NASA MARE mission | 10 m/s |

## 3. Propellant Estimation

The main-engine propellant requirement was calculated using
the ideal rocket equation:

**m<sub>p</sub> = m<sub>f</sub> [exp(ΔV / (I<sub>sp</sub> g<sub>0</sub>)) − 1]**

The required delta-V was estimated using simplified ballistic
projectile equations. A preliminary 100% delta-V margin was
adopted with reference to ESA's Margin Philosophy for Science
Assessment Studies (R-DV-12).

### Model Assumptions

- Simplified ballistic trajectory.
- Launch angle of 45 degrees.
- Equal reference take-off and landing elevations.
- Equal take-off and landing delta-V.
- Elevation and RCS corrections calculated separately.
- Continuous vehicle mass variation during powered flight
  is not explicitly modelled.

## 4. Elevation Difference Correction

The additional velocity required to overcome an elevation
difference was estimated using the constant-acceleration equation:

**v<sub>f</sub><sup>2</sup> = v<sub>i</sub><sup>2</sup> + 2ad**

| Parameter | Value |
| :--- | ---: |
| Elevation difference | 2,000 m |
| Lunar gravitational acceleration | 1.623 m/s² |
| Ideal elevation delta-V | 80.57 m/s |
| Preliminary margin | 100% |
| Design elevation delta-V | 161.14 m/s |

The corresponding additional propellant requirement was
calculated separately for missions requiring crater ascent.

## 5. Reaction Control System (RCS)

A preliminary RCS delta-V budget of 10 m/s was adopted
with reference to NASA's MARE lunar lander mission.

**ΔV<sub>RCS</sub> = 10 m/s**

The RCS propellant requirement was calculated separately
and added to the main-engine and elevation-correction
propellant requirements.

## 6. Mission Frequency Analysis

A Python-based propellant estimation tool was developed to calculate
main-engine LOX/LH2 requirements for individual lunar hopper missions.

Outbound and return journeys were evaluated separately, accounting
for travel distance, vehicle dry mass, payload mass and return propellant.

The total round-trip propellant requirement was determined by combining
main-engine consumption with separately calculated elevation and RCS
propellant requirements.

**m<sub>trip,total</sub> = m<sub>main</sub> + m<sub>elevation</sub> + m<sub>RCS</sub>**

### Water Transportation Frequency

The monthly water demand includes the propellant requirements of
Trips 2–5 and crew water consumption.

**m<sub>water,required</sub> = m<sub>prop,Trips 2–5</sub> + m<sub>crew,water</sub>**

The net water delivered per Trip 1 round trip is estimated by
subtracting its own propellant demand.

**m<sub>water,net</sub> = m<sub>water,gross</sub> − m<sub>prop,Trip 1</sub>**

The required transportation frequency is then calculated as:

**N<sub>Trip 1</sub> = m<sub>water,required</sub> / m<sub>water,net</sub>**

### Preliminary Results

| Parameter | Result |
| :--- | ---: |
| Monthly propellant demand (Trips 2–5) | 1,742.49 kg |
| Monthly crew water demand | 600 kg |
| Total monthly water requirement | 2,342.49 kg |
| Gross water transported per round trip | 500 kg |
| Trip 1 propellant consumption | 397.03 kg |
| Net water delivered per round trip | 102.97 kg |
| Required monthly round trips | 23 |

The preliminary analysis indicates that one water transportation
round trip is required approximately every 31 hours.

The water balance assumes idealized water-to-propellant conversion
and does not explicitly account for ISRU conversion losses.

[Python Propellant Calculator](../propellant_calculator.py)

