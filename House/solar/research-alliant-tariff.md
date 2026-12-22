# Research Notes — Alliant Energy (Iowa) Tariff

Utility: Alliant Energy / Interstate Power and Light. Captured from
research; verify against the current tariff before committing money.

## Current rules (Rate Code IO, Inflow-Outflow DG Billing)

| Rule | Details |
| ---- | ------- |
| Export credit | Full retail volumetric rate (incl. energy riders) per 15-min interval |
| Residential rate | ~17.5–18.7¢/kWh avg, ~20–21.5¢ summer (matches our billed $/kWh) |
| Size cap (110% rule) | Full retail credit up to 110% of historical annual kWh (to 1 MW AC); excess exports pay wholesale Avoided Cost (Rate CSPP, pennies) |
| Rollover / reset | Credits roll month-to-month; expire worthless at annual reset (Jan or Apr) — size to zero out near reset, not to overproduce |
| Fixed fees | ~$15.50/mo ($0.5096/day) + city franchise fees — solar credits can't offset this (~$186+/yr floor) |
| Batteries | Don't count toward the 110% cap, but **100% of charging must come from solar (no grid-charging)** to stay on Rate IO |
| Smart Hours VPP | $100/kWh to $1,500 cap + annual event pay — FranklinWH ONLY (aPower X/2/S, since Oct 2026). EG4 ineligible. Excludes Peak Rewards/Appliance Cycling co-enrollment |
| Grandfathering | Systems interconnected under current tariff locked for **20 years** |

### How rollover flows through the year

```mermaid
flowchart LR
    SUM["May–Sep surplus<br/>~+4,100 kWh banked"] --> BANK["Credit bank<br/>1-to-1 retail kWh"]
    BANK --> WIN["Oct–Mar deficit<br/>bank drains to ~zero"]
    WIN --> RST["April reset<br/>leftover expires worthless"]
    RST --> SUM
    BANK -. "can't offset" .-> FIX["$15.50/mo fixed fees<br/>~$186/yr floor"]
```

Source: [diagrams/rollover-flow.mmd](diagrams/rollover-flow.mmd).

### Why the 110% cap exists

- Prevents residential "power plants" arbitraging retail (~18¢) against
  wholesale (~3–5¢) power.
- Limits cost-shifting of fixed grid upkeep onto non-solar neighbors.
- Protects neighborhood transformers from reverse-flow/voltage spikes.
- The extra 10% covers 20–25 yr panel degradation, weather variance, and
  modest load growth.

## What changes in 2027

- Iowa Code § 476.49(4): from **July 1, 2027** (or earlier at 5% statewide
  DG penetration), Alliant can petition the IUC to replace 1-to-1 credits
  with a **Value of Solar** rate (~4–8¢/kWh export vs ~18¢+ retail import).
- Grandfathered systems keep 1-to-1 for 20 years — interconnecting before
  the shift is a major payback driver.
- 30% federal residential credit (25D) **expired end of 2025**. Section
  48E 30% still available for business/farm/leased systems in service by
  Dec 31, 2027 (construction safe harbor Jul 4, 2026). Iowa: state sales
  tax exemption + 5-year property tax exemption on added value remain.

## Budget impact

- **Grandfathered:** Alliant is a "free virtual battery" via rollover —
  physical battery optional for payback (buy only for backup or Smart
  Hours rebate).
- **Post-shift (Value of Solar):** self-consumption mandatory for ROI —
  budget a larger bank to use daytime solar at night.
- 110% cap from our data: 26,968 kWh (2026) × 1.10 = **29,664.8 kWh/yr**
  max array production for full retail credit.

## Optional Time-of-Day rates (407 / 427 / 507)

- 1-year minimum commitment; same $15.50/mo fixed charge. Flat base
  (Rate 400) is 13.398¢/kWh. Summer = Jun–Aug; winter = Sep–May.
- On-peak: 2–7pm CT Mon–Fri, June–August only (excl. Jul 4). No on-peak
  on summer weekends/holidays or any time Sep–May.
- Night Owl (427) super off-peak: 12am–8am daily, year-round.
- Base rates (add ~4–5¢/kWh riders to every tier): 407 = 22.269¢ summer
  on-peak / 11.134¢ off-peak, flat 9.992¢ all winter; 427 ≈ 24.58¢ summer
  on-peak / 12.29¢ mid / 6.146¢ super-off-peak, winter ≈ 11.66¢ mid /
  5.829¢ super-off. 507 demand rate ≈ 2.67¢ off-peak energy plus
  $17.77/kW summer / $12.63/kW winter demand charge (peak 7am–8pm
  weekday hour).
- Takeaways: only ~65 on-peak days/yr; 9 months with just ~6.1¢/kWh
  mid-vs-super-off-peak spread — thin battery arbitrage. Night Owl
  grid-charging and Rate IO solar credits are mutually exclusive. Summer
  Saver's flat 9.992¢ winter rate doesn't penalize daytime heat-pump use;
  on a TOD rate, 2–5pm summer weekday solar exports earn on-peak credit.

Used in: [budget](02-budget-payback.md), [sizing](04-site-sizing.md),
[Option C](07-design-option-c.md).
