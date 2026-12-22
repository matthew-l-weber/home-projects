# House Solar Plan

Planning workspace for rooftop solar + rewiring + battery storage. Work the
docs in order, then pick a design option.

## Doc map

1. [Goals and requirements](01-goals-requirements.md) — what success looks like
2. [Budget and payback vs usage](02-budget-payback.md) — costs, savings model
3. [Technology survey](03-technology-survey.md) — panels, inverters, batteries, rewiring
4. [Site and sizing](04-site-sizing.md) — usage profile, roof, sizing worksheet
5. [Design option A — grid-tied + modest storage](05-design-option-a.md)
6. [Design option B — hybrid + resilient backup](06-design-option-b.md)
7. [Design option C — off-grid-first + TOU charging](07-design-option-c.md)

Background research: [Free planning tools](research-tools.md) — sizing,
wiring, payback calculators, plus Signature Solar / EG4 notes.
Utility tariff: [Alliant Energy notes](research-alliant-tariff.md).

System diagrams live inline in each design doc, with reusable sources in
[diagrams/](diagrams/).

Historical data: [history/](history/) — 36 months of bills, 13 months of
kWh, daily + hourly samples.
Site survey: [Roof and site plan](site-plan.md) — address, roof planes,
PVWatts inputs.
Electrical: [Existing service](electrical.md) — 200A, two panels, loads.
Permits: [Permit checklist](permit-checklist.md) — AHJ questions, code
baseline, submittal package.
Payback: [Scenario results](payback-scenarios.md) + [model script](payback-model.py).
Insurance: [Homeowners coverage](insurance.md) — Coverage A/B, battery UL, agent questions.

## Status

| Doc | Status |
| --- | --- |
| Goals | TODO — fill in |
| Budget / payback | TODO — fill in |
| Tech survey | TODO — fill in |
| Sizing | TODO — fill in |
| Option A | Parked (backup too small) |
| Option B | SELECTED (refined Dec 2026) |
| Option C | Parked (forfeits IO) |

## How to use this

- Fill in docs 01–04 before comparing designs.
- Keep all assumptions (rates, sun hours, loads) in doc 04 so payback stays consistent.
- Record decisions at the bottom of each design doc.

## Where we left off (Dec 2026)

- SELECTED: [Option B](06-design-option-b.md) — 20.25 kW + split panel,
  NO bank Phase 1 (provisioned; generator interim), Rate IO,
  interconnect before Jul 2027. A/C parked.
- Numbers locked: 26,968 kWh/yr use, 29,664.8 kWh/yr 110% cap, 130.55 kWh
  max day; payback model ranks IO-first in all cost cases.
- Open: pitch, setbacks, panel model, panel schedule, PVWatts, quotes.

## Next steps

- [ ] Confirm roof pitch (6/12 vs 8/12) + setback answers ([permit checklist](permit-checklist.md))
- [ ] Pick exact 450 W panel model (verify 4th-row fit)
- [ ] Run 3× PVWatts (house/garage/porch) → rerun payback model
- [ ] Record panel makes/models + free spaces ([electrical](electrical.md))
- [ ] Critical-load audit → provision for 3 units; bank purchase deferred to Phase 2
- [ ] Set budget range + get quotes (DIY-vs-pro call)
- [ ] Call Cedar Rapids Building Services ([permit checklist](permit-checklist.md))
- [ ] File Alliant interconnection (before Jul 2027 VOS risk)
