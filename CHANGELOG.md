# Changelog

## 1.0.0, December 2026

- Everyday equivalents: `humanize()` and `equivalents()`, in English and Spanish.
- Power units, and `energy()` and `power()` to go from one to the other through time.
- More energy units: Wh to TWh, litres of fuel, cubic metres of gas, hydrogen, butane, firewood, uranium.
- Command line: `python -m pyenergyx 5 kW`.
- `from pyenergyx import EnergyConverter` now works. In 0.2 it failed.
- Exact definitions for toe, tce, boe, eV, TWyr and horsepower-hour. They change by less than 0.05 %.
- Text and `None` are rejected with `ConversionError`.

## 0.2, July 2023

- First published version, with 30 energy units.
