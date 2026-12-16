"""Preliminary lunar hopper RCS propellant model.

Adapted from the author's WP4 calculation notes. The original phase
allocation and time-stepping logic are retained. The standalone budget
function, input checks and command-line example are packaging additions.

Reference: Blevins and Jenkins, Performance of Lunar Module Reaction
Control System, Apollo 11 Mission Report, Supplement 5 (1971), Table X.
https://ntrs.nasa.gov/citations/19720018196
"""

import math


def calculate_rcs_propellant(reference_mass_kg, rcs_delta_v_mps=30.0,
                             rcs_isp_s=140.0, g0=9.80665):
    """Estimate the RCS budget using the ideal rocket equation."""
    values = (reference_mass_kg, rcs_delta_v_mps, rcs_isp_s, g0)
    if not all(math.isfinite(value) for value in values):
        raise ValueError("Inputs must be finite.")
    if reference_mass_kg < 0 or rcs_delta_v_mps < 0 or rcs_isp_s <= 0 or g0 <= 0:
        raise ValueError("Mass and delta-V must be nonnegative; Isp and g0 must be positive.")
    return reference_mass_kg * (math.exp(rcs_delta_v_mps / (rcs_isp_s * g0)) - 1.0)


def distribute_rcs_propellant(total_rcs_propellant_kg):
    """Allocate the budget using the adopted Apollo-derived phase fractions."""
    if not math.isfinite(total_rcs_propellant_kg) or total_rcs_propellant_kg < 0:
        raise ValueError("Total RCS propellant must be finite and nonnegative.")
    rcs_phase_fuel = {
        "checkout": total_rcs_propellant_kg * 0.039,
        "ascent": total_rcs_propellant_kg * 0.237,
        "coast": total_rcs_propellant_kg * 0.203,
        "descent": total_rcs_propellant_kg * 0.521,
    }
    return rcs_phase_fuel


def update_rcs_fuel_over_phase(phase_fuel_kg, phase_duration_s, dt_s,
                               rcs_used_kg, rcs_remaining_kg):
    """Integrate constant average mass flow over one mission phase."""
    values = (phase_fuel_kg, phase_duration_s, dt_s, rcs_used_kg, rcs_remaining_kg)
    if not all(math.isfinite(value) for value in values):
        raise ValueError("Inputs must be finite.")
    if phase_duration_s <= 0 or dt_s <= 0 or phase_fuel_kg < 0:
        raise ValueError("Duration and time step must be positive; phase fuel must be nonnegative.")
    if rcs_used_kg < 0 or rcs_remaining_kg < 0 or phase_fuel_kg > rcs_remaining_kg + 1e-10:
        raise ValueError("Invalid propellant state or insufficient remaining propellant.")

    time_s = 0.0
    rcs_flow_kg_s = phase_fuel_kg / phase_duration_s
    time_history = []
    rcs_used_history = []
    rcs_remaining_history = []

    while time_s < phase_duration_s:
        dt_current = min(dt_s, phase_duration_s - time_s)
        rcs_step_kg = rcs_flow_kg_s * dt_current
        rcs_used_kg += rcs_step_kg
        rcs_remaining_kg -= rcs_step_kg
        time_s += dt_current
        time_history.append(time_s)
        rcs_used_history.append(rcs_used_kg)
        rcs_remaining_history.append(rcs_remaining_kg)

    return (rcs_used_kg, rcs_remaining_kg, time_history,
            rcs_used_history, rcs_remaining_history)


def main():
    reference_mass_kg = float(input("Enter vehicle reference mass (kg): "))
    total_rcs_propellant = calculate_rcs_propellant(reference_mass_kg)
    rcs_phase_fuel = distribute_rcs_propellant(total_rcs_propellant)
    print(f"\nTotal RCS budget: {total_rcs_propellant:.4f} kg")
    for phase, fuel in rcs_phase_fuel.items():
        print(f"{phase.capitalize():>10}: {fuel:.4f} kg")

    # Illustrative isolated ascent example from the original WP4 notes.
    # This is not a full mission simulation; checkout has not been consumed.
    ascent_duration = 30.0
    dt_s = 0.1
    rcs_used, rcs_remaining, t, used, remaining = update_rcs_fuel_over_phase(
        rcs_phase_fuel["ascent"], ascent_duration, dt_s, 0.0, total_rcs_propellant
    )
    print("\nIsolated ascent example (30 s, dt = 0.1 s)")
    print(f"Ascent propellant used: {rcs_used:.4f} kg")
    print(f"Remaining total budget: {rcs_remaining:.4f} kg")


if __name__ == "__main__":
    main()
