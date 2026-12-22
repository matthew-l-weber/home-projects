# Research Notes — Free Planning Tools

Captured from early research. These tools cover sizing, wiring diagrams,
and payback modeling. Referenced from the sizing, budget, and design docs.

## 1. System and battery-bank sizing

Map daily watt-hours and peak sun hours before picking hardware.

- **NREL PVWatts Calculator** — estimate realistic monthly kWh output from
  address, roof tilt, and system size using local weather data.
- **Unbound Solar battery and load calculators** — appliance-by-appliance
  load audits; computes daily kWh, inverter surge headroom, and 48 V
  LiFePO4 bank size.
- **CalcStructCost solar battery bank calculator** — granular math with
  depth of discharge (DoD), cold-weather derating, and inverter
  efficiency; shows series/parallel battery counts.

Used in: [Site and sizing](04-site-sizing.md).

## 2. Rewiring, single-line diagrams, wire gauges

Needed for DIY wiring and permit drawings (conductor sizing, SLD).

- **Solar Planner (`solarplanner.app`)** — free browser drag-and-drop
  canvas; place panels, MPPT controllers, inverters, batteries and it
  calculates wire gauges (AWG), voltage drop, and overcurrent protection.
- **Solar Design Lab single-line editor** — permit-ready drawings with
  NEC code checks plus conductor and breaker schedules.
- **Explorist.life and Blue Sea Systems Circuit Wizard** — trusted
  wire-gauge and fuse-sizing calculators for high-amperage DC runs.

Used in: design options ([A](05-design-option-a.md),
[B](06-design-option-b.md)).

## 3. Payback vs usage and financial modeling

- **Project Sunroof (Google)** — aerial-imagery estimate of usable roof
  area, shading, and rough 20-year net savings.
- **EnergySage and SunMetricLab calculators** — payback timelines with
  and without storage; compare net metering, time-of-use rates, and
  battery cost effects on break-even year.
- **DSIRE** — directory of federal tax credits, state rebates, and local
  net-metering policies.

Used in: [Budget and payback](02-budget-payback.md).

## 4. DIY communities and blueprints

- **DIY Solar Power Forum (`diysolarforum.com`)** — post wiring diagrams
  for peer safety review before buying; free 12 V / 24 V / 48 V
  blueprints.
- **Victron Energy Wiring Unlimited (free PDF)** — clear manual on DC
  wiring, busbars, grounding, and battery-bank balancing.

## Reference kits (for comparing specs)

- Sungoldpower 5000 W 48 VDC 120 V off-grid solar kit (all-in-one bundle)
- LiTime 60 A MPPT solar charge controller (modular setups)

## 5. Equipment retailer — Signature Solar / EG4

One of the largest US DIY solar retailers and primary distributor behind
EG4 Electronics. Good for pre-engineered bundles, free design calculators,
and US-based tech support.

Planning and sizing help:

- **EG4 system design tools (`designtools.eg4electronics.com`)** — free
  NEM solar array sizer (built on PVWatts data) plus a backup/off-grid
  sizer where you check off household loads for surge, bank kWh, and
  cloudy-day array size.
- **Pre-engineered bundles** — UL-listed, matched inverter/MPPT/battery
  with breakers, conduit boxes, and comms cables (e.g. EG4 18kPV +
  WallMount batteries).
- **Tech support and wiring diagrams** — post-purchase help with inverter
  settings, battery BMS comms, and wiring layouts.

Reference bundles (compare against standard off-grid kits):

- EG4 Whole-Home Weatherproof Power Kit (KIT-E0007): 12,000 W split-phase
  hybrid inverter + outdoor-rated lithium battery + panels; whole-home
  backup or grid sell-back; freight adds lead time.
- EG4 WallMount Indoor Battery + EG4-18K PV (BNDL-E0011): same hybrid
  inverter with indoor wall battery for garage/utility room; panels and
  racking separate.
- EG4 FlexBOSS21 + WallMount Indoor Battery (BNDL-E0023): 21 kW solar
  input across three MPPTs for larger arrays; LCD screen kit sold
  separately.

Watch-outs:

- No turnkey permitting or payback modeling — still run PVWatts /
  EnergySage for local net-metering ROI.
- Peak-season sales queues and freight-pallet lead times.
- Always verify panel Voc at cold winter temperatures yourself before
  ordering; don't rely solely on a sales quote.
