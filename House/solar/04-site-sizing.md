# 04 — Site and Sizing

All assumptions live here so budget and designs stay consistent.

## Load audit

List major loads (fridge, well pump, furnace blower, AC, water heater…).
Tool: Unbound Solar load calculator.

| Load | Watts | Hrs/day | Wh/day | Surge? |
| ---- | ----- | ------- | ------ | ------ |
| | | | | |
| | | | | |
| Hot tub (electric) | ___ (nameplate) | | | |
| Dryer (electric) | ___ | | | |
| Oven (electric) | ___ | | | |
| Furnace fan (gas heat, older PSC?) | ~400 (assumed — verify) | ~6 + heat/cool calls | | |
| Space + water heat | gas | — | — | — |
| Kitchen fridge (KitchenAid O/U) | ___ (EnergyGuide TBD) | 24 (cycling) | | |
| Garage fridge (GE O/U) | ___ (EnergyGuide TBD) | 24 (cycling) | | |
| Chest freezer 15 cu ft | ___ | 24 (cycling) | | |
| Chest freezer 7 cu ft | ___ | 24 (cycling) | | |
| Pool pump (24/7!, grid-only) | 368 (0.172 hp, 3.2 A cont @ 115 V nameplate) | 24 | 8,832 | Small motor start |
| Outdoor outlet by AC — hot tub heat mats (grid-only) | 1,440 (4× HeatTrak 20×60 @ 300W/2.5A + 1× 30×30 @ 240W/2.0A, 120V) | ~2–3 hrs/week, winter only | ~3.6/week (~72/yr) | Resistive; 12A total vs 13A power-unit max |
| Workshop (3rd stall) | grid-only | — | — | — |
| **Total** | | | ___ Wh/day | Peak ___ W |

12-month utility history (2026, see [history/](history/)): 26,968 kWh/year
(71.2 kWh/day), $4,719.48 total, blended $0.1750/kWh. Peak month Jan
(3,365 kWh); extreme days hit 85–102 kWh in summer and 110–131 kWh in deep winter
(Jan 22: 130.55 kWh is the max sampled; Jan 23 hourly shows the shape). Summer rates ~$0.20+/kWh vs
winter ~$0.16 — confirm the TOU/seasonal schedule.

## Solar resource

- Peak sun hours/day: ___ (from NREL PVWatts for your address/tilt)
- Roof planes, azimuth, tilt, shading: see [site plan](site-plan.md).
  Then log per-plane PVWatts runs there and bring the annual kWh total
  back here.

## Array sizing

Array kW ≈ daily kWh ÷ sun hours ÷ 0.8 (losses) → ___ kW.

Panels needed ≈ array watts ÷ panel watts → ___ panels.

Cross-check annual kWh in PVWatts and Project Sunroof.

Alliant 110% cap: 26,968 kWh (2026) × 1.10 = 29,664.8 kWh/yr max array
production for full retail credit (see tariff notes). Size at or just
under this; excess exports pay wholesale avoided-cost.

Roof fit (see site plan): house south 24 + garage 16 + porch 5 =
45 × 450 W = 20.25 kW.

Headroom to cap: 29,664.8 − ~25,312 ≈ 4,350 kWh/yr ≈ 7–8 more 450 W
panels — but all south planes are maxed (house 4th row itself
contingent), so roof binds first. Cap binds on exports in practice:
~45% self-consumption ⇒ ~14,000 kWh/yr gross exports vs 29,665 cap.
Roof space still binds before the 110% cap — confirm with PVWatts.

## Seasonal balance (modeled — pending PVWatts)

Monthly nets at 25,312 kWh/yr shape vs 2026 use: May +1,177, Jun +1,311,
Jul +846, Aug +503, Sep +304 → ~+4,100 kWh banked to rollover. Winter
reverses hard (Jan–Feb ~100+ kWh/day use vs ~20–35/day solar).

Daily summer pattern (66 sampled days vs weather-modeled production):
34 positive / 32 negative. Clear mild days +40 to +60; clear hot days
≈ tie; rainy days −20 to −45; extreme heat + haze −5 to −25 (Jul 16:
−25). Day-level flips are directional only — PVWatts + measured output
will firm them up. Rollover (later: battery) exists precisely to
time-shift across these swings.

```mermaid
xychart-beta
    title "Monthly net kWh — modeled 25,313 kWh/yr array vs 2026 use"
    x-axis [Jan, Feb, Mar, Apr, May, Jun, Jul, Aug, Sep, Oct, Nov, Dec]
    y-axis "kWh" -2500 --> 1500
    bar [-2352, -1840, -96, 441, 1177, 1311, 846, 503, 304, -199, -489, -1263]
```

Source: [diagrams/seasonal-nets.mmd](diagrams/seasonal-nets.mmd).
Regenerate from PVWatts output when it lands.

## Battery sizing

Usable kWh needed = daily critical-load kWh × autonomy days → ___ kWh.

Nameplate kWh = usable ÷ DoD ÷ inverter efficiency (÷ temp factor) → ___ kWh.

At 48 V: Ah needed = nameplate Wh ÷ 48 → ___ Ah.

Tool: CalcStructCost bank calculator for series/parallel counts.

## Inverter sizing

- Continuous ≥ peak simultaneous W × 1.25 → ___ W
- Surge ≥ largest motor start (well pump etc.) → ___ W

## Grid-charger sizing (TOU backup, option C)

- Off-peak window: ___ hrs (e.g. 11pm–6am = 7 hrs)
- Energy to replace overnight: ___ kWh → charger ≥ kWh ÷ window hrs ÷ 0.9
  → ___ W (often built into the hybrid inverter — verify max grid-charge
  amps)
- Charge thresholds: start below ___% SOC, stop at ___%

## Locked assumptions

| Assumption | Value |
| ---------- | ----- |
| Daily usage (kWh) | 71.2 avg (2026); 100.3 deep-winter; 130.55 max day |
| Sun hours | TBD (PVWatts) |
| Array size (kW) | 20.25 DC (45×450: house 10.8 + garage 7.2 + porch 2.25) |
| Battery usable (kWh) | Phase 1: 0 (provisioned for 28.6–42.9) |
| Inverter (W cont / surge) | Hybrid 12 kW cont class (FlexBOSS21-type, 3 MPPT); surge TBD |
