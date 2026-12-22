# 03 — Technology Survey

Shortlist options here; lock choices in the design docs.

## Panels

| Type | Typical W/panel | Pros | Cons |
| ---- | --------------- | ---- | ---- |
| Mono PERC / TOPCon | 400–450 | Efficient, compact | Pricier per panel |
| Bifacial | 400–550 | Extra rear-side gain on light roofs | Needs clearance |
| Budget poly / used | Varies | Cheap | Lower efficiency, warranty risk |

Shortlist: ___

## Inverters and charge control

| Architecture | Best for | Notes |
| ------------ | -------- | ----- |
| String inverter | Simple grid-tied, unshaded roof | Single point of failure |
| Microinverters | Shading, per-panel monitoring | Higher $/W, harder DC-coupled storage |
| Hybrid (e.g. all-in-one 48 V) | Batteries + backup | Reference: Sungoldpower 5000 W 48 V |
| Standalone MPPT (e.g. 60 A) | Modular / expandable DC side | Reference: LiTime 60 A MPPT |

Reference bundles with pricing: EG4 18kPV / FlexBOSS21 kits — see
[research notes](research-tools.md).

- DC/AC ratio: 1.2–1.5× panel oversizing vs inverter AC output is normal
  (more morning/evening/cloudy harvest; noon excess just clips). E.g.
  EG4 18kPV ≈ 18 kW PV input on 12 kW AC.
- Hard limit: never exceed max MPPT Voc — size strings for a freezing
  January morning, when cold pushes panel voltage highest. Exceeding it
  destroys the DC input board.
- Watch: our 20.25 kW DC exceeds one 18kPV's 18 kW PV input — likely
  needs the FlexBOSS21 class or split inputs. Verify against spec sheets.

Shortlist: ___

## Battery bank

- Chemistry: 48 V LiFePO4 (default for home storage — safe, long cycle life).
- Key derates: usable kWh = nameplate × DoD (often 80–90%) × inverter
  efficiency (~90–95%) × temperature factor in cold climates.
- Size the bank in [doc 04](04-site-sizing.md); tools in
  [research notes](research-tools.md).
- Hardware cost cross-check, Dec 2026 research (inverter + battery only,
  no panels/racking/install): 1× 14.3 kWh ≈ $7.5–8.5k; 2× (28.6 kWh) ≈
  $10.5–12k; whole-home (2 inverters + 43–57 kWh + soft starter) ≈
  $18–22k+. Supports the model's DIY-side economics.
- EG4 vs FranklinWH: EG4 WallMount ≈ $3,100/14.3 kWh + $4.5–5k external
  hybrid inverter, DIY-friendly, no Smart Hours rebate; FranklinWH aPower
  2 ≈ $8–8.3k/15 kWh + aGate + pro install, 15-yr/60 MWh warranty, 185A
  LRA, rebate-eligible. 2nd unit: ~$3.1k vs ~$8k+. Lean EG4 for
  split-panel DIY (rebate doesn't close the gap).
- Cold/outdoor: both IP65/67-class; EG4 All-Weather has self-heating pads
  (cheaper Indoor model is IP20 — garage/heated space only).
- 450 W panels: pallet 32–36 ≈ $0.33–0.36/W ($150–160/panel); partial
  8–10 min; singles ~$175–200+. Our 45 = one 36-pallet + a 9-panel
  partial (meets MOQ). Typical size 68–75" × 44.6" — VERIFY exact model:
  75" panels break landscape-6-across (→5) and the 6/12 4th row. Roof =
  monofacial fine (bifacial gains nothing up there).

Shortlist: ___

## Rewiring and balance of system

- Critical-loads subpanel: isolates fridge, pump, furnace, lights for backup.
- DC side: proper AWG for voltage drop, fuses/breakers, disconnects.
- Grounding/bonding per NEC; get the single-line diagram reviewed.
- References: Solar Planner, Solar Design Lab (permit SLDs),
  Victron Wiring Unlimited (DC best practices), DIY Solar Forum (peer review).

Rewiring scope guess: ___

## Decision log

| Decision | Choice | Reason |
| -------- | ------ | ------ |
| Panel model | 450 W class (exact model TBD) | Max roof yield: 45 panels = 20.25 kW |
| Inverter architecture | Hybrid 48 V, FlexBOSS21-class, 3 MPPT | 20.25 kW DC exceeds one 18kPV input; 3 sub-arrays |
| Battery model / kWh | Phase 1: none (provisioned); Phase 2 EG4 28.6–42.9 | Defer $20k+, keep 16.3y/8.6y payback; bank earns $0/yr under IO |
| DIY vs pro wiring | TBD | Biggest payback lever (9–22y vs 16–38y) — decide with quotes |
