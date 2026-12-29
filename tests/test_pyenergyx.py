import unittest

import pyenergyx as px
from pyenergyx.pyenergyx import EnergyConverter as OldImport

B = 1055.05585262
# Factors of version 0.2, to make sure nothing that people already use has moved
OLD = {"J": 1, "kJ": 1e3, "MJ": 1e6, "GJ": 1e9, "TJ": 1e12, "cal": 4.184, "Btu": B, "therm": 1e5 * B, "MMBtu": 1e6 * B, "quad": 1e15 * B,
       "eV": 1.60218e-19, "tonneTNT": 4.184e9, "TWyr": 31.54e18, "kWh": 3.6e6, "short_ton_coal": 18.82e6 * B, "long_ton_coal": 18.82e6 * 1.12 * B,
       "cord_wood": 20e6 * B, "cubic_foot_ng": 1036 * B, "oil_bbl": 5684000 * B, "bbl_av_gasoline": 5.326e9, "gal_gasoline": 120214.286 * B,
       "gal_diesel": 137380.952 * B, "gal_heating_oil": 138500 * B, "bbl_residual_oil": 6.287e6 * B, "gal_propane": 91452 * B,
       "food_calorie": 4184, "toe": 4.187e10, "tce": 2.93e10, "boe": 6.118e9, "horsepower_h": 2684519.5368856}


class Tests(unittest.TestCase):
    def test_old_units_survive(self):
        for unit, joules in OLD.items():
            self.assertAlmostEqual(px.convert(1, unit, "J") / joules, 1, delta=5e-4, msg=unit)
        self.assertIs(OldImport, px.EnergyConverter)
        self.assertEqual(set(OldImport().get_units()[0]), {"abbreviation", "name"})
        self.assertAlmostEqual(OldImport().convert(1000, "J", "kWh"), 1 / 3600)

    def test_reference_values(self):
        for value, a, b, expected in ((1, "toe", "MWh", 11.63), (1, "hp", "W", 745.6999), (1, "CV", "W", 735.49875), (1, "kWh", "Btu", 3412.1416),
                                      (1, "TR", "kW", 3.516853), (1, "therm", "kWh", 29.3071), (1, "kg_hydrogen", "kWh", 33.3333), (1, "tce", "toe", 0.7)):
            self.assertAlmostEqual(px.convert(value, a, b), expected, places=3)

    def test_round_trip(self):
        for kind in ("energy", "power"):
            ids = [u["id"] for u in px.units(kind)]
            for a in ids:
                for b in ids:
                    self.assertAlmostEqual(px.convert(px.convert(7, a, b), b, a), 7, places=9)

    def test_energy_and_power_do_not_mix(self):
        with self.assertRaises(px.ConversionError):
            px.convert(5, "kW", "kWh")
        self.assertAlmostEqual(px.energy(5, "kW", hours=2), 10)
        self.assertAlmostEqual(px.power(10, "kWh", hours=2), 5)

    def test_errors(self):
        for bad in (lambda: px.convert("5", "kW", "W"), lambda: px.convert(None, "J", "kJ"), lambda: px.convert(1, "x", "J"),
                    lambda: px.power(1, "kWh", hours=0), lambda: px.equivalents(1, "kW", lang="xx")):
            self.assertRaises(px.ConversionError, bad)
        self.assertEqual(px.convert(1, "kwh", "wh"), 1000)

    def test_everyday(self):
        self.assertEqual(px.humanize(5, "kW"), "500 LED bulbs switched on")
        self.assertEqual(px.humanize(5, "kW", lang="es"), "500 bombillas LED encendidas")
        self.assertEqual(px.humanize(10, "W", lang="es"), "1 bombilla LED encendida")
        self.assertAlmostEqual({q.id: q.amount for q in px.equivalents(3500, "kWh")}["homeyear"], 1)
        self.assertEqual({q.id: q.text for q in px.equivalents(1, "GWh", "es")}["shower"], "573.000 duchas calientes")
        self.assertTrue(all(q.text for u in px.units() for v in (0, 1e-9, 1, 1e12) for q in px.equivalents(v, u["id"], "es")))


if __name__ == "__main__":
    unittest.main()
