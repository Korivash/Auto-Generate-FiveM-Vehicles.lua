import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import main

TWO_CARS = """
<CVehicleModelInfo__InitDataList>
  <InitDatas>
    <!-- <Item><modelName>oldcar</modelName></Item> -->
    <Item>
      <modelName>StreetKing</modelName>
      <gameName>STKING</gameName>
      <vehicleMakeName />
      <type>VEHICLE_TYPE_CAR</type>
      <vehicleClass>VC_SPORT_CLASSIC</vehicleClass>
      <trailers><Item>boattrailer</Item></trailers>
    </Item>
    <Item>
      <modelName>nightowl</modelName>
      <vehicleMakeName>O'BRIEN</vehicleMakeName>
      <type>VEHICLE_TYPE_BIKE</type>
      <vehicleClass>VC_MOTORCYCLE</vehicleClass>
    </Item>
"""


class MetaTests(unittest.TestCase):
    def test_values_stay_with_their_own_vehicle(self):
        car, bike = main.read_meta(TWO_CARS, 5000, "luxury")
        self.assertEqual((car["model"], car["brand"], car["category"], car["type"]),
                         ("streetking", "Unknown", "sportsclassics", "automobile"))
        self.assertEqual((bike["model"], bike["brand"], bike["category"], bike["type"]),
                         ("nightowl", "O'brien", "motorcycles", "bike"))
        self.assertEqual((bike["price"], bike["shop"]), (5000, "luxury"))

    def test_quotes_do_not_break_the_lua_file(self):
        self.assertIn("brand = 'O\\'brien'", main.to_lua(main.read_meta(TWO_CARS, 1, "pdm")))

    def test_unknown_class_uses_the_default(self):
        self.assertEqual(main.read_meta("<modelName>x</modelName>", 1, "pdm")[0]["category"], "super")


class CommandTest(unittest.TestCase):
    def test_whole_run_with_a_duplicate(self):
        with tempfile.TemporaryDirectory() as folder:
            for name in ("a", "b"):
                data = pathlib.Path(folder) / "[vehicles]" / name / "data"
                data.mkdir(parents=True)
                (data / "vehicles.meta").write_text(TWO_CARS, encoding="utf-8")
            output = pathlib.Path(folder) / "vehicles.lua"
            result = subprocess.run([sys.executable, str(ROOT / "main.py"), folder, "-o", str(output)],
                                    capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("2 vehicles written", result.stdout)
            self.assertEqual(output.read_text(encoding="utf-8").count("model ="), 2)


if __name__ == "__main__":
    unittest.main()
