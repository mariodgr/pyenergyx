"""PyEnergyX: energy and power conversion, and what those figures look like in everyday life."""
import json
from collections import namedtuple
from pathlib import Path

DATA = json.loads((Path(__file__).parent / "data.json").read_text(encoding="utf-8"))
UNITS = {u["id"]: u for u in DATA["units"]}
Equivalent = namedtuple("Equivalent", "id amount text basis source")

_folded = {}
for _id in UNITS:
    _folded.setdefault(_id.casefold(), []).append(_id)


class ConversionError(Exception):
    """Unknown unit, invalid value, or an attempt to mix energy and power."""


def _unit(name):
    if name in UNITS:
        return UNITS[name]
    found = _folded.get(str(name).casefold(), [])
    if len(found) == 1:                      # 'kwh' is accepted as 'kWh'
        return UNITS[found[0]]
    raise ConversionError(f"Unknown energy unit: {name}")


def _check(value):
    if value is None or isinstance(value, (str, bytes, bool)):
        raise ConversionError(f"Invalid value: {value!r}")
    return value


def convert(value, from_unit, to_unit):
    """Convert between two units of the same kind. NumPy arrays and pandas Series work too."""
    a, b = _unit(from_unit), _unit(to_unit)
    if a["kind"] != b["kind"]:
        raise ConversionError(
            f"{a['id']} measures {a['kind']} and {b['id']} measures {b['kind']}. "
            "Time is needed to go from one to the other: use energy() or power()."
        )
    try:
        return _check(value) * a["factor"] / b["factor"]
    except (TypeError, ValueError, OverflowError) as error:
        raise ConversionError(f"Error performing conversion: {error}") from error


def energy(value, power_unit, hours, to="kWh"):
    """Energy used by a constant power over some hours: energy(5, 'kW', hours=2) is 10 kWh."""
    return convert(convert(value, power_unit, "W") * _check(hours) * 3600, "J", to)


def power(value, energy_unit, hours, to="kW"):
    """Average power when an energy is spread over some hours: power(10, 'kWh', hours=2) is 5 kW."""
    if not _check(hours) > 0:
        raise ConversionError("hours must be greater than zero")
    return convert(convert(value, energy_unit, "J") / (hours * 3600), "W", to)


def units(kind=None):
    """List of units. kind can be 'energy' or 'power'."""
    return [dict(u) for u in DATA["units"] if kind in (None, u["kind"])]


def _number(x, lang):
    x = float(f"{x:.3g}")                    # everyday figures are estimates: three digits are enough
    if x and (abs(x) >= 1e15 or abs(x) < 0.001):
        text = f"{x:.2e}"
        return text.replace(".", ",") if lang == "es" else text
    decimals = 0 if abs(x) >= 100 else 1 if abs(x) >= 10 else 2 if abs(x) >= 0.1 else 4
    text = f"{x:,.{decimals}f}"
    if "." in text:
        text = text.rstrip("0").rstrip(".")
    return text.translate(str.maketrans(",.", ".,")) if lang == "es" else text


def equivalents(value, unit, lang="en"):
    """The same amount in everyday things: bulbs, showers, homes, cities... lang is 'en' or 'es'."""
    if lang not in ("en", "es"):
        raise ConversionError(f"Unknown language: {lang}")
    u, out = _unit(unit), []
    for q in DATA["equivalents"]:
        if q["kind"] == u["kind"]:
            amount = float(_check(value)) * u["factor"] / q["value"]
            shown = _number(amount, lang)
            out.append(Equivalent(q["id"], amount, f"{shown} {q[lang][shown != '1']}", q["basis_" + lang], q["source"]))
    return out


def humanize(value, unit, lang="en"):
    """One sentence with the easiest equivalent to picture."""
    options = equivalents(value, unit, lang)
    for low, high in ((1, 1000), (1, float("inf"))):
        for q in options:
            if low <= abs(q.amount) < high:
                return q.text
    return options[0].text


class EnergyConverter:
    """Original interface from version 0.x. It keeps working."""

    def __init__(self):
        self.conversion_factors = {u["id"]: u["factor"] for u in DATA["units"]}
        self.friendly_names = {u["id"]: u["label"] for u in DATA["units"]}

    def get_units(self):
        return [{"abbreviation": k, "name": v} for k, v in self.friendly_names.items()]

    def convert(self, value, from_unit, to_unit):
        return convert(value, from_unit, to_unit)
