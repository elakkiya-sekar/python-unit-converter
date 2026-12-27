import argparse
from converter import UNITS, convert


def main() -> None:
    parser = argparse.ArgumentParser(description="Convert between units.")
    parser.add_argument("value", type=float, help="Numeric value to convert")
    parser.add_argument("from_unit", help="Source unit (e.g., km, C, lb)")
    parser.add_argument("to_unit", help="Target unit (e.g., mi, F, kg)")
    parser.add_argument(
        "--list", action="store_true", help="Print supported units and exit"
    )
    args = parser.parse_args()

    if args.list:
        for unit, spec in sorted(UNITS.items()):
            print(f"{unit:6}  ({spec.category})")
        return

    result = convert(args.value, args.from_unit, args.to_unit)
    print(f"{args.value:g} {args.from_unit} = {result:.6g} {args.to_unit}")


if __name__ == "__main__":
    main()