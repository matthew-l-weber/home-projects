# Roof and Site Plan

## Property

- Location: Cedar Rapids, IA area (exact address, coordinates, and
  parcel ID live in `site-plan-local.md` — local only, not published;
  use the real coordinates for PVWatts).
- Lot ≈ 137 × 311 ft bounding (~1 acre).
- County GIS: Linn County GIS Hub (`linncountyiowa.gov/418/GIS-Division-Maps`)
  — parcel boundaries, setbacks, ground-mount space; links to Iowa GEODATA
  and the Iowa Geographic Map Server for aerials.

## Field notes (owner, Dec 2026)

- House 41 ft wide (gutter-to-peak slope TBD — not yet measured) + porch
  = roof over one continuous south slope; garage 35×15 ft roof surface
  front AND back (measured), one story, ridge matches house (set back in
  front, ~1 ft past house roof at back). Roof-only. Gross dims — NO
  setbacks deducted yet.
- Pitch 6/12 or 8/12 (TBD) → tilt 26.6° or 33.7°; garage slope measured
  15 ft (consistent with either pitch at ~13.25 ft run); house slope TBD
  pending gutter-to-peak measurement.
- No obstructions on south faces. Shade: house south clean until
  late-day western sun; garage ~1/3 shaded by house after midday (using
  full face anyway, 2 rows max — shaded third gets own string/MPPT).
- Setbacks: NOT YET DEDUCTED — prior 2 ft bottom + sides (house) and
  ridge + gutter (garage, 2 rows) were assumed, not measured. Re-fit
  pending AHJ answers.
- Panel class: 450 W. House 24 + garage 16 = 40 panels = 18.0 kW
  (PREVIOUS estimate — re-fit pending house slope + setbacks + exact
  panel dims; garage 35×15 gross still supports 2 portrait rows).
- Porch rack: 30 ft of panels = 5 landscape × 450 W = 2.25 kW at ~40°
  tilt (near-optimal year-round for lat 42°; steeper favors winter yield
  and snow shed). Custom frame on 5 ft deck; needs wind-load + permit
  review. Total: 45 × 450 W = 20.25 kW.
- Open: measure house gutter-to-peak slope; confirm pitch; get setback
  answers (see
  [permit checklist](permit-checklist.md)); specific 450 W panel
  dimensions to verify fit; panel schedule in [electrical](electrical.md).

## Workflow (free tools, in order)

1. **Project Sunroof** (`sunroof.withgoogle.com`) — fastest sanity check:
   usable roof sqft, shaded areas, annual sun hours per plane. Ignore its
   dollar savings (doesn't model Alliant Inflow-Outflow).
2. **OpenSolar** (`opensolar.com`, free core) — draw roof planes, place
   to-scale panels; auto-computes pitch, azimuth, shading. The pro-grade
   step (alternative: Aurora Solar, $135–220/mo).
3. **PV Fleet tools** (`pvfleet.com/tools/`, no signup) — ridge-line
   azimuth from true north, traced roof area/panel count/kW, tilt from a
   street-view photo, N/E/S/W output comparison.
4. **PVWatts** — run once per roof plane (own kW, tilt, azimuth, losses),
   then sum monthly kWh. Verify tree shading in person — satellite LiDAR
   lags growth/removals.

## Roof planes (fill from tools above)

| Plane | Azimuth (° from N) | Tilt (°) | Usable sqft | Est. panels | kW | Shading notes |
| ----- | ------------------ | -------- | ----------- | ----------- | -- | ------------- |
| House south | 180 | 26.6 or 33.7 (TBD) | 41 ft wide × slope TBD (gross, no setbacks) | 24 (landscape 6×4 — PENDING re-fit) | 10.8 kW | Clean to late day; 4th row TBD on slope + setbacks |
| Garage south | 180 | same as house | 35×15 ft gross, 2 portrait rows | 16 (pending setbacks) | 7.2 kW | Full face; shaded third on own string/MPPT |
| Porch rack | 180 | ~40° fixed (seasonal-adjust optional) | 30 ft × 5 ft deck | 5 (landscape) | 2.25 kW | Custom frame; wind-load + permit review |
| North planes | — | — | — | 0 | 0 | Skip — poor yield at this latitude |

## PVWatts run log

| Run | Plane | kW | Tilt | Azimuth | Losses % | Annual kWh |
| --- | ----- | -- | ---- | ------- | -------- | ---------- |
| 1 | | | | | | |
| 2 | | | | | | |
| **Total** | | | | | | ___ (cap: 29,664.8 kWh/yr per 110% rule) |

## Ground-mount / setbacks

- Parcel boundaries + setback check: ___ (via Linn County GIS)
- Ground-mount candidate area, if any: ___
