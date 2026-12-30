#!/usr/bin/env python3
"""Rough 25-yr payback model for the Cedar Rapids solar project.

Usage data is REAL (2026 utility history). Everything else is a labeled
assumption -- replace with PVWatts output and installer quotes, then rerun:
    python3 payback-model.py

Scenarios: pre/post July-2027 tariff shift x IO-vs-Night-Owl rate choice.

Each scenario prints simple payback + nominal 25-yr net (original cols,
unchanged) alongside discounted payback + 25-yr NPV (time-adjusted cols:
Alliant 10-yr hist. escalation, CPI inflation, 6% nominal discount).
Both Turnkey and DIY cost cases are printed.
"""
# ---- Real data: 2026 monthly kWh, Jan-Dec (history/monthly-usage-kwh.md)
USAGE = [3365, 3359, 2374, 2090, 1607, 1726, 2191, 2281, 2227, 1971, 1755, 2022]

# ---- Production assumptions (REPLACE WITH PVWATTS -- 3 runs: house/garage/porch)
SHAPE = [0.04, 0.06, 0.09, 0.10, 0.11, 0.12,  # monthly fractions, N-latitude shape
         0.12, 0.11, 0.10, 0.07, 0.05, 0.03]
KWH_PER_KW_YR = 1250  # conservative Midwest rule of thumb
SYSTEM_KW = 20.25     # 45 x 450 W

# ---- Rate assumptions (energy-only; fixed fee modeled separately)
FIXED_MO = 15.50
FLAT_ENERGY = 0.1681   # derived: (2026 bills $4719.48 - $186 fixed) / 26968 kWh
IO_EXPORT = 0.1681     # 1-to-1 retail under grandfathered Rate IO
VOS_EXPORT = 0.06      # post-shift Value-of-Solar guess (research: 4-8c)
CSPP_EXPORT = 0.04     # avoided-cost-ish export value when not on IO
RIDERS = 0.034         # derived: 16.81c effective - 13.398c base
TOU_SUPER = 0.060 + RIDERS   # Night Owl 12am-8am base ~6c
TOU_MID_S = 0.1229 + RIDERS  # summer mid-peak base
TOU_MID_W = 0.1166 + RIDERS  # winter mid-peak base
TOU_PEAK = 0.2458 + RIDERS   # summer M-F 2-7pm base
OVERNIGHT_SHARE = 0.20       # of daily use in 12am-8am (hourly data: 15-29%)
SUMMER_PEAK_SHARE = 0.18     # of Jun-Aug use in M-F 2-7pm window
SUMMER = {5, 6, 7}           # 0-based Jun, Jul, Aug
RESET_MONTH = 3              # April annual credit reset (tariff: Jan or Apr)

# ---- Cost assumptions (PLACEHOLDERS -- replace with quotes)
SOLAR_PER_W = 2.75       # turnkey-ish; DIY would be roughly half
BATT_PER_KWH = 700.0     # installed, incremental over inverter
FIXED_ADDER = 6500.0       # turnkey: subpanel rewire + porch rack + permits
                           # (DIY rerun overrides to 2250; see scenarios doc)
SMART_HOURS = 0.0  # EG4 ineligible for Smart Hours (FranklinWH-only,
                 # $1,500 cap) -- model assumes EG4 build; see tech survey
ESCALATION = 0.03        # utility rate escalation /yr
DEGRADATION = 0.005      # panel degradation /yr
YEARS = 25

# ---- Time-adjustment inputs (ADDED -- existing columns use ESCALATION only)
# Alliant/IPL residential avg, EIA-861 (utilitycents/electricconsumer/ratewatt):
#   14.23c (2015) -> 17.77c (2025). CAGR = (17.77/14.23)**0.1 - 1 = 2.25%/yr.
#   Iowa statewide EIA avg over the same span: 11.63c -> 13.62c = 1.60%/yr.
HIST_ESCALATION = (17.77 / 14.23) ** 0.1 - 1   # ~0.0225, Alliant history
INFLATION = 0.031       # CPI-U 2015-2025 avg (237.017 -> 321.943, +35.8%)
DISCOUNT = 0.06         # nominal discount rate -- conservative household
                        # opportunity cost (~2.8% real after INFLATION)


