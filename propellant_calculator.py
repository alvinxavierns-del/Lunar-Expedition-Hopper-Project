
"""
Lunar Hopper Propellant Calculator (Simplified)
Quick preliminary sizing for lunar transport missions

Uses fixed assumptions:
- Propellant: LOX/LH₂
- Isp: 453 seconds
- O/F mixture ratio: 5.5
- Lunar gravity: 1.62 m/s²
- Earth gravity: 9.80665 m/s²
"""

import math
from enum import Enum
from dataclasses import dataclass


class CargoType(Enum):
    """Cargo classification for mission margin factors"""
    NORMAL = ("Normal Cargo", 1)
    HUMAN = ("Human Transport", 1.5)
    EXPLORATION = ("Long Exploration", 2.50)
    ROUGH_TERRAIN = ("Rough/Uncertain Terrain", 3.00)

    @property
    def name_str(self) -> str:
        return self.value[0]

    @property
    def margin_factor(self) -> float:
        return self.value[1]


@dataclass
class MissionResult:
    """Output results from propellant calculation"""
    distance_km: float
    elevation_gain_m: float
    cargo_type_name: str
    payload_mass_kg: float
    dry_mass_kg: float
    delta_v_horizontal: float
    delta_v_vertical: float
    delta_v_ideal: float
    margin_factor: float
    delta_v_design: float
    final_mass_kg: float
    propellant_mass_kg: float
    lox_mass_kg: float
    lh2_mass_kg: float
    initial_wet_mass_kg: float


