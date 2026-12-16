# Lunar Expedition Hopper

This repository contains my individual engineering contributions
to the Lunar Expedition Hopper project at JMU Würzburg.

## WP1 – Mission Planning and Preliminary Technical Requirements

- [mission_scenarios.md](docs/mission_scenarios.md) — Research-based lunar mission scenarios, transportation distances, mission frequencies and their justification.

- [preliminary_calculations.md](docs/preliminary_calculations.md) — Preliminary delta-V estimation, propellant requirements, terrain elevation corrections and water transportation frequency calculations.

- [propellant_calculator.py](propellant_calculator.py) — Python program for estimating main-engine propellant requirements and LOX/LH2 distribution using ballistic equations and the ideal rocket equation.

## WP2 – Propulsion Subsystem Trade Study

- [propulsion_subsystem_study.md](docs/propulsion_subsystem_study.md) — Summary of literature-based trade studies covering cryogenic tank geometry, material selection, pressure requirements, piping, valves, reference engines and propulsion cycle selection.

## WP4 – Numerical Modelling and Simulation

### Main Propulsion System

- [main_propellant_model.md](docs/main_propellant_model.md) — Methodology for thrust-based propellant consumption, burn duration estimation and continuous vehicle mass updates.

- [main_propellant_model.py](main_propellant_model.py) — Python implementation of time-dependent main propellant consumption, depletion safeguards, vehicle mass updates and individual LOX/LH2 tracking.

### Reaction Control System (RCS)

- [rcs_propellant_model.md](docs/rcs_propellant_model.md) — Analysis of historical Apollo 11 RCS consumption data, derivation of mission-phase propellant distribution and numerical calculation methodology.

- [rcs_propellant_model.py](rcs_propellant_model.py) — Python implementation of RCS propellant estimation, phase-wise distribution and time-dependent consumption modelling.
