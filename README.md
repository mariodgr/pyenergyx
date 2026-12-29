# PyEnergyX

Convert energy and power units in Python, and see what they mean in everyday things.
*Convierte unidades de energía y potencia, y las traduce a cosas que se entienden.*

**[Interactive converter](https://abantoslab.com/en/energy-converter/)** · **[Conversor interactivo](https://abantoslab.com/conversor-de-energia/)**

```python
import pyenergyx as px

px.humanize(5, "kW")                 # '500 LED bulbs switched on'
px.humanize(5, "kW", lang="es")      # '500 bombillas LED encendidas'

px.convert(1, "oil_bbl", "kWh")      # 1665.8
px.convert(100, "CV", "kW")          # 73.5

px.energy(5, "kW", hours=2)          # 10.0 kWh
px.power(10, "kWh", hours=2)         # 5.0 kW

for q in px.equivalents(1, "MWh"):
    print(q.text, "|", q.basis, "|", q.source)
```

## Install

```bash
pip install git+https://github.com/mariodgr/pyenergyx.git
```

No dependencies. Python 3.9 or later.

## Command line

```bash
python -m pyenergyx 5 kW              # 5 kW in everyday things
python -m pyenergyx 5 kW hp           # 5 kW in horsepower
python -m pyenergyx 5 kW --lang es    # in Spanish
```

## What is inside

- **56 units.** From the electronvolt to the exajoule, with oil, gas, coal, wood, hydrogen, uranium and power units. `px.units()` lists them.
- **Energy and power are kept apart.** A kilowatt is not a kilowatt-hour. Mixing them raises an error that explains why, and `energy()` and `power()` join them through time.
- **25 everyday equivalents.** Bulbs, showers, homes, wind turbines, cities. Each one states its assumption and its source.
- **NumPy and pandas.** `convert()` accepts arrays and series.

## Accuracy

Units such as the kilowatt-hour or the Btu are exact. Fuels are not: their heat content depends on origin and year.
The factors for oil, gas and coal come from the U.S. Energy Information Administration and are gross calorific values.
Wood, butane and hydrogen use net calorific values. Everyday equivalents are rounded and meant to give an idea of scale.
Homes and cities use figures for Spain. All the values and sources are in [`data.json`](pyenergyx/data.json).

## History

An idea from 2021, first published in July 2023 and rewritten in December 2026 with Claude Opus 5.6. See the [changelog](CHANGELOG.md).
Code written for version 0.2 keeps working.

## More from Abantos Lab

- [Iris](https://abantoslab.com/en/iris/): a colour wheel for picking harmonious palettes.
- [Hogarfax](https://hogarfax.com): reports on homes in Spain, built from public data on natural hazards, planning and buildings.
- [HK Protocol](https://hkprotocol.com): a text editor that records how you write, to tell human writing from automated writing.

## License

[MIT](LICENSE). By Mario D. González Ronda, [Abantos Lab](https://abantoslab.com).
