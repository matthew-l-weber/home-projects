# Option A — Grid-Tied + Modest Storage

> Status: PARKED Dec 2026 — backup too small for the selected resilience
> goal. Kept for reference.

Lowest cost, fastest payback. Solar offsets the bill through net metering;
a small battery covers brief outages and evening peak rates.

## System diagram

```mermaid
flowchart LR
    PV["Rooftop array<br/>(size TBD kW)"] --> INV["Grid-tied string inverter"]
    INV --> MSP["Main service panel"]
    MSP <--> GRID["Utility grid<br/>(net metering)"]
    MSP <--> BAT["AC-coupled battery<br/>(modest kWh)"]
    MSP --> LOADS["Home loads"]
```

Source: [diagrams/option-a.mmd](diagrams/option-a.mmd)

## Components

| Part | Spec | Notes |
| ---- | ---- | ----- |
| Panels | ___ × ___ W | From tech shortlist |
| Inverter | Grid-tied string, ___ W | Sized in doc 04 |
| Battery | Small AC-coupled, ___ kWh usable | Evening peak + short outages |
| Monitoring | Inverter app + utility meter | |

## Rewiring scope

- Minimal: inverter breaker in main panel, battery connection, disconnects.
- No subpanel required. Verify main panel has spare breaker spaces and
  busbar capacity for backfeed.

## Pros / cons

- Pros: cheapest, simplest permit, best payback where net metering is good.
- Cons: no backup during extended outages (anti-islanding shuts inverter
  down); small battery only.

## Cost band and payback

- Gross est: $___ / net after incentives: $___ (see
  [budget doc](02-budget-payback.md)).
- Payback est: ___ years.

## Open questions / decision

- [ ] Net metering terms confirmed?
- [ ] Main panel backfeed capacity OK?
- Decision: ___
