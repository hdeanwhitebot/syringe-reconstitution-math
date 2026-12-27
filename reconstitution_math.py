"""Reference formulas for syringe unit conversion, reconstitution, and TRT split-dose volume.
Maintained by Dosi Health (https://heydosi.com/en/tools/syringe-calculator).
"""

def ml_to_units(ml: float, syringe_scale: int = 100) -> float:
    if ml < 0 or syringe_scale <= 0:
        raise ValueError("ml must be >= 0 and syringe_scale > 0")
    return round(ml * syringe_scale, 4)

def units_to_ml(units: float, syringe_scale: int = 100) -> float:
    if units < 0 or syringe_scale <= 0:
        raise ValueError("units must be >= 0 and syringe_scale > 0")
    return round(units / syringe_scale, 6)

def reconstitution_draw(vial_mg: float, bac_water_ml: float, target_dose_mcg: float, syringe_scale: int = 100) -> dict:
    if vial_mg <= 0 or bac_water_ml <= 0 or target_dose_mcg <= 0:
        raise ValueError("vial_mg, bac_water_ml, and target_dose_mcg must be > 0")
    total_mcg = vial_mg * 1000.0
    conc_mcg_per_ml = total_mcg / bac_water_ml
    draw_ml = target_dose_mcg / conc_mcg_per_ml
    return {
        "concentration_mcg_per_ml": round(conc_mcg_per_ml, 4),
        "draw_ml": round(draw_ml, 4),
        "u100_units": round(draw_ml * syringe_scale, 2),
        "doses_per_vial": round(total_mcg / target_dose_mcg, 2),
    }

def trt_split_draw(weekly_mg: float, concentration_mg_per_ml: float, injections_per_week: float = 2.0, syringe_scale: int = 100) -> dict:
    if weekly_mg <= 0 or concentration_mg_per_ml <= 0 or injections_per_week <= 0:
        raise ValueError("All TRT inputs must be > 0")
    dose_mg = weekly_mg / injections_per_week
    draw_ml = dose_mg / concentration_mg_per_ml
    return {
        "dose_mg": round(dose_mg, 2),
        "draw_ml": round(draw_ml, 4),
        "u100_units": round(draw_ml * syringe_scale, 2),
    }

if __name__ == "__main__":
    assert reconstitution_draw(5.0, 2.0, 250.0)["u100_units"] == 10.0
    assert trt_split_draw(140.0, 200.0, 2)["u100_units"] == 35.0
    assert ml_to_units(0.25) == 25.0
    print("All math self-tests passed.")