def tou_blended(m):
    if m in SUMMER:
        return (OVERNIGHT_SHARE * TOU_SUPER + SUMMER_PEAK_SHARE * TOU_PEAK
                + (1 - OVERNIGHT_SHARE - SUMMER_PEAK_SHARE) * TOU_MID_S)
    return OVERNIGHT_SHARE * TOU_SUPER + (1 - OVERNIGHT_SHARE) * TOU_MID_W


def flat_rate(m):
    return FLAT_ENERGY


def simulate(export_rate, import_fn, self_frac, rollover, batt_kwh, grid_charged,
               escalation=ESCALATION, fixed_esc=0.0):
    """Returns (bills_by_year, yr1_import_kwh, yr1_export_kwh).

    Defaults reproduce the original outputs exactly; the time-adjusted
    view passes escalation=HIST_ESCALATION, fixed_esc=INFLATION.
    """
    bills, y1_imp, y1_exp = [], 0.0, 0.0
    for y in range(YEARS):
        prod_ann = KWH_PER_KW_YR * SYSTEM_KW * (1 - DEGRADATION) ** y
        esc = (1 + escalation) ** y
        fixed = FIXED_MO * (1 + fixed_esc) ** y
        bank, total = 0.0, 0.0
        for m in range(12):
            if rollover and m == RESET_MONTH:
                bank = 0.0
            u = USAGE[m]
            p = prod_ann * SHAPE[m]
            self_kwh = min(p * self_frac, u)
            exp, imp = p - self_kwh, u - self_kwh
            ir, er = import_fn(m) * esc, export_rate * esc
            bill = imp * ir
            if grid_charged and batt_kwh:  # overnight grid charging offsets import
                shift = min(batt_kwh * 30 * 0.9, imp)
                bill -= shift * (ir - TOU_SUPER * esc / 0.9)
            if rollover:
                bank += exp * er
                pay = max(0.0, bill - bank)
                bank = max(0.0, bank - bill)
            else:
                pay = max(0.0, bill - exp * er)
            total += pay + fixed
            if y == 0:
                y1_imp += imp
                y1_exp += exp
        bills.append(total)
    return bills, y1_imp, y1_exp


def discounted_metrics(export_rate, import_fn, self_frac, rollover, batt_kwh,
                       grid_charged, upfront):
    """(discounted payback yrs or inf, 25-yr NPV $) in today's dollars.

    Energy escalates at HIST_ESCALATION (Alliant 10-yr history), fixed fees
    at INFLATION, in BOTH the solar and no-solar baselines; annual savings
    are discounted at DISCOUNT (year-n savings divided by (1+r)^n).
    """
    scen, _, _ = simulate(export_rate, import_fn, self_frac, rollover,
                          batt_kwh, grid_charged,
                          escalation=HIST_ESCALATION, fixed_esc=INFLATION)
    pv_savings, cum, payback = 0.0, 0.0, float("inf")
    for y in range(YEARS):
        base = (sum(USAGE) * FLAT_ENERGY * (1 + HIST_ESCALATION) ** y
                + 12 * FIXED_MO * (1 + INFLATION) ** y)
        disc = (base - scen[y]) / (1 + DISCOUNT) ** (y + 1)
        pv_savings += disc
        if payback == float("inf") and disc > 0 and cum + disc >= upfront:
            payback = y + (upfront - cum) / disc
        cum += disc
    return payback, pv_savings - upfront


