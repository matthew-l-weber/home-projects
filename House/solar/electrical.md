# Existing Electrical Service

## Service

- 200 A service; outside meter socket with riser to basement.
- Main shutoff in basement, split across **two panels** (makes/models +
  busbar ratings TBD — photograph nameplates).
- A few free breaker spaces; house was electric heat before gas
  conversion, so spare 240 V positions (and possibly reusable runs) exist.

## Fuel + loads

- Gas: space heat, water heat.
- Electric: hot tub, dryer, furnace fan.
- (Pre-fill the [sizing load audit](04-site-sizing.md) from nameplates.)

## Panel split strategy

- AC, dryer, hot tub, oven, pool pump, outdoor outlet by AC, and
  3rd-stall workshop stay on the grid-only main panel; 120V circuits +
  furnace fan move to the solar/battery critical-loads subpanel. (Pool
  pump is 120V but stays out: 368 W × 24/7 = 8.8 kWh/day. Outdoor
  outlet stays for the hot tub heating mats — 1,440W / 12A total,
  winter, ~couple hrs/week.)
- Why: avoids a 2nd inverter ($3–4k) for rare simultaneous 240V surges;
  a 14.3 kWh bank then lasts 1–2 days in outages instead of 2–3 hours.
- Grid-tied hybrid loses nothing: excess solar flows through the main
  panel to heavy loads and exports at 1-to-1. (Zero-export would strand
  it all — see payback scenarios.)
- Alternative: EG4 Smart Load port auto-sheds hot tub/dryer/oven on
  outage or low SoC instead of hard-wiring them out.

## Equipment placement & wiring zones

- **Battery ↔ inverter: <6 ft.** 48 V at up to 250 A needs 2/0–4/0 AWG;
  bolt together via conduit box (EG4 WallMount + hybrid share one).
- **Inverter ↔ main/subpanel: 10–30 ft.** Heavy 240 V AC feeders (#6 to
  3/0 AWG); CT sensor leads on main lugs have a 30–50 ft practical limit
  (shielded twisted-pair beyond that); exterior AC disconnect goes on the
  meter wall — ours is outside, panels in basement.
- **Roof → inverter: 50–150+ ft fine.** Series strings at 350–450 VDC /
  ~10–14 A run on #10 AWG in EMT at <1% drop.
- **Cold Voc design:** size strings for −15 to −20°F mornings (+12–15%
  voltage); never exceed the MPPT 500/600 V ceiling.
- **Rapid shutdown:** roof-mount needs module-level (MLPE) shutdown —
  exterior e-stop drops roof DC in 30 s for firefighters.

## Garage ESS rules (verify edition with AHJ)

- IRC R328 (R330 in 2024 IRC) + NFPA 855; confirm cycle with Cedar Rapids.
- Vehicle impact: bollards / wheel stops if in the driving path; side
  walls or ≥36" height may avoid the mandate.
- Caps: 20 kWh/unit (14.3 kWh units comply), 80 kWh aggregate in garage
  (vs 40 kWh in utility closets/basements).
- 36" between units unless UL 9540A tested for tighter (EG4 is — include
  the test summary in the permit packet).
- Type X 5/8" drywall where unfinished; interconnected heat detector in
  garage; 3 ft from dwelling doors/windows.

## Interconnection notes

- 120% backfeed rule applies **per panel busbar** — need each panel's
  busbar amps + main breaker size to compute headroom for a solar
  breaker vs a line-side tap.
- Meter outside + panels in basement: plan conduit path for three
  sub-arrays (house, garage, porch) to the interconnection point.
- Critical-loads subpanel (Options B/C) pulls from these panels —
  confirm which circuits move.

## One-line block diagram

```mermaid
flowchart LR
    Roof["20.25 kW roof<br/>3 sub-arrays"] -->|DC| HYB["Hybrid inverter<br/>FlexBOSS21-class"]
    HYB <-->|backed up| CLP["Critical-loads subpanel<br/>120V + furnace fan"]
    HYB <-->|grid-tied excess| MSP["Main panel<br/>AC · dryer · hot tub · oven<br/>shop · pool pump · outdoor outlet"]
    MSP <--> MTR["Meter"]
    MTR <--> GRID["Alliant grid<br/>Rate IO 1-to-1"]
    HYB <-->|solar-charged| BAT["48V LiFePO4<br/>28.6–42.9 kWh"]
```

Source: [diagrams/electrical.mmd](diagrams/electrical.mmd).

## Battery-ready provisioning (if deferring batteries)

- [ ] Hybrid inverter with battery ports + BMS comms (not string-only)
- [ ] Critical-loads subpanel installed + circuits moved now (drop-in later)
- [ ] Battery wall space reserved: UL9540A spacing plan, working
  clearances, bollard spots if garage
- [ ] Conduit/raceway stubbed: inverter ↔ battery wall; CTs in main panel
- [ ] Spare breaker positions for battery disconnect
- [ ] Conduit stub: inverter generator-port to exterior inlet location
  (future auto-start battery charging)
- [ ] Confirm with AHJ + Alliant: later battery addition doesn't disturb
  permit approval or IO grandfathering

## Open

- [ ] Panel makes, models, busbar amps, main sizes (photos)
- [ ] Exact free spaces per panel
- [ ] Meter-to-panel conduit path + distances from each array
- [ ] Hot tub / dryer / fan nameplate watts
- [ ] Inverter+battery home: basement utility room vs garage (CT-lead ≤30–50 ft, bollards, freeze protection, conduit runs)