class LunarHopperCalculator:
    """Calculator for lunar hopper propellant requirements"""

    # Fixed constants and assumptions
    LUNAR_GRAVITY = 1.62  # m/s²
    EARTH_GRAVITY = 9.80665  # m/s²
    ISP_SECONDS = 453  # seconds
    O_F_RATIO = 5.5  # Oxidizer-to-Fuel ratio for LOX/LH₂

    def __init__(self):
        pass

    def parse_cargo_type(self, user_input: str) -> CargoType:
        """Parse cargo type from user input (number or string)"""
        user_input = user_input.lower().strip()

        # Try numeric input first
        try:
            choice = int(user_input)
            if choice == 1:
                return CargoType.NORMAL
            elif choice == 2:
                return CargoType.HUMAN
            elif choice == 3:
                return CargoType.EXPLORATION
            elif choice == 4:
                return CargoType.ROUGH_TERRAIN
            else:
                raise ValueError()
        except ValueError:
            pass

        # Try string input
        if "normal" in user_input:
            return CargoType.NORMAL
        elif "human" in user_input:
            return CargoType.HUMAN
        elif "exploration" in user_input or "long" in user_input:
            return CargoType.EXPLORATION
        elif "rough" in user_input or "uncertain" in user_input or "terrain" in user_input:
            return CargoType.ROUGH_TERRAIN

        raise ValueError("Invalid cargo type")

    def get_distance_km(self) -> float:
        """Prompt user for transport distance in km"""
        while True:
            try:
                value = float(input("Enter transport distance in km: "))
                if value < 0:
                    print("❌ Distance must be non-negative. Please try again.")
                    continue
                return value
            except ValueError:
                print("❌ Invalid input. Please enter a valid number.")

    def get_elevation_gain_m(self) -> float:
        """Prompt user for elevation gain in m"""
        while True:
            try:
                value = float(input("Enter elevation gain in m (0 for flat/downhill): "))
                if value < 0:
                    print("❌ Elevation gain must be non-negative. Please try again.")
                    continue
                return value
            except ValueError:
                print("❌ Invalid input. Please enter a valid number.")

    def get_cargo_type(self) -> CargoType:
        """Prompt user to choose cargo type"""
        print("\nSelect cargo type:")
        print("  1 = Normal Cargo")
        print("  2 = Human Transport")
        print("  3 = Long Exploration")
        print("  4 = Rough/Uncertain Terrain")

        while True:
            user_input = input("Enter cargo type (1-4 or name): ")
            try:
                return self.parse_cargo_type(user_input)
            except ValueError:
                print("❌ Invalid cargo type. Please enter 1-4 or a cargo type name.")

    def get_payload_mass_kg(self) -> float:
        """Prompt user for payload mass in kg"""
        while True:
            try:
                value = float(input("Enter payload mass in kg: "))
                if value < 0:
                    print("❌ Payload mass must be non-negative. Please try again.")
                    continue
                return value
            except ValueError:
                print("❌ Invalid input. Please enter a valid number.")

    def get_dry_mass_kg(self) -> float:
        """Prompt user for hopper dry mass in kg"""
        while True:
            try:
                value = float(input("Enter hopper dry mass without payload and propellant in kg: "))
                if value <= 0:
                    print("❌ Dry mass must be positive. Please try again.")
                    continue
                return value
            except ValueError:
                print("❌ Invalid input. Please enter a valid number.")

    def get_all_inputs(self) -> tuple:
        """Interactively collect all mission parameters from user"""
        print("\n" + "="*60)
        print("LUNAR HOPPER PROPELLANT CALCULATOR")
        print("="*60)
        print("Fixed assumptions: LOX/LH₂ propellant, Isp = 453s, O/F = 5.5\n")

        distance_km = self.get_distance_km()
        elevation_gain_m = self.get_elevation_gain_m()
        cargo_type = self.get_cargo_type()
        payload_mass_kg = self.get_payload_mass_kg()
        dry_mass_kg = self.get_dry_mass_kg()

        return distance_km, elevation_gain_m, cargo_type, payload_mass_kg, dry_mass_kg

    def calculate(self, distance_km: float, elevation_gain_m: float, cargo_type: CargoType,
                  payload_mass_kg: float, dry_mass_kg: float) -> MissionResult:
        """Calculate propellant requirements based on mission parameters"""

        # Step 1: Convert distance to meters
        r_m = distance_km * 1000

        # Step 2: Calculate horizontal Delta-V
        delta_v_horizontal = math.sqrt(r_m * self.LUNAR_GRAVITY)

        # Step 3: Calculate vertical Delta-V
        if elevation_gain_m > 0:
            delta_v_vertical = math.sqrt(2 * self.LUNAR_GRAVITY * elevation_gain_m)
        else:
            delta_v_vertical = 0

        # Step 4: Calculate ideal Delta-V
        delta_v_ideal = delta_v_horizontal + delta_v_vertical

        # Step 5: Get margin factor from cargo type
        margin_factor = cargo_type.margin_factor

        # Step 6: Calculate design Delta-V
        delta_v_design = delta_v_ideal * (1 + margin_factor)

        # Step 7: Calculate exhaust velocity
        v_e = self.ISP_SECONDS * self.EARTH_GRAVITY

        # Step 8: Calculate final mass after burn
        m_f = dry_mass_kg + payload_mass_kg

        # Step 9: Calculate propellant mass using rocket equation
        mass_ratio = math.exp(delta_v_design / v_e)
        m_p = m_f * (mass_ratio - 1)

        # Step 10: Calculate initial wet mass
        m_0 = m_f + m_p

        # Step 11: Split propellant into LOX and LH₂
        m_lox = m_p * self.O_F_RATIO / (self.O_F_RATIO + 1)
        m_lh2 = m_p / (self.O_F_RATIO + 1)

        return MissionResult(
            distance_km=distance_km,
            elevation_gain_m=elevation_gain_m,
            cargo_type_name=cargo_type.name_str,
            payload_mass_kg=payload_mass_kg,
            dry_mass_kg=dry_mass_kg,
            delta_v_horizontal=delta_v_horizontal,
            delta_v_vertical=delta_v_vertical,
            delta_v_ideal=delta_v_ideal,
            margin_factor=margin_factor,
            delta_v_design=delta_v_design,
            final_mass_kg=m_f,
            propellant_mass_kg=m_p,
            lox_mass_kg=m_lox,
            lh2_mass_kg=m_lh2,
            initial_wet_mass_kg=m_0
        )

    def print_result(self, result: MissionResult):
        """Print mission result in formatted table"""

        print("\n" + "="*70)
        print("MISSION CALCULATION RESULTS")
        print("="*70 + "\n")

        print(f"Distance:                      {result.distance_km:.2f} km")
        print(f"Elevation gain:                {result.elevation_gain_m:.2f} m")
        print(f"Cargo type:                    {result.cargo_type_name}")
        print(f"Payload mass:                  {result.payload_mass_kg:.2f} kg")
        print(f"Dry mass (no payload/prop):    {result.dry_mass_kg:.2f} kg")
        print()
        print(f"Horizontal Delta-V:            {result.delta_v_horizontal:.2f} m/s")
        print(f"Vertical Delta-V:              {result.delta_v_vertical:.2f} m/s")
        print(f"Ideal Delta-V (no margin):     {result.delta_v_ideal:.2f} m/s")
        print(f"Margin factor used:            {result.margin_factor:.2f} ({result.margin_factor*100:.0f}%)")
        print(f"Design Delta-V (with margin):  {result.delta_v_design:.2f} m/s")
        print()
        print(f"Final mass after burn:         {result.final_mass_kg:.2f} kg")
        print(f"Total propellant required:     {result.propellant_mass_kg:.2f} kg")
        print(f"  LOX (oxidizer):              {result.lox_mass_kg:.2f} kg")
        print(f"  LH₂ (fuel):                  {result.lh2_mass_kg:.2f} kg")
        print(f"Initial wet mass:              {result.initial_wet_mass_kg:.2f} kg")

        print("\n" + "="*70)
        print("NOTE:")
        print("This is a rough preliminary sizing method. The margin factor represents")
        print("terrain clearance, guidance correction, terminal braking, gravity/control")
        print("losses, and operational reserve.")
        print("="*70 + "\n")


def main():
    """Main program entry point"""
    calculator = LunarHopperCalculator()

    # Collect user inputs
    distance_km, elevation_gain_m, cargo_type, payload_mass_kg, dry_mass_kg = calculator.get_all_inputs()

    # Calculate results
    result = calculator.calculate(distance_km, elevation_gain_m, cargo_type, payload_mass_kg, dry_mass_kg)

    # Display results
    calculator.print_result(result)


if __name__ == "__main__":
    main()
