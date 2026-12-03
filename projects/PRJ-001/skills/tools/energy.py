"""SK-T01 energy and emissions accounting. Generic: takes numbers, never a task object.

Units are in the names: kwh, kg, g, w, k_day. Standard library only.
"""

HOURS_PER_YEAR = 8760.0


def heat_demand_kwh(h_w_per_k, hdd_k_day):
    """Annual useful heat (kWh) of a building with loss coefficient H (W/K) and HDD (K*day)."""
    return h_w_per_k * hdd_k_day * 24.0 / 1000.0


def continuous_power_kwh_per_year(power_w):
    """Energy (kWh/yr) of a load drawing power_w continuously."""
    return power_w * HOURS_PER_YEAR / 1000.0


def emissions_kg(final_energy_kwh, factor_kg_per_kwh):
    return final_energy_kwh * factor_kg_per_kwh


def boiler_emissions_kg(heat_kwh, efficiency, factor_kg_per_kwh_fuel):
    """Fuel use is heat / efficiency; emissions follow the fuel factor."""
    return heat_kwh / efficiency * factor_kg_per_kwh_fuel


def heat_pump_emissions_kg(heat_kwh, cop, factor_kg_per_kwh_el):
    return heat_kwh / cop * factor_kg_per_kwh_el


def g_to_kg(g):
    return g / 1000.0
