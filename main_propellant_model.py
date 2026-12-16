"""Main-engine propellant consumption model for a lunar hopper.

Standalone reconstruction of the individual WP4 calculation methodology:
required propellant estimation, burn duration, thrust-based mass flow,
time-step consumption, depletion protection and vehicle mass updates.
The reusable step function accepts the delivered thrust for each interval.
The standalone example assumes constant thrust and specific impulse.
LOX/LH2 bookkeeping and the executable example are portfolio additions.
This is not the complete collaborative trajectory simulator.
"""

import math

G0 = 9.81  # Standard gravity [m/s^2], as used in the WP4 notes


def estimate_propellant(final_mass, delta_v, isp):
    """Estimate the initial main propellant requirement [kg]."""
    if final_mass <= 0 or delta_v < 0 or isp <= 0:
        raise ValueError("Invalid rocket-equation inputs.")
    return final_mass * math.expm1(delta_v / (isp * G0))


def split_propellant(propellant_mass, of_ratio):
    """Return LOX and LH2 masses at a constant oxidizer/fuel mass ratio."""
    return (
        propellant_mass * of_ratio / (1.0 + of_ratio),
        propellant_mass / (1.0 + of_ratio),
    )


def update_propellant_step(thrust, isp, vehicle_mass, remaining, dt=0.1):
    """Advance one interval using the current delivered thrust.

    Returns elapsed time, propellant consumed, remaining propellant,
    and updated vehicle mass. Shortens a powered interval on depletion.
    A zero-thrust coast interval consumes no main propellant.
    """
    values = (thrust, isp, vehicle_mass, remaining, dt)
    if not all(math.isfinite(value) for value in values):
        raise ValueError("Inputs must be finite.")
    if thrust < 0 or isp <= 0 or dt <= 0 or not 0 <= remaining < vehicle_mass:
        raise ValueError("Invalid propulsion step inputs.")

    mass_flow = thrust / (isp * G0)

    # Limit consumption to the available main propellant.
    if mass_flow > 0 and mass_flow * dt >= remaining:
        elapsed = remaining / mass_flow
        consumed = remaining
    else:
        elapsed = dt
        consumed = mass_flow * elapsed

    return elapsed, consumed, remaining - consumed, vehicle_mass - consumed


def fuel_consumption_simulation(T_best, I_req, Isp, initial_mass,
                                initial_fuel_mass, dt=0.1, of_ratio=5.5):
    """Simulate a constant-thrust burn with time-dependent mass updates.

    T_best: selected total delivered thrust [N]
    I_req: required total impulse [N s]
    Isp: engine specific impulse [s]
    initial_mass: initial vehicle mass including propellant [kg]
    initial_fuel_mass: allocated main propellant mass [kg]
    dt: nominal time step [s]
    of_ratio: LOX/LH2 mass ratio [-]
    """
    values = (T_best, I_req, Isp, initial_mass, initial_fuel_mass, dt, of_ratio)
    if not all(math.isfinite(value) for value in values):
        raise ValueError("Inputs must be finite.")
    if min(T_best, I_req, Isp, dt, of_ratio) <= 0:
        raise ValueError("Thrust, impulse, Isp, time step and O/F must be positive.")
    if not 0 < initial_fuel_mass < initial_mass:
        raise ValueError("Propellant mass must be positive and below vehicle mass.")

    # Constant-thrust burn duration and mass-flow rate.
    t_burn = I_req / T_best
    mass_flow = T_best / (Isp * G0)

    time = 0.0
    current_mass = initial_mass
    remaining = initial_fuel_mass
    history = []

    def record_state():
        used = initial_fuel_mass - remaining
        lox_used, lh2_used = split_propellant(used, of_ratio)
        lox_remaining, lh2_remaining = split_propellant(remaining, of_ratio)
        history.append({
            "time_s": time,
            "vehicle_mass_kg": current_mass,
            "propellant_used_kg": used,
            "propellant_remaining_kg": remaining,
            "lox_used_kg": lox_used,
            "lh2_used_kg": lh2_used,
            "lox_remaining_kg": lox_remaining,
            "lh2_remaining_kg": lh2_remaining,
        })

    record_state()

    while time < t_burn and remaining > 0:
        # Shorten the last interval to avoid exceeding the burn duration.
        dt_current = min(dt, t_burn - time)
        elapsed, consumed, remaining, current_mass = update_propellant_step(
            T_best, Isp, current_mass, remaining, dt_current
        )
        time += elapsed
        # Avoid an accumulated floating-point residual at the final interval.
        if math.isclose(time, t_burn, rel_tol=1e-12, abs_tol=0.0):
            time = t_burn
        record_state()

    return {
        "required_burn_time_s": t_burn,
        "actual_burn_time_s": time,
        "mass_flow_kg_s": mass_flow,
        "burn_completed": time >= t_burn,
        "final_state": history[-1],
        "history": history,
    }


if __name__ == "__main__":
    # Illustrative inputs, not final lunar hopper design or flight results.
    result = fuel_consumption_simulation(
        T_best=9000.0,
        I_req=90000.0,
        Isp=450.0,
        initial_mass=1000.0,
        initial_fuel_mass=100.0,
        dt=0.1,
        of_ratio=5.5,
    )
    final = result["final_state"]

    print("Main propellant consumption — illustrative constant-thrust burn")
    print(f"Required burn duration: {result['required_burn_time_s']:.3f} s")
    print(f"Actual burn duration:   {result['actual_burn_time_s']:.3f} s")
    print(f"Mass flow rate:         {result['mass_flow_kg_s']:.4f} kg/s")
    print(f"Propellant consumed:    {final['propellant_used_kg']:.4f} kg")
    print(f"Propellant remaining:   {final['propellant_remaining_kg']:.4f} kg")
    print(f"Final vehicle mass:     {final['vehicle_mass_kg']:.4f} kg")
    print(f"LOX consumed:           {final['lox_used_kg']:.4f} kg")
    print(f"LH2 consumed:           {final['lh2_used_kg']:.4f} kg")
    print(f"Burn completed:         {result['burn_completed']}")
