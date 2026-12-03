"""Reproduce a multi-part FDM quote using decimal arithmetic."""

import argparse
from decimal import Decimal, InvalidOperation, ROUND_CEILING

CENT = Decimal("0.01")


def parse_decimal(value):
    try:
        number = Decimal(value)
    except InvalidOperation as error:
        raise argparse.ArgumentTypeError("Enter a decimal number.") from error
    if not number.is_finite() or number < 0:
        raise argparse.ArgumentTypeError("Enter a finite number of zero or greater.")
    return number


def sample_part_cost(
    *, units, per_plate, grams, hours, loading_minutes, finish_minutes,
    hardware_per_unit, failure_rate
):
    labor_per_hour = Decimal(24)
    printer_per_hour = Decimal("1.20")
    electricity_per_hour = Decimal("0.150") * Decimal("0.20")
    filament_per_kg = Decimal(20)

    planned_plates = (units + per_plate - 1) // per_plate
    expected_runs = Decimal(planned_plates) / (1 - failure_rate)
    per_run = (
        Decimal(grams) / 1000 * filament_per_kg
        + hours * (printer_per_hour + electricity_per_hour)
        + Decimal(loading_minutes) / 60 * labor_per_hour
    )
    per_delivered_unit = hardware_per_unit + finish_minutes / 60 * labor_per_hour
    return expected_runs * per_run + units * per_delivered_unit


def worked_example_cost():
    cable_guides = sample_part_cost(
        units=13, per_plate=6, grams=180, hours=4, loading_minutes=10,
        finish_minutes=Decimal("5"), hardware_per_unit=Decimal("0.80"),
        failure_rate=Decimal("0.10"),
    )
    mounting_clips = sample_part_cost(
        units=8, per_plate=4, grams=90, hours=2, loading_minutes=5,
        finish_minutes=Decimal("2.5"), hardware_per_unit=Decimal("0.25"),
        failure_rate=Decimal("0.20"),
    )
    packaging = Decimal("4.25")
    shipping = Decimal("8.75")
    setup = Decimal(15) / 60 * 24
    return cable_guides + mounting_clips + packaging + shipping + setup


def quote_at_rate(order_cost, flat_fee, percentage_fee, target_rate):
    before_rounding = (order_cost + flat_fee) / (1 - percentage_fee - target_rate)
    return before_rounding.quantize(CENT, rounding=ROUND_CEILING)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--order-cost", type=parse_decimal, help="Override the worked-example cost.")
    parser.add_argument("--fee-percent", type=parse_decimal, default=Decimal(8))
    parser.add_argument("--flat-fee", type=parse_decimal, default=Decimal("0.30"))
    parser.add_argument("--target-percent", type=parse_decimal, default=Decimal(25))
    args = parser.parse_args()

    fee = args.fee_percent / 100
    target = args.target_percent / 100
    if fee + target >= 1:
        parser.error("The fee and target percentages must add up to less than 100.")

    cost = worked_example_cost() if args.order_cost is None else args.order_cost
    break_even = quote_at_rate(cost, args.flat_fee, fee, Decimal(0))
    target_quote = quote_at_rate(cost, args.flat_fee, fee, target)
    contribution = target_quote - cost - (target_quote * fee + args.flat_fee)

    print(f"Modeled order cost             ${cost:.2f}")
    print(f"Break-even quote               ${break_even:.2f}")
    print(f"Quote at {args.target_percent:g}% target            ${target_quote:.2f}")
    if target_quote > 0:
        print(f"Estimated contribution         ${contribution:.2f} ({contribution / target_quote:.4%})")


if __name__ == "__main__":
    main()
