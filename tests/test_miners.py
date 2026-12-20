"""Automated verification tests for Mission 02 Stablecoin Telegraph V2 Miners (unittest & pytest compatible)."""
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "scripts"))
import validate_miners as vm


class TestMission02Miners(unittest.TestCase):
    def test_six_unique_miners_schema(self):
        files = sorted(vm.YAML_DIR.glob("*.yaml"))
        self.assertEqual(len(files), 6)
        slugs = set()
        for path in files:
            res = vm.validate_yaml_file(path, live=False)
            self.assertTrue(res["valid"], f"{path.name}: {res['errors']}")
            slugs.add(res["slug"])
        self.assertEqual(len(slugs), 6)

    def test_all_miners_live_upstreams(self):
        files = sorted(vm.YAML_DIR.glob("*.yaml"))
        for path in files:
            with self.subTest(miner=path.name):
                res = vm.validate_yaml_file(path, live=True)
                self.assertTrue(res["valid"], f"{path.name}: {res['errors']}")
                self.assertIsNotNone(res["live_probe"])
                self.assertEqual(res["live_probe"]["status"], 200)
                self.assertLess(res["live_probe"]["bytes"], 200_000)


if __name__ == "__main__":
    unittest.main()
