# Syringe & Peptide Reconstitution Math (TypeScript + Python)

Clean, zero-dependency reference formulas for:
- **U-100 & U-40 insulin syringe unit conversion** (mL <-> Units / IU)
- **Lyophilized vial reconstitution concentration** (vial mg + bacteriostatic water mL -> mcg/unit & exact draw volume)
- **TRT split-dose injection volume** (weekly mg + vial mg/mL concentration + injections/week -> mL & U-100 units per shot)

Built and maintained by **[Dosi Health](https://heydosi.com)** — free interactive web calculators and mobile tracker for iOS & Android:
- [Interactive Syringe Unit Converter](https://heydosi.com/en/tools/syringe-calculator)
- [BAC Water Reconstitution Calculator](https://heydosi.com/en/tools/bac-water-calculator)
- [TRT Dosage Calculator & Tracker](https://heydosi.com/en/trt-tracker)
- [GLP-1 & Peptide Protocol Tracker](https://heydosi.com/en/peptide-tracker)

> **Educational Reference Only:** These formulas perform standard unit arithmetic and do not constitute medical advice. Always verify dosing with a licensed clinician.

## Quick Usage (Python)

```python
from reconstitution_math import reconstitution_draw, trt_split_draw, ml_to_units

# 5 mg vial reconstituted with 2 mL BAC water, target 250 mcg dose on U-100 syringe
res = reconstitution_draw(vial_mg=5.0, bac_water_ml=2.0, target_dose_mcg=250.0)
# -> {'concentration_mcg_per_ml': 2500.0, 'draw_ml': 0.1, 'u100_units': 10.0, 'doses_per_vial': 20.0}

# 140 mg/week Testosterone Cypionate (200 mg/mL vial), split 2x/week
trt = trt_split_draw(weekly_mg=140.0, concentration_mg_per_ml=200.0, injections_per_week=2)
# -> {'dose_mg': 70.0, 'draw_ml': 0.35, 'u100_units': 35.0}
```

## Quick Usage (TypeScript)

```ts
import { reconstitutionDraw, trtSplitDraw, mlToUnits } from "./src/index";

const draw = reconstitutionDraw({ vialMg: 5, bacWaterMl: 2, targetDoseMcg: 250 });
// { concentrationMcgPerMl: 2500, drawMl: 0.1, u100Units: 10, dosesPerVial: 20 }
```

## License

MIT — © 2026 [Dosi Health](https://heydosi.com)
