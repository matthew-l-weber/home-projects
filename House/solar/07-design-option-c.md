# Option C — Off-Grid-First with TOU Grid Charging

> Status: PARKED Dec 2026 — Night Owl grid-charging forfeits Rate IO
> (see payback scenarios). Kept for reference.

Primary strategy: run the house from solar + battery like an off-grid
system; use the grid only as a cheap overnight charger when the bank runs
low. No reliance on net metering or sell-back.

> Tariff decision — read before choosing this option (see [tariff
> notes](research-alliant-tariff.md)): Alliant's Night Owl rate (427) does
> offer 12am–8am super off-peak charging (~5.8–6.1¢ base), BUT a
> grid-charged battery forfeits Rate Code IO's 1-to-1 solar credits — the
> two cannot be stacked. On-peak pricing exists only 2–7pm on summer
> weekdays (~65 days/yr); winter has no peak spread. Option C means trading
> 20-year grandfathered 1-to-1 rollover for ~6¢/kWh overnight arbitrage —
> price that tradeoff first.

## System diagram

```mermaid
flowchart LR
    PV["Rooftop array<br/>(size TBD kW)"] --> HYB["Hybrid inverter<br/>(off-grid-first mode)"]
    HYB <--> BANK["48 V LiFePO4 bank<br/>(capacity TBD kWh)"]
    HYB --> LOADS["Home loads"]
    GRID["Utility grid<br/>(TOU off-peak only)"] --> HYB
```

Source: [diagrams/option-c.mmd](diagrams/option-c.mmd)

## How it operates

1. Daytime: solar feeds loads first, surplus charges the bank.
2. Evening: bank feeds loads.
3. Off-peak window (e.g. ___–___): if bank SOC is below ___%, the grid
   tops it up at the cheap rate.
4. Over-production: surplus is curtailed (no export assumed); optional
   dump load (e.g. water heater) later.
5. Last resort: inverter bypass feeds heavy loads straight from grid.

## Components

| Part | Spec | Notes |
| ---- | ---- | ----- |
| Panels | ___ × ___ W | Size for worst-month sun, not annual average |
| Inverter | Hybrid 48 V with grid input + TOU scheduling | EG4 18kPV / FlexBOSS21 class |
| Battery | 48 V LiFePO4, ___ kWh usable | 1–2 day autonomy target |
| Monitoring | SOC + TOU schedule + alerts | |

## Rewiring scope

- Like option B: critical-loads subpanel recommended; whole-home possible
  if inverter/bank are sized for it.
- Grid stays connected as charger/bypass input — confirm with the utility
  whether non-export operation needs interconnection approval (usually
  simpler than sell-back).
- SLD + peer review as in option B.

## Pros / cons

- Pros: near off-grid independence; immune to net-metering changes;
  cheap-rate top-ups cover cloudy stretches.
- Cons: bigger bank than A for the same resilience; surplus solar wasted
  without sell-back or a dump load; savings depend on the TOU rate spread.

## Cost band and payback

- Gross est: $___ / net after incentives: $___ (see
  [budget doc](02-budget-payback.md)).
- Payback driven by avoided kWh at blended/peak rates, not export credits.

## Open questions / decision

- [ ] Rate choice: Night Owl grid-charging vs Rate IO 1-to-1 rollover (mutually exclusive)?
- [ ] Utility rules for non-export grid-interactive setup?
- [ ] Autonomy target: 1 day or 2?
- Decision: ___
