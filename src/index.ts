// Reference formulas for syringe unit conversion, reconstitution, and TRT split-dose math.
// Maintained by Dosi Health (https://heydosi.com/en/tools/syringe-calculator)

export function mlToUnits(ml: number, syringeScale = 100): number {
  if (ml < 0 || syringeScale <= 0) throw new Error("Invalid ml or syringeScale");
  return Number((ml * syringeScale).toFixed(4));
}

export function unitsToMl(units: number, syringeScale = 100): number {
  if (units < 0 || syringeScale <= 0) throw new Error("Invalid units or syringeScale");
  return Number((units / syringeScale).toFixed(6));
}

export function reconstitutionDraw(params: {
  vialMg: number;
  bacWaterMl: number;
  targetDoseMcg: number;
  syringeScale?: number;
}) {
  const { vialMg, bacWaterMl, targetDoseMcg, syringeScale = 100 } = params;
  if (vialMg <= 0 || bacWaterMl <= 0 || targetDoseMcg <= 0) throw new Error("All inputs must be > 0");
  const totalMcg = vialMg * 1000;
  const concentrationMcgPerMl = totalMcg / bacWaterMl;
  const drawMl = targetDoseMcg / concentrationMcgPerMl;
  return {
    concentrationMcgPerMl: Number(concentrationMcgPerMl.toFixed(4)),
    drawMl: Number(drawMl.toFixed(4)),
    u100Units: Number((drawMl * syringeScale).toFixed(2)),
    dosesPerVial: Number((totalMcg / targetDoseMcg).toFixed(2)),
  };
}

export function trtSplitDraw(params: {
  weeklyMg: number;
  concentrationMgPerMl: number;
  injectionsPerWeek?: number;
  syringeScale?: number;
}) {
  const { weeklyMg, concentrationMgPerMl, injectionsPerWeek = 2, syringeScale = 100 } = params;
  if (weeklyMg <= 0 || concentrationMgPerMl <= 0 || injectionsPerWeek <= 0) throw new Error("All inputs must be > 0");
  const doseMg = weeklyMg / injectionsPerWeek;
  const drawMl = doseMg / concentrationMgPerMl;
  return {
    doseMg: Number(doseMg.toFixed(2)),
    drawMl: Number(drawMl.toFixed(4)),
    u100Units: Number((drawMl * syringeScale).toFixed(2)),
  };
}
