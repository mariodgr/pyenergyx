"""python -m pyenergyx 5 kW          what 5 kW looks like
python -m pyenergyx 5 kW hp       5 kW in horsepower"""
import argparse
import sys

from . import ConversionError, convert, equivalents


def main():
    p = argparse.ArgumentParser(prog="pyenergyx", description="Convert energy and power, or see them in everyday things.")
    p.add_argument("value", type=float)
    p.add_argument("unit")
    p.add_argument("to", nargs="?")
    p.add_argument("--lang", choices=("en", "es"), default="en")
    a = p.parse_args()
    try:
        if a.to:
            print(f"{convert(a.value, a.unit, a.to):.10g} {a.to}")
        else:
            for q in equivalents(a.value, a.unit, a.lang):
                if q.amount >= 0.1:
                    print(f"{q.text}  ({q.basis})")
    except ConversionError as error:
        sys.exit(str(error))


if __name__ == "__main__":
    main()
