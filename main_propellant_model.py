"""Standalone summary of the Lunar Expedition Hopper WP4 main propellant model.

Functions:
- update_propellant_step(): Calculates propellant consumption
  and updates vehicle mass during a single time step.
- fuel_consumption_simulation(): Repeats the calculation until
  the required burn duration is reached or propellant is depleted.

Usage:
Modify the example input parameters in the main section and
run the program to obtain propellant consumption, remaining
propellant and final vehicle mass.
"""

import math

G0 = 9.81  # Standard gravity [m/s^2], as used in the WP4 notes


def estimate_propellant(final_mass, delta_v, isp):
    """Step 1: estimate the initial propellant requirement [kg]."""
    if final_mass <= 0 or delta_v < 0 or isp <= 0:
        raise ValueError("Invalid rocket-equation inputs.")
    return final_mass * (math.exp(delta_v / (isp * G0)) - 1)


def update_propellant_step(thrust, isp, vehicle_mass, remaining, dt):

    # Input validation
    if thrust < 0 or isp <= 0 or dt <= 0:
        raise ValueError("Invalid engine parameters.")

    if remaining < 0 or remaining >= vehicle_mass:
        raise ValueError("Invalid mass parameters.")

    # Calculate mass flow and propellant consumption
    mass_flow = thrust / (isp * G0)
    consumed = mass_flow * dt

    # Propellant depletion safeguard
    if consumed > remaining:
        consumed = remaining
        dt = consumed / mass_flow

    # Update propellant and vehicle mass
    remaining -= consumed
    vehicle_mass -= consumed

    return dt, consumed, remaining, vehicle_mass

def fuel_consumption_simulation(T_best, I_req, Isp, initial_mass,
                                initial_fuel_mass, dt=0.1, of_ratio=5.5):

    # Input validation
    if min(T_best, I_req, Isp, dt, of_ratio) <= 0:
        raise ValueError("Invalid propulsion parameters.")

    if initial_fuel_mass <= 0 or initial_fuel_mass >= initial_mass:
        raise ValueError("Invalid initial propellant mass.")

    # Required burn duration
    t_burn = I_req / T_best

    # Initial conditions
    time = 0.0
    current_mass = initial_mass
    remaining = initial_fuel_mass
    history = []

    # Propellant mixture fractions
    lox_fraction = of_ratio / (1 + of_ratio)
    lh2_fraction = 1 / (1 + of_ratio)

    while True:

        # Total propellant consumed
        used = initial_fuel_mass - remaining

        # Store simulation results
        history.append({
            "time_s": time,
            "vehicle_mass_kg": current_mass,
            "propellant_used_kg": used,
            "propellant_remaining_kg": remaining,
            "lox_used_kg": used * lox_fraction,
            "lh2_used_kg": used * lh2_fraction,
            "lox_remaining_kg": remaining * lox_fraction,
            "lh2_remaining_kg": remaining * lh2_fraction
        })

        # Stop when the burn ends or propellant is depleted
        if time >= t_burn or remaining <= 0:
            break

        # Calculate the time interval
        dt_current = min(dt, t_burn - time)

        # Calculate consumption and update mass
        elapsed, consumed, remaining, current_mass = update_propellant_step(
            T_best, Isp, current_mass, remaining, dt_current
        )

        # Update time
        time += elapsed

    # Return simulation results
    return {
        "required_burn_time_s": t_burn,
        "actual_burn_time_s": time,
        "mass_flow_kg_s": T_best / (Isp * G0),
        "burn_completed": time >= t_burn,
        "final_state": history[-1],
        "history": history
    }

if __name__ == "__main__":

    # Example simulation inputs
    result = fuel_consumption_simulation(
        T_best=9000.0,
        I_req=90000.0,
        Isp=450.0,
        initial_mass=1000.0,
        initial_fuel_mass=100.0,
        dt=0.1,
        of_ratio=5.5
    )

    final = result["final_state"]

    # Display results
    print("Burn time:", result["actual_burn_time_s"], "s")
    print("Propellant used:", final["propellant_used_kg"], "kg")
    print("Propellant remaining:", final["propellant_remaining_kg"], "kg")
    print("Final vehicle mass:", final["vehicle_mass_kg"], "kg")
