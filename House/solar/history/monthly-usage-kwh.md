# Monthly kWh Usage — Dec 2024 to Dec 2026

Portal kWh matched to exact bill amounts. $/kWh = bill ÷ kWh.

| Month | kWh | Days | kWh/day | Bill | $/kWh |
| ----- | --- | ---- | ------- | ---- | ----- |
| Dec 2024 | 2,170 | 32 | 67.8 | $339.32 | $0.1564 |
| Jan 2025 | 2,664 | 32 | 83.2 | $422.17 | $0.1585 |
| Feb 2025 | 3,080 | 33 | 93.3 | $483.14 | $0.1569 |
| Mar 2025 | 2,569 | 29 | 88.6 | $377.20 | $0.1468 |
| Apr 2025 | 1,828 | 31 | 59.0 | $252.62 | $0.1382 |
| May 2025 | 1,774 | 30 | 59.1 | $246.01 | $0.1387 |
| Jun 2025 | 1,656 | 33 | 50.2 | $259.48 | $0.1567 |
| Jul 2025 | 2,043 | 32 | 63.8 | $400.11 | $0.1958 |
| Aug 2025 | 1,836 | 30 | 61.2 | $370.84 | $0.2020 |
| Sep 2025 | 2,278 | 33 | 69.0 | $444.86 | $0.1953 |
| Oct 2025 | 2,001 | 29 | 69.0 | $333.10 | $0.1665 |
| Nov 2025 | 1,726 | 32 | 53.9 | $290.23 | $0.1682 |
| Dec 2025 | 2,582 | 31 | 83.3 | $410.79 | $0.1591 |
| Jan 2026 | 3,365 | 34 | 99.0 | $530.29 | $0.1576 |
| Feb 2026 | 3,359 | 32 | 105.0 | $533.79 | $0.1589 |
| Mar 2026 | 2,374 | 29 | 81.9 | $405.49 | $0.1708 |
| Apr 2026 | 2,090 | 31 | 67.4 | $336.97 | $0.1612 |
| May 2026 | 1,607 | 31 | 51.8 | $250.41 | $0.1558 |
| Jun 2026 | 1,726 | 31 | 55.7 | $284.67 | $0.1649 |
| Jul 2026 | 2,191 | 32 | 68.5 | $443.60 | $0.2025 |
| Aug 2026 | 2,281 | 34 | 67.1 | $472.24 | $0.2070 |
| Sep 2026 | 2,227 | 31 | 71.8 | $447.54 | $0.2010 |
| Oct 2026 | 1,971 | 30 | 65.7 | $357.16 | $0.1812 |
| Nov 2026 | 1,755 | 30 | 58.5 | $307.48 | $0.1752 |
| Dec 2026 | 2,022 | 34 | 59.5 | $349.84 | $0.1730 |

## 2025 totals (Jan–Dec)

- 26,037 kWh over 375 billing days = 69.4 kWh/day
- $4,290.55 total, blended $0.1648/kWh
- High: Feb 3,080 kWh (93.3/day); low: Jun 1,656 kWh (50.2/day)

## 2026 totals (Jan–Dec)

- 26,968 kWh over 379 billing days = 71.2 kWh/day
- $4,719.48 total, blended $0.1750/kWh
- High: Jan 3,365 kWh (99.0/day, heating season)
- Low: May 1,607 kWh (51.8/day)

## Seasonal rollup (portal, Dec 2025 – Dec 2026)

Portal's own aggregation; reconciles exactly with the table above. Note
winter spans *both* Decembers (start and end of the window).

| Season | Cost | kWh | ≈ $/kWh | Months |
| ------ | ---- | --- | ------- | ------ |
| Winter | $1,821 | 11,328 | $0.161 | Dec 25, Jan–Feb 26, Dec 26 |
| Spring | $992 | 6,071 | $0.163 | Mar–May 26 |
| Summer | $1,201 | 6,198 | $0.194 | Jun–Aug 26 |
| Fall | $1,112 | 5,953 | $0.187 | Sep–Nov 26 |

## Seasonal rollup (portal, Dec 2024 – Dec 2025) — costs suspect

kWh reconciles exactly with the monthly table, but the cost column runs
~2× actual billed totals in every season (portal bug — possibly
double-counting across the account range). Use kWh only; ignore these $.

| Season | Portal $ | kWh | Actual billed | Months |
| ------ | -------- | --- | ------------- | ------ |
| Winter | $3,472 | 10,496 | $1,655.42 | Dec 24, Jan–Feb 25, Dec 25 |
| Spring | $2,121 | 6,171 | $875.83 | Mar–May 25 |
| Summer | $2,231 | 5,535 | $1,030.43 | Jun–Aug 25 |
| Fall | $2,180 | 6,005 | $1,068.19 | Sep–Nov 25 |

## Rate notes

- Summer runs ~$0.196–0.207/kWh in both years vs ~$0.14–0.16 off-season —
  seasonal or TOU pricing. Confirm the schedule; the spread is the core of
  the Option C off-peak charging case.
- Apr 2025: portal shows cost $506 but the actual bill was $252.62 —
  portal glitch. The $/kWh above uses the billed figure.
- Portal shows rounded costs; bill amounts above are the exact billed
  figures from [electric-bills.md](electric-bills.md).
