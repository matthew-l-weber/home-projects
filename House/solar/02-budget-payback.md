# 02 — Budget and Payback vs Usage

## Budget worksheet

| Category | Est. low | Est. high | Notes |
| -------- | -------- | --------- | ----- |
| Array + hybrid inverter + racking (20.25 kW) | $30,375 | $55,688 | $1.50 / $2.75 per W — model placeholders |
| Battery bank | $0 | $0 | Phase 1: none (provisioned); Phase 2 +$10,010/unit |
| Rewiring (subpanel, breakers, conduit) | $750 | $3,000 | Materials vs electrician allowance |
| Porch rack structure (custom) | $1,000 | $2,500 | Allowance; needs quote |
| Permits / interconnection fees | $500 | $1,000 | Allowance |
| Smart Hours rebate | $0 | $0 | EG4 ineligible (FranklinWH-only, $1.5k cap) |
| **Total (Phase 1, no bank)** | **$32,625** | **$62,188** | Matches model no-battery upfronts |

## Incentives & tax (early 2027, owner-built)

- Federal 25D (30% residential): EXPIRED Dec 31, 2025 — model $0. Iowa
  state solar credit: ended 2021 — model $0.
- Iowa sales tax exemption on equipment (~$1,200–1,500 saved; unmodeled
  upside) + 5-year property tax exemption (file with Linn County
  Assessor after install).
- Smart Hours ≈ $100/kWh to $1,500 cap (FranklinWH-only; EG4
  ineligible) — NOT modeled; model assumes EG4 build without rebate.
- 48E lease loophole: a third-party lease/PPA in service by Dec 31, 2027
  can still claim the 30% commercial credit and pass through a discount —
  at the cost of 5+ years of non-ownership. Compare against DIY cash.
- Biggest incentive left: interconnecting before Jul 2027 locks 20-yr
  1-to-1 rollover. See [tariff notes](research-alliant-tariff.md) and
  check [DSIRE](research-tools.md) for changes.

Net cost = total − incentives.

## Utility floor and cap (Alliant)

- Unavoidable ~$186+/yr in fixed customer charges — credits can't offset.
- 110% rule caps full-credit production at 29,664.8 kWh/yr (from 2026
  usage). Size under it; excess exports pay wholesale pennies.
- Grandfathering clock: interconnect under Rate IO before a Value-of-Solar
  shift (possible from Jul 1, 2027) to lock 1-to-1 credits for 20 years.
- Optional TOD rates (407/427/507) exist, but a grid-charged battery and
  Rate IO cannot be combined — pick one strategy (see tariff notes).
- Modeled paybacks: [scenarios](payback-scenarios.md) + rerunnable
  [model script](payback-model.py) (IO vs Night Owl × pre/post-2027).

## Payback model

Simple payback (years) = net cost ÷ annual savings.

Annual savings ≈ solar kWh/year × blended $/kWh + demand/time-of-use shifts.

| Input | Value | Source |
| ----- | ----- | ------ |
| Annual usage (kWh) | | Doc 04 load audit |
| Solar production (kWh/year) | | PVWatts |
| Blended utility rate ($/kWh) | | Bill average |
| Rate escalation (%/year) | | E.g. 3–4% |
| Net metering terms | | Utility / DSIRE |

Run the numbers with and without storage — batteries usually push the
break-even year out, so compare both. Tools: Project Sunroof (roof + rough
savings), EnergySage / SunMetricLab (payback timelines). See
[research notes](research-tools.md).

## Rate/timeline decision (from scenarios)

```mermaid
flowchart TD
    Q{"Interconnect before<br/>Jul 2027 VOS risk?"}
    Q -->|Yes| IO["Rate IO grandfathered<br/>1-to-1 rollover 20 yr"]
    Q -->|No| VOS["Value-of-Solar ~6¢ export"]
    IO --> IOB["Best payback, 16.3–18.9y turnkey<br/>Battery = backup only"]
    VOS --> VQ{"Rate choice?"}
    VQ -->|Flat| VF["26.0y — big bank for<br/>self-consumption"]
    VQ -->|Night Owl| VN["23.2y — cheap imports<br/>offset weak exports"]
```

## Comparison table (fill after sizing)

| Design (see scenarios) | Upfront (turnkey / DIY) | Yr1 save | Payback (turnkey / DIY) | Disc. payback (T / DIY) | Backup |
| ---------------------- | ----------------------- | -------- | --------------------- | ----------------------- | ------ |
| B SELECTED Phase 1 (no bank) | $62.2k / $32.6k | $3,812 | 16.3y / 8.6y | >25y / 10.8y | Generator interim |
| B Phase 2 + 14.3 kWh | $72.2k / $42.6k | $3,812 | 18.9y / 11.2y | >25y / 15.2y | Overnight + outage |
| B Phase 2 + 28.6 kWh (~1-day) | $82.2k / $52.6k | $3,812 | 21.6y / 13.8y | >25y / 20.5y | +1 cloudy day |
| B Phase 2 + 43 kWh (~1.5-day) | $92.2k / $62.7k | $3,812 | 24.2y / 16.4y | >25y / >25y | +1.5 cloudy days |
| A (PARKED) | — | — | — | — | — |
| C (PARKED) | $82.2k / $52.6k | $3,412 | 24.1y / 15.4y | >25y / 24.9y | — |

Disc. payback = discounted payback at 6%/yr nominal (Alliant 2.25%/yr
hist. escalation, 3.1%/yr inflation) — see [scenarios](payback-scenarios.md).
