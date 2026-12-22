# Option B — Hybrid + Resilient Backup

SELECTED DIRECTION (refined Dec 2026): grid-tied hybrid with split panel.
Heavy loads (AC, dryer, hot tub, oven, workshop, pool pump, outdoor
outlet by AC) stay grid-only;
the rest of the house runs on the inverter-backed subpanel from
20.25 kW. Phase 1: NO battery bank (provisioned empty bay + conduit);
generator inlet covers outages. Grid import/export always available
(Rate IO); winter carried mostly by grid.

## System diagram

```mermaid
flowchart LR
    subgraph Roof["20.25 kW DC — 3 sub-arrays"]
        H["House 10.8 kW<br/>24x450, south 180°"]
        G["Garage 7.2 kW<br/>16x450, own MPPT<br/>for shaded third"]
        P["Porch 2.25 kW<br/>5x450 @ ~40° tilt"]
    end
    H --> HYB
    G --> HYB
    P --> HYB
    HYB["Hybrid inverter<br/>FlexBOSS21-class, 3 MPPT"] <--> BANK["Battery bay<br/>PROVISIONED — Phase 2<br/>(28.6–42.9 kWh later)"]
    HYB --> CLP["Critical-loads subpanel<br/>fridge, freezer, lights,<br/>furnace fan, outlets"]
    HYB <--> MSP["Main panel (grid-only)<br/>AC · dryer · hot tub · oven<br/>shop · pool pump · outdoor outlet"]
    MSP <--> GRID["Alliant grid<br/>Rate IO 1-to-1 rollover"]
    GEN["Generator inlet + interlock<br/>portable 5–7.5 kW<br/>(interim backup)"] --> CLP
```

Source: [diagrams/option-b.mmd](diagrams/option-b.mmd)

## Operating modes

- **Summer:** solar carries the subpanel by day, bank covers nights +
  cloudy stretches; surplus exports at 1-to-1 rollover. Heavy loads pull
  from the main panel (solar-fed when shining, grid otherwise).
- **Winter:** grid carries the house (100–130 kWh/day heating vs ~20–35
  kWh/day solar); bank sits at outage-ready SoC with minimal cycling.
  Research pegs winter output at 25–40% of summer with multi-day
  near-zero stretches; cold boosts panel voltage, so mind Voc limits.
- **Outage (any season):** Phase 1 (no batteries): generator inlet +
  interlock on the subpanel covers critical loads manually. Phase 2
  (bank installed): inverter islands the subpanel automatically; main
  panel drops without breaker babysitting; gen available for
  auto-start battery charging.

## Bank sizing (critical loads only, 14.3 kWh units) — Phase 2

| Critical kWh/day | 2 days | 3 days |
| ---------------- | ------ | ------ |
| 25 | 5 units (71.5 kWh, ~$50k) | 7 units (100 kWh, ~$70k) |
| 30 | 5 units (71.5 kWh, ~$50k) | 8 units (114 kWh, ~$80k) |
| 35 | 6 units (86 kWh, ~$60k) | 9 units (129 kWh, ~$90k) |

Rule: each 14.3 kWh unit ≈ half a day at 25 kWh/day critical. 2 units
(28.6) ≈ overnight + 1 cloudy day; true multi-day autonomy is $50k+.
Pin critical daily kWh (audit without AC/dryer/hot tub) then treat 2–3
units as the sweet spot. Staged plan (adopted): wire for 3, buy 0 now; add units later if
VOS arrives or more runtime is wanted. Modeled paybacks: see
IO + 28.6 / 43 kWh rows.

## Components

| Part | Spec | Notes |
| ---- | ---- | ----- |
| Panels | 45×450 W = 20.25 kW (house 24 + garage 16 + porch 5) | 450 W class; exact model TBD |
| Inverter | Hybrid 48 V, FlexBOSS21-class, 3 MPPT | Battery ports + gen port ready |
| Battery | Phase 1: none (provisioned) | Phase 2: 28.6–42.9 kWh per sizing below |
| Subpanel | Critical-loads panel + transfer | Installed Phase 1; electrician scope |

## Rewiring scope

- New critical-loads subpanel; move fridge, pump, furnace, lighting circuits.
- AC, dryer, hot tub, oven, workshop, pool pump, outdoor outlet by AC
  (hot tub heating mats) STAY on grid-only main panel (see
  panel-split strategy in [electrical](electrical.md)); optional Smart
  Load shed.
- DC runs: size AWG for voltage drop, fuse/breaker schedule, disconnects.
- Grounding/bonding per NEC; produce permit SLD (Solar Planner / Solar
  Design Lab) and get peer review (DIY Solar Forum) before buying.

## Pros / cons

- Pros: multi-hour backup, works in outages, generator-ready, expandable.
- Cons: higher upfront cost, longer payback, more wiring/permit work.

## Cost band and payback

- Gross est: $___ / net after incentives: $___ (see
  [budget doc](02-budget-payback.md)).
- Payback est: ___ years (expect longer than A).

## Outage sequence

```mermaid
sequenceDiagram
    participant Grid
    participant Inverter
    participant Subpanel as Critical subpanel
    participant Main as Main panel (heavy loads)
    participant Bank as Battery
    Grid->>Inverter: outage detected
    activate Inverter
    Inverter->>Main: disconnect (anti-island)
    Inverter->>Subpanel: island + carry loads
    Inverter->>Bank: discharge as needed
    Note over Subpanel,Bank: fridge, heat blower, lights stay on
    Grid->>Inverter: grid restored
    Inverter->>Main: reconnect
    Inverter->>Bank: recharge from solar
    deactivate Inverter
```

Source: [diagrams/outage-sequence.mmd](diagrams/outage-sequence.mmd).

## Open questions / decision

- [ ] Critical-load list final?
- [x] Pool pump: GRID-ONLY (decided Dec 2026 — 368 W cont, 8.8 kWh/day
  too big for the critical budget).
- [x] Outdoor outlet by AC: GRID-ONLY (decided Dec 2026 — 4× HeatTrak
  20×60 + 1× 30×30 = 1,440W / 12A, winter use ~couple hrs/week).
- [ ] DIY wiring vs electrician?
- [ ] SLD drafted and reviewed?
- Decision: SELECTED Dec 2026 — Phase 1: no bank + generator inlet;
  Phase 2: bank drop-in. A/C parked (see takeaways).