def run_case(title, solar_per_w, fixed_adder):
    solar_cost = SYSTEM_KW * 1000 * solar_per_w
    base_y1 = sum(USAGE) * FLAT_ENERGY + 12 * FIXED_MO
    base_25 = sum(sum(USAGE) * FLAT_ENERGY * (1 + ESCALATION) ** y
                  + 12 * FIXED_MO for y in range(YEARS))
    print(f"=== {title} (${solar_per_w:.2f}/W, +${fixed_adder:,.0f} fixed) ===")
    print(f"Annual production (yr1): {KWH_PER_KW_YR * SYSTEM_KW:,.0f} kWh "
          f"vs usage {sum(USAGE):,} kWh")
    print(f"No-solar baseline: yr1 ${base_y1:,.0f}, 25-yr ${base_25:,.0f}\n")

    scenarios = [
        # (name, export, import_fn, self_frac, rollover, batt, grid_ch, rebate)
        ("PRE-2027 + IO, no battery", IO_EXPORT, flat_rate, 0.35, True, 0, False, False, 0),
        ("PRE-2027 + IO + 14.3kWh batt (split panel)", IO_EXPORT, flat_rate, 0.45, True, 14.3, False, True, 0),
        ("PRE-2027 + IO + 28.6kWh (split, ~1-day)", IO_EXPORT, flat_rate, 0.55, True, 28.6, False, True, 0),
        ("PRE-2027 + IO + 43kWh (split, ~1.5-day)", IO_EXPORT, flat_rate, 0.65, True, 42.9, False, True, 0),
        ("PRE-2027 + Night Owl + 28.6kWh batt (no IO)", CSPP_EXPORT, tou_blended, 0.60, False, 28.6, True, False, 0),
        ("POST-2027 VOS + 28.6kWh batt", VOS_EXPORT, flat_rate, 0.70, False, 28.6, False, True, 0),
        ("POST-2027 VOS + Night Owl + 28.6kWh batt", VOS_EXPORT, tou_blended, 0.60, False, 28.6, True, False, 0),
        ("PRE-2027 + IO whole-home backup (2nd inv, 43kWh)", IO_EXPORT, flat_rate, 0.80, True, 42.9, False, True, 3500),
        ("PRE-2027 array, ZERO EXPORT + 14.3kWh (no interconnect)", 0.0, flat_rate, 0.45, False, 14.3, False, False, 0),
    ]
    print(f"{'Scenario':42s} {'Upfront':>9s} {'Yr1 bill':>9s} {'Yr1 save':>9s} "
          f"{'Payback':>8s} {'DiscPay':>8s} {'25-yr net':>10s} {'25-yr NPV':>10s} "
          f"{'Y1 imp/exp':>12s}")
    for name, er, ir, sf, ro, bk, gc, rb, extra in scenarios:
        bills, imp, exp = simulate(er, ir, sf, ro, bk, gc)
        upfront = (solar_cost + bk * BATT_PER_KWH + extra + fixed_adder
                   - (bk * SMART_HOURS if rb else 0))
        save = base_y1 - bills[0]
        payback = upfront / save if save > 0 else float("inf")
        net25 = base_25 - (upfront + sum(bills))
        dpay, npv = discounted_metrics(er, ir, sf, ro, bk, gc, upfront)
        dpay_s = f"{dpay:>7.1f}y" if dpay != float("inf") else "   >25y"
        print(f"{name:42s} ${upfront:>8,.0f} ${bills[0]:>8,.0f} ${save:>8,.0f} "
              f"{payback:>7.1f}y {dpay_s} ${net25:>9,.0f} ${npv:>9,.0f} "
              f"{imp:>6,.0f}/{exp:>5,.0f}")
    print(f"\nTime-adjusted cols use Alliant hist. escalation "
          f"{HIST_ESCALATION:.2%}/yr, inflation {INFLATION:.1%}/yr, "
          f"discount {DISCOUNT:.0%}/yr nominal.\n")


def main():
    run_case("Turnkey", SOLAR_PER_W, FIXED_ADDER)
    run_case("DIY", 1.50, 2250.0)


if __name__ == "__main__":
    main()
